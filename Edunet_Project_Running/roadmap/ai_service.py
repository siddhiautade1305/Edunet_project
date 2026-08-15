"""
AI Service for generating career roadmaps using OpenAI API
"""
import os
import json
from django.conf import settings

try:
    from openai import OpenAI
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    OpenAI = None


def initialize_openai():
    """Initialize OpenAI client"""
    if not OPENAI_AVAILABLE:
        return None
    
    api_key = os.getenv('OPENAI_API_KEY') or getattr(settings, 'OPENAI_API_KEY', None)
    if not api_key:
        return None
    
    try:
        client = OpenAI(api_key=api_key)
        return client
    except Exception:
        return None


def generate_ai_roadmap_with_openai(current_role, target_role, experience_years, skills, goals, career_context=None):
    """
    Generate roadmap using OpenAI API
    
    Args:
        current_role: Current job role
        target_role: Target job role
        experience_years: Years of experience
        skills: Current skills
        goals: Career goals
        career_context: Optional career database context
    
    Returns:
        dict: Generated roadmap or None if AI unavailable
    """
    openai_client = initialize_openai()
    if not openai_client:
        return None
    
    try:
        # Build context from career database if available
        context_info = ""
        if career_context:
            context_info = f"""
            Career Information:
            - Category: {career_context.get('category', 'General')}
            - Required Skills: {', '.join(career_context.get('required_skills', [])[:10])}
            - Typical Progression: {' → '.join(career_context.get('typical_progression', [])[:5])}
            - Certifications: {', '.join(career_context.get('certifications', [])[:5])}
            """
        
        # Create the prompt
        prompt = f"""You are an expert career counselor and roadmap generator. Create a detailed, personalized career roadmap for transitioning from one role to another.

Current Role: {current_role}
Target Role: {target_role}
Years of Experience: {experience_years}
Current Skills: {skills}
Career Goals: {goals}
{context_info}

Generate a comprehensive career roadmap with the following structure:

1. Three phases (Foundation, Intermediate/Skill Development, Advanced/Career Transition)
2. Each phase should have:
   - A descriptive title with estimated duration
   - A description
   - 6-8 specific, actionable tasks
   - 3-4 measurable milestones
3. A list of 6-8 recommended skills to develop
4. A list of 5-7 specific resources (courses, books, communities, platforms, certifications)
5. An estimated timeline for the transition

Make the roadmap:
- Specific and actionable (not generic)
- Tailored to the user's experience level and goals
- Realistic and achievable
- Include industry-standard practices and tools
- Consider the transition difficulty based on experience

Return ONLY a valid JSON object with this exact structure:
{
    "phases": [
        {
            "title": "Phase Name (Duration)",
            "description": "Phase description",
            "tasks": ["task1", "task2", ...],
            "milestones": ["milestone1", "milestone2", ...]
        }
    ],
    "recommended_skills": ["skill1", "skill2", ...],
    "resources": ["resource1", "resource2", ...],
    "estimated_time": "X-Y months",
    "timeline": "Brief description of the transition"
}

Do not include any text outside the JSON object."""

        # Get model from settings or use default
        model = getattr(settings, 'OPENAI_MODEL', 'gpt-3.5-turbo')
        
        # Call OpenAI API
        response = openai_client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an expert career counselor specializing in creating detailed, actionable career roadmaps. Always respond with valid JSON only."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.7,
            max_tokens=2000
        )
        
        # Extract and parse the response
        content = response.choices[0].message.content.strip()
        
        # Try to extract JSON if wrapped in markdown code blocks
        if "```json" in content:
            content = content.split("```json")[1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()
        
        roadmap = json.loads(content)
        
        # Validate and ensure required fields
        if 'phases' not in roadmap:
            return None
        
        # Ensure all required fields exist
        roadmap.setdefault('recommended_skills', [])
        roadmap.setdefault('resources', [])
        roadmap.setdefault('estimated_time', '12-18 months')
        roadmap.setdefault('timeline', f'Transitioning from {current_role} to {target_role}')
        
        return roadmap
        
    except json.JSONDecodeError as e:
        print(f"JSON decode error: {e}")
        return None
    except Exception as e:
        print(f"OpenAI API error: {e}")
        return None


def is_ai_available():
    """Check if AI service is available"""
    return OPENAI_AVAILABLE and (os.getenv('OPENAI_API_KEY') or getattr(settings, 'OPENAI_API_KEY', None))
