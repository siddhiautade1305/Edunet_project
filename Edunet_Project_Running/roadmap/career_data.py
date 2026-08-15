"""
Comprehensive career database with detailed information for roadmap generation
"""

CAREER_DATABASE = {
    # Technology Careers
    'software developer': {
        'category': 'Technology',
        'required_skills': ['Programming (Python, Java, JavaScript)', 'Data Structures & Algorithms', 'Version Control (Git)', 'Software Development Lifecycle', 'Problem Solving', 'Debugging'],
        'certifications': ['AWS Certified Developer', 'Google Cloud Professional Developer', 'Microsoft Certified: Azure Developer'],
        'typical_progression': ['Junior Developer', 'Mid-Level Developer', 'Senior Developer', 'Lead Developer', 'Engineering Manager'],
        'resources': {
            'courses': ['CS50 (Harvard)', 'FreeCodeCamp', 'The Odin Project', 'Codecademy'],
            'books': ['Clean Code by Robert Martin', 'The Pragmatic Programmer', 'Design Patterns'],
            'communities': ['Stack Overflow', 'GitHub', 'Dev.to', 'r/programming'],
            'platforms': ['LeetCode', 'HackerRank', 'CodeWars']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Learn a programming language (Python, JavaScript, or Java)',
                    'Master fundamental data structures (arrays, linked lists, stacks, queues)',
                    'Understand algorithms (sorting, searching, recursion)',
                    'Learn Git and GitHub for version control',
                    'Build 3-5 portfolio projects showcasing different skills',
                    'Complete online courses or bootcamp',
                    'Join developer communities and forums'
                ],
                'milestones': [
                    'Complete first programming course',
                    'Build first portfolio project',
                    'Contribute to open-source project',
                    'Get first code review from experienced developer'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Learn a framework (React, Django, Spring Boot)',
                    'Understand databases (SQL and NoSQL)',
                    'Learn RESTful API design',
                    'Study design patterns and best practices',
                    'Build full-stack applications',
                    'Learn testing (unit, integration, e2e)',
                    'Understand DevOps basics (CI/CD, Docker)',
                    'Participate in hackathons or coding challenges'
                ],
                'milestones': [
                    'Deploy first application to production',
                    'Complete a full-stack project',
                    'Write comprehensive tests for a project',
                    'Get code merged into open-source project'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master system design and architecture',
                    'Learn cloud platforms (AWS, Azure, GCP)',
                    'Understand microservices and distributed systems',
                    'Improve code quality and refactoring skills',
                    'Mentor junior developers',
                    'Contribute significantly to open-source',
                    'Attend tech conferences and meetups',
                    'Build a personal brand (blog, GitHub, LinkedIn)'
                ],
                'milestones': [
                    'Design and implement a scalable system',
                    'Get promoted to senior role',
                    'Speak at a tech meetup or conference',
                    'Lead a technical project'
                ]
            }
        }
    },
    
    'data scientist': {
        'category': 'Technology',
        'required_skills': ['Python/R Programming', 'Statistics & Mathematics', 'Machine Learning', 'Data Visualization', 'SQL', 'Big Data Tools', 'Statistical Analysis'],
        'certifications': ['Google Data Analytics Certificate', 'IBM Data Science Professional Certificate', 'AWS Certified Machine Learning'],
        'typical_progression': ['Junior Data Scientist', 'Data Scientist', 'Senior Data Scientist', 'Lead Data Scientist', 'Data Science Manager'],
        'resources': {
            'courses': ['Coursera: Machine Learning (Andrew Ng)', 'Kaggle Learn', 'DataCamp', 'edX Data Science'],
            'books': ['Hands-On Machine Learning', 'Python for Data Analysis', 'The Elements of Statistical Learning'],
            'communities': ['Kaggle', 'r/datascience', 'Data Science Central', 'Towards Data Science'],
            'platforms': ['Kaggle Competitions', 'Analytics Vidhya', 'DataCamp Projects']
        },
        'phases': {
            'foundation': {
                'duration': '4-6 months',
                'tasks': [
                    'Master Python programming and libraries (NumPy, Pandas)',
                    'Learn statistics fundamentals (probability, distributions, hypothesis testing)',
                    'Understand data manipulation and cleaning',
                    'Learn SQL for database queries',
                    'Master data visualization (Matplotlib, Seaborn, Plotly)',
                    'Complete data analysis projects',
                    'Learn Jupyter Notebooks and data exploration'
                ],
                'milestones': [
                    'Complete first data analysis project',
                    'Master Pandas for data manipulation',
                    'Create compelling data visualizations',
                    'Complete statistics course'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Learn machine learning algorithms (supervised, unsupervised)',
                    'Master scikit-learn library',
                    'Understand model evaluation and validation',
                    'Learn feature engineering techniques',
                    'Work with real-world datasets',
                    'Participate in Kaggle competitions',
                    'Learn deep learning basics (TensorFlow, PyTorch)',
                    'Understand MLOps and model deployment'
                ],
                'milestones': [
                    'Build first ML model in production',
                    'Complete Kaggle competition',
                    'Deploy ML model to cloud',
                    'Publish data science project on GitHub'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master advanced ML techniques (ensemble methods, deep learning)',
                    'Learn big data tools (Spark, Hadoop)',
                    'Understand A/B testing and experimentation',
                    'Build end-to-end ML pipelines',
                    'Learn cloud ML services (AWS SageMaker, GCP AI Platform)',
                    'Contribute to ML research or open-source',
                    'Present findings to stakeholders',
                    'Mentor junior data scientists'
                ],
                'milestones': [
                    'Lead a major ML project',
                    'Publish research or blog post',
                    'Get promoted to senior role',
                    'Build production ML system'
                ]
            }
        }
    },
    
    'web developer': {
        'category': 'Technology',
        'required_skills': ['HTML/CSS/JavaScript', 'Frontend Frameworks (React, Vue)', 'Backend Development', 'Database Management', 'RESTful APIs', 'Responsive Design'],
        'certifications': ['FreeCodeCamp Full Stack', 'Meta Front-End Developer Certificate', 'Google IT Support Certificate'],
        'typical_progression': ['Junior Web Developer', 'Web Developer', 'Senior Web Developer', 'Full Stack Developer', 'Tech Lead'],
        'resources': {
            'courses': ['The Odin Project', 'FreeCodeCamp', 'MDN Web Docs', 'W3Schools'],
            'books': ['Eloquent JavaScript', 'You Don\'t Know JS', 'HTML & CSS by Jon Duckett'],
            'communities': ['Dev.to', 'CSS-Tricks', 'Stack Overflow', 'r/webdev'],
            'platforms': ['CodePen', 'GitHub', 'Netlify', 'Vercel']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Master HTML5 and semantic markup',
                    'Learn CSS3 (Flexbox, Grid, animations)',
                    'Master JavaScript fundamentals (ES6+)',
                    'Build responsive websites',
                    'Learn version control with Git',
                    'Create 5-10 portfolio projects',
                    'Understand browser DevTools',
                    'Learn accessibility basics (WCAG)'
                ],
                'milestones': [
                    'Build first responsive website',
                    'Complete JavaScript course',
                    'Deploy first website',
                    'Create portfolio website'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Learn a frontend framework (React, Vue, or Angular)',
                    'Master state management (Redux, Context API)',
                    'Learn backend development (Node.js, Python/Django)',
                    'Understand databases (SQL and NoSQL)',
                    'Build full-stack applications',
                    'Learn API development (REST, GraphQL)',
                    'Understand authentication and security',
                    'Learn testing (Jest, Cypress)'
                ],
                'milestones': [
                    'Build first full-stack application',
                    'Deploy application with database',
                    'Implement user authentication',
                    'Write tests for application'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master advanced frontend patterns',
                    'Learn performance optimization',
                    'Understand serverless architecture',
                    'Master cloud deployment (AWS, Vercel, Netlify)',
                    'Learn CI/CD pipelines',
                    'Understand microservices architecture',
                    'Contribute to open-source projects',
                    'Build scalable web applications'
                ],
                'milestones': [
                    'Optimize application performance',
                    'Build scalable architecture',
                    'Lead a web development project',
                    'Get promoted to senior role'
                ]
            }
        }
    },
    
    'cybersecurity analyst': {
        'category': 'Technology',
        'required_skills': ['Network Security', 'Penetration Testing', 'Security Tools', 'Risk Assessment', 'Incident Response', 'Cryptography', 'Compliance'],
        'certifications': ['CompTIA Security+', 'CEH (Certified Ethical Hacker)', 'CISSP', 'GSEC', 'CISM'],
        'typical_progression': ['Security Analyst', 'Senior Security Analyst', 'Security Engineer', 'Security Architect', 'CISO'],
        'resources': {
            'courses': ['Cybrary', 'TryHackMe', 'Hack The Box', 'SANS Training'],
            'books': ['The Web Application Hacker\'s Handbook', 'Metasploit: The Penetration Tester\'s Guide'],
            'communities': ['r/cybersecurity', 'OWASP', 'InfoSec Community'],
            'platforms': ['TryHackMe', 'Hack The Box', 'PentesterLab', 'OverTheWire']
        },
        'phases': {
            'foundation': {
                'duration': '6-9 months',
                'tasks': [
                    'Learn networking fundamentals (TCP/IP, OSI model)',
                    'Understand operating systems (Linux, Windows)',
                    'Study security fundamentals and threats',
                    'Learn basic programming (Python, Bash)',
                    'Understand cryptography basics',
                    'Complete CompTIA Security+ certification',
                    'Set up home lab environment',
                    'Join cybersecurity communities'
                ],
                'milestones': [
                    'Earn Security+ certification',
                    'Set up first security lab',
                    'Complete first CTF challenge',
                    'Understand common attack vectors'
                ]
            },
            'intermediate': {
                'duration': '9-15 months',
                'tasks': [
                    'Learn penetration testing methodologies',
                    'Master security tools (Wireshark, Nmap, Metasploit)',
                    'Practice on platforms (TryHackMe, Hack The Box)',
                    'Learn web application security (OWASP Top 10)',
                    'Understand incident response procedures',
                    'Study compliance frameworks (ISO 27001, NIST)',
                    'Earn CEH or equivalent certification',
                    'Participate in bug bounty programs'
                ],
                'milestones': [
                    'Complete penetration testing course',
                    'Earn intermediate certification',
                    'Find first security vulnerability',
                    'Complete complex CTF challenge'
                ]
            },
            'advanced': {
                'duration': '15-24 months',
                'tasks': [
                    'Master advanced penetration testing',
                    'Learn security architecture design',
                    'Understand cloud security (AWS, Azure)',
                    'Study advanced threat intelligence',
                    'Learn security automation and scripting',
                    'Earn advanced certifications (CISSP, CISM)',
                    'Lead security assessments',
                    'Mentor junior security professionals'
                ],
                'milestones': [
                    'Earn advanced certification',
                    'Lead major security project',
                    'Present at security conference',
                    'Get promoted to senior role'
                ]
            }
        }
    },
    
    'devops engineer': {
        'category': 'Technology',
        'required_skills': ['Linux/Unix', 'Cloud Platforms', 'CI/CD', 'Containerization (Docker, Kubernetes)', 'Infrastructure as Code', 'Monitoring & Logging', 'Scripting'],
        'certifications': ['AWS Certified DevOps Engineer', 'Docker Certified Associate', 'Kubernetes Administrator (CKA)', 'Terraform Associate'],
        'typical_progression': ['Junior DevOps Engineer', 'DevOps Engineer', 'Senior DevOps Engineer', 'DevOps Architect', 'Platform Engineer'],
        'resources': {
            'courses': ['Linux Academy', 'A Cloud Guru', 'KodeKloud', 'Udemy DevOps'],
            'books': ['The Phoenix Project', 'The DevOps Handbook', 'Site Reliability Engineering'],
            'communities': ['r/devops', 'DevOps subreddit', 'DevOps.com'],
            'platforms': ['AWS Free Tier', 'Google Cloud Free Tier', 'Azure Free Account']
        },
        'phases': {
            'foundation': {
                'duration': '4-6 months',
                'tasks': [
                    'Master Linux command line and administration',
                    'Learn scripting languages (Bash, Python)',
                    'Understand version control (Git)',
                    'Learn basic networking concepts',
                    'Understand cloud computing fundamentals',
                    'Set up AWS/GCP/Azure free account',
                    'Learn basic container concepts (Docker)',
                    'Complete Linux and cloud fundamentals courses'
                ],
                'milestones': [
                    'Complete Linux administration course',
                    'Deploy first application to cloud',
                    'Create first Docker container',
                    'Automate task with script'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Master containerization (Docker, Docker Compose)',
                    'Learn container orchestration (Kubernetes)',
                    'Understand CI/CD pipelines (Jenkins, GitLab CI, GitHub Actions)',
                    'Learn Infrastructure as Code (Terraform, CloudFormation)',
                    'Master configuration management (Ansible, Chef, Puppet)',
                    'Learn monitoring tools (Prometheus, Grafana)',
                    'Understand logging (ELK stack)',
                    'Earn cloud certification (AWS, GCP, Azure)'
                ],
                'milestones': [
                    'Set up CI/CD pipeline',
                    'Deploy Kubernetes cluster',
                    'Automate infrastructure with Terraform',
                    'Earn cloud certification'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master advanced Kubernetes (operators, service mesh)',
                    'Learn advanced cloud services',
                    'Understand microservices architecture',
                    'Master observability (tracing, metrics, logs)',
                    'Learn security best practices (DevSecOps)',
                    'Understand disaster recovery and backup',
                    'Lead infrastructure projects',
                    'Mentor junior DevOps engineers'
                ],
                'milestones': [
                    'Design scalable infrastructure',
                    'Implement disaster recovery plan',
                    'Lead major DevOps initiative',
                    'Get promoted to senior role'
                ]
            }
        }
    },
    
    # Business & Finance Careers
    'business analyst': {
        'category': 'Business',
        'required_skills': ['Data Analysis', 'Requirements Gathering', 'Process Modeling', 'Stakeholder Management', 'SQL', 'Business Intelligence Tools', 'Documentation'],
        'certifications': ['CBAP (Certified Business Analysis Professional)', 'PMI-PBA', 'IIBA-AAC', 'Tableau Desktop Specialist'],
        'typical_progression': ['Junior Business Analyst', 'Business Analyst', 'Senior Business Analyst', 'Lead Business Analyst', 'Business Analysis Manager'],
        'resources': {
            'courses': ['Coursera Business Analysis', 'Udemy Business Analysis', 'LinkedIn Learning'],
            'books': ['Business Analysis Body of Knowledge (BABOK)', 'Requirements Engineering'],
            'communities': ['IIBA', 'Business Analysis Community', 'r/businessanalysis'],
            'platforms': ['Tableau Public', 'Power BI', 'Jira', 'Confluence']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Learn business analysis fundamentals',
                    'Understand SDLC and methodologies (Agile, Waterfall)',
                    'Master requirements gathering techniques',
                    'Learn process modeling (BPMN, UML)',
                    'Develop stakeholder management skills',
                    'Learn basic SQL for data analysis',
                    'Understand business process documentation',
                    'Complete business analysis fundamentals course'
                ],
                'milestones': [
                    'Complete BA fundamentals course',
                    'Document first business process',
                    'Gather requirements for a project',
                    'Create first process model'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Master requirements documentation (BRD, FRD)',
                    'Learn data analysis tools (Excel, SQL, Tableau)',
                    'Understand user story creation and backlog management',
                    'Learn wireframing and prototyping tools',
                    'Develop facilitation and presentation skills',
                    'Understand business intelligence concepts',
                    'Learn project management basics',
                    'Earn CBAP or equivalent certification'
                ],
                'milestones': [
                    'Create comprehensive BRD',
                    'Build first dashboard in Tableau/Power BI',
                    'Facilitate requirements workshop',
                    'Earn BA certification'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master advanced data analysis',
                    'Lead complex business analysis projects',
                    'Develop strategic thinking skills',
                    'Understand enterprise architecture',
                    'Learn advanced BI and analytics',
                    'Mentor junior business analysts',
                    'Present to executive stakeholders',
                    'Contribute to business strategy'
                ],
                'milestones': [
                    'Lead major BA initiative',
                    'Present to C-level executives',
                    'Get promoted to senior role',
                    'Mentor team of analysts'
                ]
            }
        }
    },
    
    'project manager': {
        'category': 'Business',
        'required_skills': ['Project Planning', 'Risk Management', 'Stakeholder Management', 'Budget Management', 'Agile/Scrum', 'Communication', 'Leadership'],
        'certifications': ['PMP (Project Management Professional)', 'CAPM', 'PRINCE2', 'CSM (Certified Scrum Master)', 'SAFe'],
        'typical_progression': ['Project Coordinator', 'Junior Project Manager', 'Project Manager', 'Senior Project Manager', 'Program Manager', 'Portfolio Manager'],
        'resources': {
            'courses': ['PMI Training', 'Coursera Project Management', 'Udemy PMP Prep'],
            'books': ['PMBOK Guide', 'The Agile Samurai', 'Scrum: The Art of Doing Twice the Work'],
            'communities': ['PMI', 'ProjectManagement.com', 'r/projectmanagement'],
            'platforms': ['Asana', 'Jira', 'Microsoft Project', 'Trello']
        },
        'phases': {
            'foundation': {
                'duration': '4-6 months',
                'tasks': [
                    'Learn project management fundamentals',
                    'Understand project lifecycle (initiation, planning, execution, closure)',
                    'Master project planning and scheduling',
                    'Learn risk management basics',
                    'Understand stakeholder management',
                    'Learn budget and cost management',
                    'Study Agile and Scrum methodologies',
                    'Complete project management fundamentals course'
                ],
                'milestones': [
                    'Complete PM fundamentals course',
                    'Create first project plan',
                    'Manage first small project',
                    'Earn CAPM certification'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Master project management tools (MS Project, Jira, Asana)',
                    'Develop leadership and team management skills',
                    'Learn advanced risk management',
                    'Understand quality management',
                    'Master communication and reporting',
                    'Learn change management',
                    'Earn PMP or PRINCE2 certification',
                    'Manage medium to large projects'
                ],
                'milestones': [
                    'Earn PMP certification',
                    'Successfully deliver medium project',
                    'Lead cross-functional team',
                    'Implement project management processes'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Master program and portfolio management',
                    'Develop strategic thinking',
                    'Lead complex, multi-year projects',
                    'Understand enterprise project management',
                    'Mentor junior project managers',
                    'Present to executive stakeholders',
                    'Contribute to organizational PMO',
                    'Earn advanced certifications (PgMP, PfMP)'
                ],
                'milestones': [
                    'Lead major program',
                    'Get promoted to senior role',
                    'Establish PMO processes',
                    'Mentor team of PMs'
                ]
            }
        }
    },
    
    'financial analyst': {
        'category': 'Finance',
        'required_skills': ['Financial Modeling', 'Excel Advanced', 'Financial Analysis', 'Accounting', 'Data Analysis', 'Valuation', 'SQL'],
        'certifications': ['CFA (Chartered Financial Analyst)', 'FRM (Financial Risk Manager)', 'FMVA (Financial Modeling & Valuation Analyst)'],
        'typical_progression': ['Junior Financial Analyst', 'Financial Analyst', 'Senior Financial Analyst', 'Finance Manager', 'CFO'],
        'resources': {
            'courses': ['CFA Institute', 'Corporate Finance Institute', 'Wall Street Prep'],
            'books': ['Financial Modeling by Simon Benninga', 'Valuation by McKinsey'],
            'communities': ['CFA Institute', 'r/finance', 'Wall Street Oasis'],
            'platforms': ['Bloomberg Terminal', 'FactSet', 'Capital IQ']
        },
        'phases': {
            'foundation': {
                'duration': '6-9 months',
                'tasks': [
                    'Master Excel advanced functions and formulas',
                    'Learn accounting fundamentals',
                    'Understand financial statements (income statement, balance sheet, cash flow)',
                    'Learn financial analysis techniques',
                    'Study corporate finance basics',
                    'Learn basic financial modeling',
                    'Understand economic principles',
                    'Complete financial analysis course'
                ],
                'milestones': [
                    'Build first financial model',
                    'Analyze company financial statements',
                    'Complete Excel certification',
                    'Understand financial ratios'
                ]
            },
            'intermediate': {
                'duration': '9-15 months',
                'tasks': [
                    'Master advanced financial modeling',
                    'Learn DCF (Discounted Cash Flow) valuation',
                    'Understand M&A analysis',
                    'Learn financial forecasting',
                    'Master PowerPoint for presentations',
                    'Develop industry knowledge',
                    'Earn FMVA or start CFA program',
                    'Build complex financial models'
                ],
                'milestones': [
                    'Complete DCF model',
                    'Earn FMVA certification',
                    'Present financial analysis to management',
                    'Build comprehensive financial model'
                ]
            },
            'advanced': {
                'duration': '15-24 months',
                'tasks': [
                    'Complete CFA program (Levels I, II, III)',
                    'Master advanced valuation techniques',
                    'Develop strategic financial insights',
                    'Lead financial analysis projects',
                    'Present to executive leadership',
                    'Mentor junior analysts',
                    'Understand capital markets',
                    'Contribute to strategic planning'
                ],
                'milestones': [
                    'Earn CFA charter',
                    'Lead major financial analysis',
                    'Get promoted to senior role',
                    'Present to board of directors'
                ]
            }
        }
    },
    
    # Design Careers
    'ui/ux designer': {
        'category': 'Design',
        'required_skills': ['User Research', 'Wireframing', 'Prototyping', 'Design Tools (Figma, Sketch)', 'User Testing', 'Design Systems', 'Visual Design'],
        'certifications': ['Google UX Design Certificate', 'Adobe Certified Expert', 'NN/g UX Certification'],
        'typical_progression': ['Junior UX Designer', 'UX Designer', 'Senior UX Designer', 'Lead UX Designer', 'UX Manager'],
        'resources': {
            'courses': ['Google UX Design Certificate', 'Interaction Design Foundation', 'Coursera UX'],
            'books': ['Don\'t Make Me Think', 'The Design of Everyday Things', 'About Face'],
            'communities': ['UX Mastery', 'Dribbble', 'Behance', 'r/userexperience'],
            'platforms': ['Figma', 'Adobe XD', 'Sketch', 'InVision']
        },
        'phases': {
            'foundation': {
                'duration': '4-6 months',
                'tasks': [
                    'Learn design fundamentals (color, typography, layout)',
                    'Master design tools (Figma, Adobe XD)',
                    'Understand user-centered design principles',
                    'Learn wireframing and prototyping',
                    'Study user research methods',
                    'Build design portfolio (5-10 projects)',
                    'Learn design systems basics',
                    'Complete UX design fundamentals course'
                ],
                'milestones': [
                    'Complete first UX project',
                    'Build portfolio website',
                    'Master design tools',
                    'Complete UX fundamentals course'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Master user research and testing',
                    'Learn information architecture',
                    'Develop interaction design skills',
                    'Build comprehensive design systems',
                    'Conduct user interviews and usability testing',
                    'Create high-fidelity prototypes',
                    'Understand front-end development basics',
                    'Earn UX design certification'
                ],
                'milestones': [
                    'Complete user research project',
                    'Design and test product feature',
                    'Build design system',
                    'Earn UX certification'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Lead UX strategy and vision',
                    'Master advanced research methods',
                    'Design for complex systems',
                    'Mentor junior designers',
                    'Present to stakeholders and executives',
                    'Contribute to product strategy',
                    'Build strong design portfolio',
                    'Speak at design conferences'
                ],
                'milestones': [
                    'Lead major UX initiative',
                    'Get promoted to senior role',
                    'Present at design conference',
                    'Mentor team of designers'
                ]
            }
        }
    },
    
    'graphic designer': {
        'category': 'Design',
        'required_skills': ['Adobe Creative Suite', 'Typography', 'Color Theory', 'Layout Design', 'Brand Identity', 'Print Design', 'Digital Design'],
        'certifications': ['Adobe Certified Expert', 'Graphic Design Certificate'],
        'typical_progression': ['Junior Graphic Designer', 'Graphic Designer', 'Senior Graphic Designer', 'Art Director', 'Creative Director'],
        'resources': {
            'courses': ['Adobe Creative Cloud Tutorials', 'Skillshare Design', 'Domestika'],
            'books': ['Thinking with Type', 'The Elements of Graphic Design', 'Logo Design Love'],
            'communities': ['Dribbble', 'Behance', 'AIGA', 'r/graphic_design'],
            'platforms': ['Adobe Creative Cloud', 'Canva Pro', 'Figma']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Master Adobe Photoshop, Illustrator, InDesign',
                    'Learn design fundamentals (color, typography, composition)',
                    'Understand design principles and theory',
                    'Study brand identity design',
                    'Learn print design basics',
                    'Build design portfolio (10-15 pieces)',
                    'Practice with design briefs',
                    'Join design communities'
                ],
                'milestones': [
                    'Complete first brand identity project',
                    'Build portfolio website',
                    'Master Adobe Creative Suite',
                    'Create first client project'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Develop unique design style',
                    'Master advanced design techniques',
                    'Learn motion graphics basics',
                    'Understand web design principles',
                    'Build client relationships',
                    'Learn business skills (pricing, contracts)',
                    'Earn Adobe certification',
                    'Work on diverse projects'
                ],
                'milestones': [
                    'Earn Adobe certification',
                    'Work with major client',
                    'Develop signature style',
                    'Build strong portfolio'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Lead creative projects',
                    'Develop art direction skills',
                    'Mentor junior designers',
                    'Build strong industry network',
                    'Win design awards',
                    'Speak at design events',
                    'Contribute to design publications',
                    'Start design agency or freelance'
                ],
                'milestones': [
                    'Lead major creative campaign',
                    'Get promoted to art director',
                    'Win design award',
                    'Build successful design business'
                ]
            }
        }
    },
    
    # Marketing Careers
    'digital marketing specialist': {
        'category': 'Marketing',
        'required_skills': ['SEO/SEM', 'Social Media Marketing', 'Content Marketing', 'Email Marketing', 'Analytics', 'PPC Advertising', 'Marketing Automation'],
        'certifications': ['Google Ads Certification', 'Google Analytics Certification', 'Facebook Blueprint', 'HubSpot Content Marketing'],
        'typical_progression': ['Marketing Coordinator', 'Digital Marketing Specialist', 'Senior Digital Marketing Specialist', 'Marketing Manager', 'Marketing Director'],
        'resources': {
            'courses': ['Google Digital Garage', 'HubSpot Academy', 'Coursera Digital Marketing'],
            'books': ['Digital Marketing for Dummies', 'Influence: The Psychology of Persuasion'],
            'communities': ['Marketing Land', 'r/marketing', 'GrowthHackers'],
            'platforms': ['Google Analytics', 'Facebook Ads Manager', 'HubSpot', 'Mailchimp']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Learn digital marketing fundamentals',
                    'Master Google Analytics',
                    'Understand SEO basics and keyword research',
                    'Learn social media marketing strategies',
                    'Understand content marketing',
                    'Learn email marketing basics',
                    'Complete Google Digital Garage course',
                    'Build personal brand on social media'
                ],
                'milestones': [
                    'Earn Google Analytics certification',
                    'Complete first SEO campaign',
                    'Run first social media campaign',
                    'Earn Google Ads certification'
                ]
            },
            'intermediate': {
                'duration': '6-12 months',
                'tasks': [
                    'Master PPC advertising (Google Ads, Facebook Ads)',
                    'Learn marketing automation tools',
                    'Develop content strategy skills',
                    'Understand conversion rate optimization',
                    'Learn A/B testing',
                    'Master marketing analytics',
                    'Earn multiple marketing certifications',
                    'Manage multi-channel campaigns'
                ],
                'milestones': [
                    'Run successful PPC campaign',
                    'Increase conversion rates',
                    'Earn advanced certifications',
                    'Manage integrated marketing campaign'
                ]
            },
            'advanced': {
                'duration': '12-18 months',
                'tasks': [
                    'Develop marketing strategy and planning',
                    'Lead marketing team',
                    'Master advanced analytics and attribution',
                    'Understand marketing technology stack',
                    'Build marketing budget and ROI',
                    'Present to executive leadership',
                    'Mentor junior marketers',
                    'Contribute to business growth'
                ],
                'milestones': [
                    'Lead major marketing campaign',
                    'Get promoted to manager',
                    'Achieve significant ROI',
                    'Build high-performing marketing team'
                ]
            }
        }
    },
    
    # Healthcare Careers
    'nurse': {
        'category': 'Healthcare',
        'required_skills': ['Patient Care', 'Medical Knowledge', 'Clinical Skills', 'Communication', 'Critical Thinking', 'Empathy', 'Documentation'],
        'certifications': ['RN License', 'BLS/ACLS', 'Specialty Certifications (CCRN, CNOR, etc.)'],
        'typical_progression': ['Student Nurse', 'Registered Nurse', 'Charge Nurse', 'Nurse Manager', 'Director of Nursing'],
        'resources': {
            'courses': ['Nursing School Programs', 'Continuing Education Units (CEUs)'],
            'books': ['Nursing Textbooks', 'Nursing Journals'],
            'communities': ['American Nurses Association', 'Nursing Organizations'],
            'platforms': ['Nursing CEU Platforms', 'Medical Databases']
        },
        'phases': {
            'foundation': {
                'duration': '2-4 years',
                'tasks': [
                    'Complete nursing degree (ADN or BSN)',
                    'Pass NCLEX-RN exam',
                    'Obtain state nursing license',
                    'Complete clinical rotations',
                    'Learn basic nursing skills',
                    'Understand medical terminology',
                    'Develop patient care skills',
                    'Complete BLS certification'
                ],
                'milestones': [
                    'Graduate from nursing school',
                    'Pass NCLEX-RN',
                    'Obtain RN license',
                    'Get first nursing job'
                ]
            },
            'intermediate': {
                'duration': '2-5 years',
                'tasks': [
                    'Gain clinical experience in specialty area',
                    'Complete ACLS certification',
                    'Pursue specialty certification',
                    'Develop advanced clinical skills',
                    'Take on charge nurse responsibilities',
                    'Pursue BSN if ADN graduate',
                    'Complete continuing education',
                    'Mentor new nurses'
                ],
                'milestones': [
                    'Earn specialty certification',
                    'Become charge nurse',
                    'Complete BSN degree',
                    'Mentor first student nurse'
                ]
            },
            'advanced': {
                'duration': '5+ years',
                'tasks': [
                    'Pursue MSN or DNP degree',
                    'Develop leadership skills',
                    'Take on management role',
                    'Contribute to nursing practice',
                    'Pursue advanced certifications',
                    'Mentor nursing staff',
                    'Participate in committees',
                    'Contribute to nursing research'
                ],
                'milestones': [
                    'Earn advanced degree',
                    'Get promoted to manager',
                    'Lead nursing initiative',
                    'Contribute to nursing publications'
                ]
            }
        }
    },
    
    # Education Careers
    'teacher': {
        'category': 'Education',
        'required_skills': ['Lesson Planning', 'Classroom Management', 'Curriculum Development', 'Student Assessment', 'Communication', 'Patience', 'Adaptability'],
        'certifications': ['Teaching License', 'Subject Matter Certification', 'National Board Certification'],
        'typical_progression': ['Student Teacher', 'Teacher', 'Lead Teacher', 'Department Head', 'Principal'],
        'resources': {
            'courses': ['Teacher Education Programs', 'Continuing Education'],
            'books': ['Teaching Textbooks', 'Education Research'],
            'communities': ['National Education Association', 'Subject-Specific Organizations'],
            'platforms': ['Teaching Resources', 'Educational Technology']
        },
        'phases': {
            'foundation': {
                'duration': '2-4 years',
                'tasks': [
                    'Complete teacher education program',
                    'Complete student teaching',
                    'Pass teaching certification exams',
                    'Obtain teaching license',
                    'Develop lesson planning skills',
                    'Learn classroom management',
                    'Understand curriculum standards',
                    'Complete first year teaching'
                ],
                'milestones': [
                    'Complete teacher education',
                    'Pass certification exams',
                    'Obtain teaching license',
                    'Complete first year successfully'
                ]
            },
            'intermediate': {
                'duration': '3-7 years',
                'tasks': [
                    'Develop teaching expertise',
                    'Create engaging lesson plans',
                    'Build relationships with students and parents',
                    'Pursue subject matter expertise',
                    'Complete continuing education',
                    'Mentor student teachers',
                    'Participate in professional development',
                    'Contribute to school initiatives'
                ],
                'milestones': [
                    'Earn subject matter certification',
                    'Become lead teacher',
                    'Mentor first student teacher',
                    'Receive teaching award'
                ]
            },
            'advanced': {
                'duration': '7+ years',
                'tasks': [
                    'Pursue master\'s degree in education',
                    'Develop leadership skills',
                    'Take on department head role',
                    'Contribute to curriculum development',
                    'Pursue National Board Certification',
                    'Mentor new teachers',
                    'Participate in education research',
                    'Consider administrative roles'
                ],
                'milestones': [
                    'Earn master\'s degree',
                    'Become department head',
                    'Earn National Board Certification',
                    'Lead major school initiative'
                ]
            }
        }
    },
    
    # Sales Careers
    'sales representative': {
        'category': 'Sales',
        'required_skills': ['Communication', 'Negotiation', 'Relationship Building', 'Product Knowledge', 'CRM Software', 'Closing', 'Prospecting'],
        'certifications': ['Salesforce Certification', 'HubSpot Sales Certification', 'Industry-Specific Certifications'],
        'typical_progression': ['Sales Development Rep', 'Sales Representative', 'Senior Sales Rep', 'Sales Manager', 'Sales Director'],
        'resources': {
            'courses': ['Sales Training Programs', 'HubSpot Sales', 'Coursera Sales'],
            'books': ['SPIN Selling', 'The Challenger Sale', 'Never Eat Alone'],
            'communities': ['Sales Hacker', 'r/sales', 'Sales Enablement'],
            'platforms': ['Salesforce', 'HubSpot', 'LinkedIn Sales Navigator']
        },
        'phases': {
            'foundation': {
                'duration': '3-6 months',
                'tasks': [
                    'Learn sales fundamentals',
                    'Master product knowledge',
                    'Develop communication skills',
                    'Learn CRM software (Salesforce, HubSpot)',
                    'Understand sales process',
                    'Practice cold calling and prospecting',
                    'Learn objection handling',
                    'Complete sales training program'
                ],
                'milestones': [
                    'Make first sale',
                    'Master CRM software',
                    'Complete sales training',
                    'Meet first quota'
                ]
            },
            'intermediate': {
                'duration': '6-18 months',
                'tasks': [
                    'Develop closing techniques',
                    'Build strong sales pipeline',
                    'Master negotiation skills',
                    'Develop industry expertise',
                    'Build customer relationships',
                    'Exceed sales quotas consistently',
                    'Earn sales certifications',
                    'Mentor new sales reps'
                ],
                'milestones': [
                    'Exceed quota consistently',
                    'Close major deal',
                    'Earn sales certification',
                    'Become top performer'
                ]
            },
            'advanced': {
                'duration': '18+ months',
                'tasks': [
                    'Lead sales team',
                    'Develop sales strategy',
                    'Build key account relationships',
                    'Present to executive leadership',
                    'Mentor sales team',
                    'Contribute to sales process improvement',
                    'Build industry reputation',
                    'Achieve sales leadership role'
                ],
                'milestones': [
                    'Get promoted to manager',
                    'Lead high-performing team',
                    'Close enterprise deal',
                    'Achieve sales director role'
                ]
            }
        }
    },
    
    # Engineering Careers
    'mechanical engineer': {
        'category': 'Engineering',
        'required_skills': ['CAD Software', 'Engineering Design', 'Materials Science', 'Thermodynamics', 'Problem Solving', 'Project Management', 'Manufacturing'],
        'certifications': ['PE License (Professional Engineer)', 'SolidWorks Certification', 'AutoCAD Certification'],
        'typical_progression': ['Junior Engineer', 'Engineer', 'Senior Engineer', 'Lead Engineer', 'Engineering Manager'],
        'resources': {
            'courses': ['Engineering Degree Programs', 'Continuing Education'],
            'books': ['Engineering Textbooks', 'Design Handbooks'],
            'communities': ['ASME', 'Engineering Organizations'],
            'platforms': ['CAD Software', 'Simulation Tools']
        },
        'phases': {
            'foundation': {
                'duration': '4-5 years',
                'tasks': [
                    'Complete engineering degree (BSME)',
                    'Master CAD software (SolidWorks, AutoCAD)',
                    'Understand engineering fundamentals',
                    'Complete engineering internships',
                    'Learn manufacturing processes',
                    'Understand materials science',
                    'Develop problem-solving skills',
                    'Pass FE (Fundamentals of Engineering) exam'
                ],
                'milestones': [
                    'Graduate with engineering degree',
                    'Pass FE exam',
                    'Complete first engineering project',
                    'Get first engineering job'
                ]
            },
            'intermediate': {
                'duration': '4-8 years',
                'tasks': [
                    'Gain engineering experience',
                    'Develop design expertise',
                    'Master advanced CAD and simulation',
                    'Work on complex projects',
                    'Develop project management skills',
                    'Pursue PE license',
                    'Complete continuing education',
                    'Mentor junior engineers'
                ],
                'milestones': [
                    'Earn PE license',
                    'Lead engineering project',
                    'Complete major design',
                    'Mentor first engineer'
                ]
            },
            'advanced': {
                'duration': '8+ years',
                'tasks': [
                    'Lead engineering teams',
                    'Develop engineering strategy',
                    'Contribute to engineering standards',
                    'Pursue advanced certifications',
                    'Mentor engineering staff',
                    'Present to executive leadership',
                    'Contribute to innovation',
                    'Achieve engineering leadership role'
                ],
                'milestones': [
                    'Get promoted to manager',
                    'Lead major engineering initiative',
                    'Contribute to engineering publications',
                    'Achieve director role'
                ]
            }
        }
    },
    
    'product manager': {
        'category': 'Technology',
        'required_skills': ['Product Strategy', 'Stakeholder Management', 'Data Analysis', 'User Research', 'Roadmap Planning', 'Agile/Scrum', 'Communication'],
        'certifications': ['Certified Product Manager', 'Scrum Product Owner', 'Google Product Management Certificate'],
        'typical_progression': ['Associate Product Manager', 'Product Manager', 'Senior Product Manager', 'Principal Product Manager', 'Director of Product'],
        'resources': {
            'courses': ['Google Product Management Certificate', 'Reforge', 'Product School'],
            'books': ['Inspired', 'The Lean Startup', 'Hooked'],
            'communities': ['Product Management Community', 'r/productmanagement', 'ProductTank'],
            'platforms': ['Jira', 'Productboard', 'Aha!', 'Figma']
        },
        'phases': {
            'foundation': {
                'duration': '6-12 months',
                'tasks': [
                    'Learn product management fundamentals',
                    'Understand product lifecycle',
                    'Master user research methods',
                    'Learn data analysis basics',
                    'Understand Agile and Scrum',
                    'Develop communication skills',
                    'Learn product management tools',
                    'Complete product management course'
                ],
                'milestones': [
                    'Complete PM fundamentals course',
                    'Create first product roadmap',
                    'Conduct first user research',
                    'Launch first feature'
                ]
            },
            'intermediate': {
                'duration': '12-24 months',
                'tasks': [
                    'Manage product features end-to-end',
                    'Develop product strategy',
                    'Master data analysis and metrics',
                    'Lead cross-functional teams',
                    'Understand business and technical trade-offs',
                    'Develop stakeholder management',
                    'Earn product management certification',
                    'Launch successful products'
                ],
                'milestones': [
                    'Launch successful product',
                    'Earn PM certification',
                    'Lead cross-functional team',
                    'Achieve product metrics'
                ]
            },
            'advanced': {
                'duration': '24+ months',
                'tasks': [
                    'Lead product strategy and vision',
                    'Manage product portfolio',
                    'Present to executive leadership',
                    'Mentor product managers',
                    'Contribute to business strategy',
                    'Build high-performing product teams',
                    'Drive innovation',
                    'Achieve product leadership role'
                ],
                'milestones': [
                    'Lead major product initiative',
                    'Get promoted to senior role',
                    'Build product team',
                    'Achieve director role'
                ]
            }
        }
    }
}


def get_career_info(career_name):
    """Get career information by name (case-insensitive)"""
    career_lower = career_name.lower().strip()
    
    # Try exact match first
    if career_lower in CAREER_DATABASE:
        return CAREER_DATABASE[career_lower]
    
    # Try partial matches
    for key, value in CAREER_DATABASE.items():
        if career_lower in key or key in career_lower:
            return value
    
    # Try matching common variations
    variations = {
        'software engineer': 'software developer',
        'programmer': 'software developer',
        'coder': 'software developer',
        'data analyst': 'data scientist',
        'ml engineer': 'data scientist',
        'frontend developer': 'web developer',
        'backend developer': 'web developer',
        'full stack developer': 'web developer',
        'security analyst': 'cybersecurity analyst',
        'penetration tester': 'cybersecurity analyst',
        'devops': 'devops engineer',
        'site reliability engineer': 'devops engineer',
        'sre': 'devops engineer',
        'ba': 'business analyst',
        'pm': 'project manager',
        'product owner': 'product manager',
        'ui designer': 'ui/ux designer',
        'ux designer': 'ui/ux designer',
        'marketing manager': 'digital marketing specialist',
        'seo specialist': 'digital marketing specialist',
        'registered nurse': 'nurse',
        'rn': 'nurse',
        'educator': 'teacher',
        'instructor': 'teacher',
        'sales rep': 'sales representative',
        'account executive': 'sales representative',
        'mechanical engineering': 'mechanical engineer'
    }
    
    if career_lower in variations:
        return CAREER_DATABASE[variations[career_lower]]
    
    return None


def estimate_transition_time(current_role, target_role, experience_years):
    """Estimate transition time based on roles and experience"""
    current_info = get_career_info(current_role)
    target_info = get_career_info(target_role)
    
    if not target_info:
        return '12-18 months'
    
    # If same category, faster transition
    if current_info and current_info['category'] == target_info['category']:
        if experience_years >= 5:
            return '6-12 months'
        elif experience_years >= 2:
            return '9-15 months'
        else:
            return '12-18 months'
    
    # Cross-category transitions take longer
    if experience_years >= 5:
        return '12-18 months'
    elif experience_years >= 2:
        return '15-24 months'
    else:
        return '18-30 months'
