from django.shortcuts import render
from django.http import JsonResponse
from .models import RoadmapRequest
from .career_data import get_career_info, estimate_transition_time, CAREER_DATABASE
from .ai_service import generate_ai_roadmap_with_openai, is_ai_available
import json


def home(request):
    """Home page view"""
    return render(request, 'roadmap/home.html')


def about(request):
    """About page view"""
    return render(request, 'roadmap/about.html')


def generator(request):
    """Roadmap generator page view"""
    return render(request, 'roadmap/generator.html')


def results(request):
    """Results page view"""
    return render(request, 'roadmap/results.html')


def contact(request):
    """Contact page view"""
    return render(request, 'roadmap/contact.html')


def generate_roadmap(request):
    """API endpoint to generate roadmap"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            
            # Save the request
            roadmap_request = RoadmapRequest.objects.create(
                name=data.get('name', ''),
                current_role=data.get('currentRole', ''),
                target_role=data.get('targetRole', ''),
                experience_years=int(data.get('experienceYears', 0)),
                skills=data.get('skills', ''),
                goals=data.get('goals', '')
            )
            
            # Generate roadmap using AI (with fallback to database)
            roadmap = generate_ai_roadmap(
                data.get('currentRole', ''),
                data.get('targetRole', ''),
                int(data.get('experienceYears', 0)),
                data.get('skills', ''),
                data.get('goals', '')
            )
            
            return JsonResponse({
                'success': True,
                'roadmap': roadmap,
                'request_id': roadmap_request.id,
                'ai_generated': is_ai_available() and roadmap.get('ai_generated', False)
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=400)
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=405)


def get_available_careers(request):
    """API endpoint to get list of available careers"""
    careers = []
    for career_name, career_info in CAREER_DATABASE.items():
        careers.append({
            'name': career_name.title(),
            'category': career_info.get('category', 'General'),
            'key': career_name
        })
    
    # Sort by category then name
    careers.sort(key=lambda x: (x['category'], x['name']))
    
    return JsonResponse({
        'success': True,
        'careers': careers,
        'total': len(careers)
    })


def generate_ai_roadmap(current_role, target_role, experience_years, skills, goals):
    """Generate AI-powered roadmap - tries AI first, falls back to database"""
    
    # Get career information for context
    target_info = get_career_info(target_role)
    current_info = get_career_info(current_role)
    
    # Try AI generation first if available
    if is_ai_available():
        ai_roadmap = generate_ai_roadmap_with_openai(
            current_role=current_role,
            target_role=target_role,
            experience_years=experience_years,
            skills=skills,
            goals=goals,
            career_context=target_info
        )
        
        if ai_roadmap:
            # Mark as AI-generated and enhance with database info if available
            ai_roadmap['ai_generated'] = True
            
            # Enhance with career category and progression if available
            if target_info:
                ai_roadmap['career_category'] = target_info.get('category', 'General')
                progression = target_info.get('typical_progression', [])
                if progression:
                    ai_roadmap['typical_progression'] = progression
                    if 'timeline' in ai_roadmap:
                        ai_roadmap['timeline'] += f" | Typical Progression: {' → '.join(progression[:3])}"
            
            return ai_roadmap
    
    # Fallback to database-driven roadmap
    # If target career not found, provide generic roadmap
    if not target_info:
        roadmap = generate_generic_roadmap(current_role, target_role, experience_years, skills, goals)
        roadmap['ai_generated'] = False
        return roadmap
    
    # Get phases from career data
    phases_data = target_info.get('phases', {})
    
    # Build roadmap phases
    phases = []
    phase_titles = {
        'foundation': 'Foundation Phase',
        'intermediate': 'Skill Development Phase',
        'advanced': 'Career Transition Phase'
    }
    
    for phase_key in ['foundation', 'intermediate', 'advanced']:
        if phase_key in phases_data:
            phase_info = phases_data[phase_key]
            phases.append({
                'title': f"{phase_titles.get(phase_key, phase_key.title())} ({phase_info.get('duration', '3-6 months')})",
                'description': f"Duration: {phase_info.get('duration', '3-6 months')}",
                'tasks': phase_info.get('tasks', []),
                'milestones': phase_info.get('milestones', [])
            })
    
    # If no phases found, use generic
    if not phases:
        return generate_generic_roadmap(current_role, target_role, experience_years, skills, goals)
    
    # Get recommended skills
    recommended_skills = target_info.get('required_skills', [])
    
    # Add soft skills
    soft_skills = ['Communication', 'Problem Solving', 'Teamwork', 'Time Management', 'Adaptability']
    recommended_skills.extend(soft_skills)
    
    # Get resources
    resources_data = target_info.get('resources', {})
    resources = []
    
    if 'courses' in resources_data:
        resources.append(f"Online Courses: {', '.join(resources_data['courses'][:3])}")
    if 'books' in resources_data:
        resources.append(f"Recommended Books: {', '.join(resources_data['books'][:3])}")
    if 'communities' in resources_data:
        resources.append(f"Communities: {', '.join(resources_data['communities'][:3])}")
    if 'platforms' in resources_data:
        resources.append(f"Platforms & Tools: {', '.join(resources_data['platforms'][:3])}")
    
    # Get certifications
    certifications = target_info.get('certifications', [])
    if certifications:
        resources.append(f"Certifications to Consider: {', '.join(certifications[:3])}")
    
    # Estimate transition time
    estimated_time = estimate_transition_time(current_role, target_role, experience_years)
    
    # Build timeline description
    category_info = f"Category: {target_info.get('category', 'General')}"
    progression = target_info.get('typical_progression', [])
    if progression:
        category_info += f" | Typical Progression: {' → '.join(progression[:3])}"
    
    roadmap = {
        'phases': phases,
        'recommended_skills': recommended_skills[:8],  # Limit to top 8
        'resources': resources,
        'timeline': f"Transitioning from {current_role} to {target_role} with {experience_years} years of experience. {category_info}",
        'estimated_time': estimated_time,
        'career_category': target_info.get('category', 'General'),
        'typical_progression': progression,
        'ai_generated': False
    }
    
    return roadmap


def generate_generic_roadmap(current_role, target_role, experience_years, skills, goals):
    """Generate a generic roadmap when specific career data is not available"""
    roadmap = {
        'phases': [
            {
                'title': 'Foundation Phase (Months 1-4)',
                'description': 'Build core skills and knowledge for your target role',
                'tasks': [
                    'Research the target role and industry requirements',
                    'Identify skill gaps between current and target role',
                    'Complete foundational courses in your target field',
                    'Build 2-3 portfolio projects or case studies',
                    'Network with professionals in the target industry',
                    'Join relevant online communities and forums',
                    'Attend industry webinars and events',
                    'Set up professional profiles (LinkedIn, portfolio)'
                ],
                'milestones': [
                    'Complete first course in target field',
                    'Build first portfolio project',
                    'Connect with 10+ professionals in target industry',
                    'Join relevant professional communities'
                ]
            },
            {
                'title': 'Skill Development Phase (Months 5-10)',
                'description': 'Deepen expertise and gain practical experience',
                'tasks': [
                    'Work on advanced projects in your target field',
                    'Contribute to open-source projects or volunteer work',
                    'Attend industry meetups, conferences, and workshops',
                    'Find a mentor in your target field',
                    'Complete intermediate to advanced courses',
                    'Obtain relevant certifications',
                    'Build a strong portfolio showcasing your skills',
                    'Develop industry-specific knowledge'
                ],
                'milestones': [
                    'Complete advanced certification',
                    'Finish significant project in target field',
                    'Establish mentor relationship',
                    'Build comprehensive portfolio'
                ]
            },
            {
                'title': 'Career Transition Phase (Months 11-18)',
                'description': 'Prepare for and execute career transition',
                'tasks': [
                    'Update resume and LinkedIn profile for target role',
                    'Tailor application materials for target positions',
                    'Apply to relevant positions strategically',
                    'Prepare for interviews (technical and behavioral)',
                    'Build a strong professional network',
                    'Attend job fairs and networking events',
                    'Practice interview skills with mock interviews',
                    'Follow up with connections and applications'
                ],
                'milestones': [
                    'First interview scheduled',
                    'Complete interview process',
                    'Receive job offer',
                    'Successfully transition to new role'
                ]
            }
        ],
        'recommended_skills': [
            'Core technical skills for your target role',
            'Industry-specific knowledge',
            'Communication and presentation skills',
            'Problem-solving and critical thinking',
            'Teamwork and collaboration',
            'Project management basics',
            'Tools and technologies in demand',
            'Continuous learning mindset'
        ],
        'resources': [
            'Online Learning: Coursera, Udemy, edX, LinkedIn Learning',
            'Professional Networks: LinkedIn, industry-specific forums',
            'Books: Industry guides and career development books',
            'Communities: Reddit, Discord, Slack groups, professional associations',
            'Podcasts: Industry leaders and career development podcasts',
            'Mentorship: Find mentors through LinkedIn or professional organizations'
        ],
        'timeline': f'Transitioning from {current_role} to {target_role} with {experience_years} years of experience',
        'estimated_time': '12-18 months',
        'ai_generated': False
    }
    
    return roadmap
