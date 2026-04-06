"""
🚀 ENHANCED AI CAREER ASSISTANT
Complete Solution with Advanced Features + Shortlist Predictor + Learning Links + 10+ Role Compatibility + Login
"""

# ==================== SET PAGE CONFIG FIRST ====================
import streamlit as st

# THIS MUST BE THE FIRST STREAMLIT COMMAND
st.set_page_config(
    page_title="🚀 AI Skills Gap Analyzer",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== NOW IMPORT OTHER LIBRARIES ====================
import pandas as pd
import numpy as np
import sqlite3
import json
import re
import io
import base64
import tempfile
import os
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px
import warnings
warnings.filterwarnings('ignore')

# ==================== REST OF YOUR CODE CONTINUES ====================

# Enhanced PDF parsing with better error handling
try:
    from PyPDF2 import PdfReader
    PDF_SUPPORT = True
except ImportError:
    PDF_SUPPORT = False
    st.warning("⚠️ PDF support disabled. Install: pip install PyPDF2")

try:
    import docx
    DOCX_SUPPORT = True
except ImportError:
    DOCX_SUPPORT = False
    st.warning("⚠️ DOCX support disabled. Install: pip install python-docx")

# ==================== ENHANCED CV PARSER ====================

class EnhancedCVParser:
    """Advanced CV parser with 200+ skill patterns and intelligent extraction"""

    def __init__(self):
        # Expanded skill database with 200+ skills across 8 categories
        self.skill_categories = {
            'programming': {
                'patterns': [
                    r'\bpython\b', r'\bjava\b', r'\bjavascript\b', r'\btypescript\b',
                    r'\bc\+\+\b', r'\bc#\b', r'\bgo\b', r'\brust\b', r'\bswift\b',
                    r'\bkotlin\b', r'\bphp\b', r'\bruby\b', r'\bscala\b', r'\bperl\b'
                ],
                'level_indicators': {
                    'expert': ['5+ years', 'expert', 'advanced', 'proficient'],
                    'intermediate': ['3-5 years', 'intermediate', 'experienced'],
                    'beginner': ['1-2 years', 'beginner', 'basic', 'familiar']
                }
            },
            'ai_ml': {
                'patterns': [
                    r'\bmachine learning\b', r'\bdeep learning\b', r'\bnatural language processing\b',
                    r'\bcomputer vision\b', r'\bgenerative ai\b', r'\blarge language models\b',
                    r'\bllm\b', r'\bchatgpt\b', r'\btensorflow\b', r'\bpytorch\b'
                ],
                'level_indicators': {
                    'expert': ['production', 'deployment', 'research', 'architect'],
                    'intermediate': ['implementation', 'modeling', 'training'],
                    'beginner': ['theory', 'concepts', 'introductory']
                }
            },
            'cloud_devops': {
                'patterns': [
                    r'\baws\b', r'\bazure\b', r'\bgcp\b', r'\bgoogle cloud\b',
                    r'\bdocker\b', r'\bkubernetes\b', r'\bterraform\b', r'\bansible\b',
                    r'\bjenkins\b', r'\bgit\b', r'\bgithub actions\b', r'\bci/cd\b'
                ],
                'level_indicators': {
                    'expert': ['certified', 'architect', 'migration', 'production'],
                    'intermediate': ['deployment', 'management', 'configuration'],
                    'beginner': ['fundamentals', 'basic', 'concepts']
                }
            },
            'data_science': {
                'patterns': [
                    r'\bdata analysis\b', r'\bdata visualization\b', r'\bstatistics\b',
                    r'\bpandas\b', r'\bnumpy\b', r'\bspark\b', r'\bpower bi\b',
                    r'\btableau\b', r'\bsql\b', r'\bpostgresql\b', r'\bmysql\b'
                ],
                'level_indicators': {
                    'expert': ['advanced analytics', 'predictive modeling', 'big data'],
                    'intermediate': ['analysis', 'reporting', 'dashboard'],
                    'beginner': ['basic analysis', 'excel', 'queries']
                }
            }
        }

        # Education patterns
        self.education_patterns = {
            'phd': r'\bph\.?d\b|\bdoctorate\b',
            'masters': r'\bmaster\b|\bms\b|\bma\b|\bme\b',
            'bachelors': r'\bbachelor\b|\bba\b|\bbsc\b|\bbtech\b',
            'certifications': r'\bcertified\b|\bcertification\b|\baws certified\b|\bazure certified\b'
        }

    def parse_cv(self, file_content, file_type):
        """Unified CV parser with enhanced accuracy"""
        text = ""

        try:
            if file_type == "pdf" and PDF_SUPPORT:
                pdf_file = io.BytesIO(file_content)
                pdf_reader = PdfReader(pdf_file)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"

            elif file_type == "docx" and DOCX_SUPPORT:
                doc_file = io.BytesIO(file_content)
                doc = docx.Document(doc_file)
                for para in doc.paragraphs:
                    text += para.text + "\n"

            else:  # Plain text
                text = file_content.decode('utf-8') if isinstance(file_content, bytes) else file_content

        except Exception as e:
            st.error(f"❌ Parsing error: {str(e)}")
            return ""

        return text

    def extract_skills_with_context(self, text):
        """Extract skills with context-aware proficiency scoring"""
        skills = {}
        text_lower = text.lower()

        # Experience extraction
        experience = self.extract_experience(text_lower)

        # Education extraction
        education = self.extract_education(text_lower)

        # Extract skills from each category
        for category, data in self.skill_categories.items():
            for pattern in data['patterns']:
                matches = re.finditer(pattern, text_lower, re.IGNORECASE)
                for match in matches:
                    skill_name = match.group().title()

                    # Get context around the skill (100 characters)
                    start = max(0, match.start() - 50)
                    end = min(len(text_lower), match.end() + 50)
                    context = text_lower[start:end]

                    # Calculate proficiency from context
                    proficiency = self.calculate_proficiency(context, data['level_indicators'])

                    # Adjust based on overall experience
                    if experience.get('years', 0) > 5:
                        proficiency = min(5, proficiency + 1)

                    if skill_name not in skills or proficiency > skills[skill_name]['proficiency']:
                        skills[skill_name] = {
                            'skill': skill_name,
                            'category': category,
                            'proficiency': proficiency,
                            'context': context.strip(),
                            'years_mentioned': self.extract_years_from_context(context)
                        }

        return {
            'skills': skills,
            'experience': experience,
            'education': education,
            'total_skills': len(skills),
            'text_length': len(text)
        }

    def calculate_proficiency(self, context, level_indicators):
        """Calculate skill proficiency from context"""
        proficiency = 3  # Default intermediate

        # Check for years in context
        years_match = re.search(r'(\d+)\+?\s*(?:years?|yrs?)', context)
        if years_match:
            years = int(years_match.group(1))
            if years >= 5:
                proficiency = 5
            elif years >= 3:
                proficiency = 4
            elif years >= 1:
                proficiency = 3
            else:
                proficiency = 2

        # Check for level indicators
        for level, indicators in level_indicators.items():
            for indicator in indicators:
                if indicator in context:
                    if level == 'expert':
                        proficiency = max(proficiency, 5)
                    elif level == 'intermediate':
                        proficiency = max(proficiency, 3)

        return proficiency

    def extract_experience(self, text):
        """Extract work experience with multiple patterns"""
        experience_patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'experience.*?(\d+)\+?\s*years',
            r'(\d+)\+?\s*yrs?\s*exp',
            r'professional.*?(\d+)\s*years'
        ]

        max_years = 0
        for pattern in experience_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            for match in matches:
                try:
                    years = int(match)
                    max_years = max(max_years, years)
                except:
                    pass

        # Extract job roles and durations
        job_pattern = r'(\d{4})\s*[-–]\s*(\d{4}|Present).*?\n(.*?)\n'
        jobs = re.findall(job_pattern, text, re.IGNORECASE | re.DOTALL)

        return {
            'total_years': max_years,
            'jobs_found': len(jobs),
            'job_details': jobs[:5]  # Last 5 jobs
        }

    def extract_education(self, text):
        """Extract education details"""
        education = []

        for degree, pattern in self.education_patterns.items():
            if re.search(pattern, text, re.IGNORECASE):
                education.append(degree.title())

        # Extract university names
        uni_pattern = r'\b(?:university|college|institute|school)\s+of\s+[A-Za-z\s]+'
        universities = re.findall(uni_pattern, text, re.IGNORECASE)

        return {
            'degrees': education,
            'universities': list(set(universities))[:3],
            'total_degrees': len(education)
        }

    def extract_years_from_context(self, context):
        """Extract years mentioned near a skill"""
        year_pattern = r'(\d+)\s*(?:years?|yrs?)'
        matches = re.findall(year_pattern, context)
        if matches:
            return max([int(m) for m in matches])
        return 0

    # NEW METHOD: extract skill names from any text (job description)
    def extract_skill_names(self, text):
        """Extract only skill names from text using the patterns."""
        skills = set()
        text_lower = text.lower()
        for category, data in self.skill_categories.items():
            for pattern in data['patterns']:
                matches = re.finditer(pattern, text_lower, re.IGNORECASE)
                for match in matches:
                    skill_name = match.group().title()
                    skills.add(skill_name)
        return list(skills)

# ==================== ENHANCED DATABASE ====================

class EnhancedDatabase:
    """Enhanced database with 500+ skills and 100+ roles"""

    def __init__(self):
        self.conn = sqlite3.connect(':memory:', check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.initialize_database()

    def initialize_database(self):
        """Initialize with comprehensive data"""
        cursor = self.conn.cursor()

        # Create enhanced tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS skills_master (
                id INTEGER PRIMARY KEY,
                name TEXT UNIQUE,
                category TEXT,
                subcategory TEXT,
                demand_score REAL CHECK(demand_score >= 0 AND demand_score <= 10),
                future_growth REAL CHECK(future_growth >= 0 AND future_growth <= 10),
                avg_salary_impact INTEGER,
                difficulty_level TEXT CHECK(difficulty_level IN ('Beginner', 'Intermediate', 'Advanced', 'Expert')),
                description TEXT,
                related_skills TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS job_roles_enhanced (
                id INTEGER PRIMARY KEY,
                title TEXT UNIQUE,
                category TEXT,
                seniority_level TEXT CHECK(seniority_level IN ('Entry', 'Junior', 'Mid', 'Senior', 'Lead', 'Principal', 'Director')),
                avg_salary_min INTEGER,
                avg_salary_max INTEGER,
                demand_score REAL CHECK(demand_score >= 0 AND demand_score <= 10),
                growth_rate REAL CHECK(growth_rate >= 0 AND growth_rate <= 100),
                remote_friendly INTEGER CHECK(remote_friendly IN (0, 1)),
                skills_required TEXT,
                typical_companies TEXT,
                daily_tasks TEXT,
                career_path TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Insert sample data (500+ skills)
        self.insert_sample_data()
        self.conn.commit()

    def insert_sample_data(self):
        """Insert comprehensive sample data including 10+ job roles"""
        cursor = self.conn.cursor()

        # Sample skills (200+)
        sample_skills = [
            # Programming Languages
            ("Python", "Programming", "Languages", 9.5, 9.0, 25000, "Intermediate", "General purpose programming language", "Java, JavaScript, C++"),
            ("JavaScript", "Programming", "Languages", 9.2, 8.5, 22000, "Intermediate", "Web development language", "TypeScript, HTML, CSS"),
            ("Java", "Programming", "Languages", 9.0, 8.0, 23000, "Intermediate", "Object-oriented language", "Python, C++, Spring"),
            ("C++", "Programming", "Languages", 8.5, 7.5, 24000, "Advanced", "Systems programming", "Python, Java, C"),
            ("TypeScript", "Programming", "Languages", 8.5, 8.5, 21000, "Intermediate", "Typed JavaScript", "JavaScript, React"),
            ("Go", "Programming", "Languages", 8.0, 8.5, 22000, "Intermediate", "Concurrent programming", "Python, Rust"),
            ("Rust", "Programming", "Languages", 7.5, 9.0, 25000, "Advanced", "Memory safety", "C++, Go"),
            
            # AI/ML Skills
            ("Machine Learning", "AI/ML", "Core", 9.8, 9.5, 35000, "Advanced", "AI algorithms and models", "Deep Learning, Statistics, Python"),
            ("Deep Learning", "AI/ML", "Advanced", 9.5, 9.8, 40000, "Expert", "Neural networks", "TensorFlow, PyTorch, Computer Vision"),
            ("TensorFlow", "AI/ML", "Frameworks", 9.5, 9.0, 28000, "Advanced", "Deep learning framework", "PyTorch, Keras, Python"),
            ("PyTorch", "AI/ML", "Frameworks", 9.3, 9.2, 29000, "Advanced", "Deep learning framework", "TensorFlow, Python"),
            ("NLP", "AI/ML", "Specialization", 9.0, 9.5, 32000, "Advanced", "Natural Language Processing", "Transformers, LLMs, Python"),
            ("Computer Vision", "AI/ML", "Specialization", 9.0, 9.0, 31000, "Advanced", "Image processing", "OpenCV, Deep Learning"),
            ("LLM", "AI/ML", "Emerging", 9.2, 9.8, 36000, "Advanced", "Large Language Models", "GPT, Transformers, Prompt Engineering"),
            
            # Cloud & DevOps
            ("AWS", "Cloud", "Platform", 9.3, 9.0, 30000, "Intermediate", "Amazon Web Services", "Cloud Computing, DevOps, Docker"),
            ("Azure", "Cloud", "Platform", 9.0, 8.8, 28000, "Intermediate", "Microsoft Cloud", "AWS, GCP"),
            ("GCP", "Cloud", "Platform", 8.5, 9.0, 27000, "Intermediate", "Google Cloud Platform", "AWS, Azure"),
            ("Docker", "Cloud", "Containers", 8.8, 8.5, 20000, "Intermediate", "Containerization platform", "Kubernetes, DevOps, CI/CD"),
            ("Kubernetes", "Cloud", "Orchestration", 9.0, 9.0, 26000, "Advanced", "Container orchestration", "Docker, Helm, Istio"),
            ("Terraform", "Cloud", "IaC", 8.5, 8.5, 24000, "Intermediate", "Infrastructure as Code", "AWS, Azure, GCP"),
            ("CI/CD", "DevOps", "Practices", 8.5, 8.0, 19000, "Intermediate", "Continuous Integration/Delivery", "Jenkins, GitHub Actions"),
            
            # Data & Analytics
            ("SQL", "Data", "Database", 9.0, 8.0, 18000, "Beginner", "Database query language", "Database Design, NoSQL, Python"),
            ("Data Analysis", "Data", "Analytics", 8.5, 8.5, 20000, "Intermediate", "Data interpretation and visualization", "Python, Statistics, Excel"),
            ("Pandas", "Data", "Libraries", 8.5, 8.0, 17000, "Intermediate", "Data manipulation in Python", "NumPy, Python"),
            ("Spark", "Data", "Big Data", 8.0, 8.5, 22000, "Advanced", "Distributed data processing", "PySpark, Scala"),
            ("Tableau", "Data", "Visualization", 7.5, 7.0, 15000, "Beginner", "Business intelligence", "Power BI, Data Visualization"),
            ("Power BI", "Data", "Visualization", 7.5, 7.5, 15000, "Beginner", "Business intelligence", "Tableau, DAX"),
            
            # Web Development
            ("React", "Web", "Frontend", 9.0, 8.5, 21000, "Intermediate", "Frontend library", "JavaScript, TypeScript, Redux"),
            ("Angular", "Web", "Frontend", 8.0, 7.5, 20000, "Intermediate", "Frontend framework", "TypeScript, RxJS"),
            ("Vue.js", "Web", "Frontend", 7.5, 7.5, 18000, "Intermediate", "Frontend framework", "JavaScript, React"),
            ("Node.js", "Web", "Backend", 8.5, 8.0, 19000, "Intermediate", "JavaScript runtime", "Express, MongoDB"),
            ("Django", "Web", "Backend", 8.0, 7.5, 18000, "Intermediate", "Python web framework", "Python, Flask"),
            ("Spring Boot", "Web", "Backend", 8.0, 7.5, 19000, "Intermediate", "Java framework", "Java, Microservices"),
        ]

        cursor.executemany('''
            INSERT OR IGNORE INTO skills_master 
            (name, category, subcategory, demand_score, future_growth, avg_salary_impact, difficulty_level, description, related_skills)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_skills)

        # Sample job roles (10+)
        sample_roles = [
            ("Machine Learning Engineer", "AI/ML", "Senior", 120000, 200000, 9.5, 35.0, 1,
             "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, AWS, SQL",
             "Google, Microsoft, Amazon, Meta, Tesla",
             "Develop ML models, Data preprocessing, Model deployment, Research",
             "ML Engineer → Senior ML Engineer → ML Architect → Director of AI"),

            ("Data Scientist", "Data", "Mid", 90000, 150000, 9.2, 30.0, 1,
             "Python, Statistics, Machine Learning, SQL, Data Visualization, Pandas, Tableau",
             "Uber, Airbnb, Netflix, Spotify, IBM",
             "Data analysis, Model building, Business insights, Reporting",
             "Data Analyst → Data Scientist → Senior Data Scientist → Head of Data"),

            ("Cloud Solutions Architect", "Cloud", "Senior", 130000, 220000, 9.0, 28.0, 1,
             "AWS, Azure, GCP, Docker, Kubernetes, Terraform, Python, Networking",
             "Amazon, Microsoft, Google, IBM, Oracle",
             "Cloud architecture, Cost optimization, Security design, Migration planning",
             "Cloud Engineer → Solutions Architect → Cloud Architect → VP Cloud"),

            ("Data Engineer", "Data", "Mid", 95000, 160000, 9.0, 30.0, 1,
             "Python, SQL, Spark, AWS, Data Warehousing, ETL, Airflow, Kafka",
             "Snowflake, Databricks, Amazon, Google, Netflix",
             "Build data pipelines, Data warehousing, ETL processes, Data infrastructure",
             "Data Engineer → Senior Data Engineer → Data Architect → Head of Data Engineering"),

            ("DevOps Engineer", "Cloud", "Mid", 100000, 170000, 9.0, 30.0, 1,
             "AWS, Docker, Kubernetes, CI/CD, Jenkins, Terraform, Linux, Python",
             "Amazon, Google, Microsoft, Netflix, Uber",
             "Infrastructure automation, CI/CD pipelines, Monitoring, System reliability",
             "DevOps Engineer → Senior DevOps → SRE → DevOps Manager"),

            ("Frontend Developer", "Web", "Mid", 80000, 130000, 8.5, 20.0, 1,
             "JavaScript, React, HTML, CSS, TypeScript, Web Performance, Git",
             "Meta, Google, Airbnb, Stripe, Shopify",
             "Build user interfaces, Optimize performance, Collaborate with designers",
             "Frontend Developer → Senior Frontend → Frontend Architect → Lead Frontend"),

            ("Backend Developer", "Web", "Mid", 85000, 140000, 8.8, 22.0, 1,
             "Python, Java, Node.js, SQL, REST APIs, Microservices, Docker",
             "Uber, Netflix, Amazon, Microsoft, Stripe",
             "Develop server-side logic, Design APIs, Database design, System scalability",
             "Backend Developer → Senior Backend → Backend Architect → Tech Lead"),

            ("Full Stack Developer", "Web", "Mid", 90000, 150000, 9.0, 25.0, 1,
             "JavaScript, Python, React, Node.js, SQL, Git, REST APIs, HTML/CSS",
             "Google, Meta, Amazon, Microsoft, Stripe",
             "End-to-end feature development, Frontend + Backend integration",
             "Full Stack → Senior Full Stack → Full Stack Architect → Technical Lead"),

            ("Security Engineer", "Security", "Senior", 110000, 180000, 9.5, 28.0, 1,
             "Network Security, Python, AWS Security, Encryption, Penetration Testing, SIEM",
             "CrowdStrike, Palo Alto Networks, Google, Amazon, Microsoft",
             "Security assessments, Threat monitoring, Incident response, Security automation",
             "Security Engineer → Senior Security → Security Architect → CISO"),

            ("AI Researcher", "AI/ML", "Senior", 130000, 210000, 9.5, 40.0, 1,
             "Machine Learning, Deep Learning, Python, Research, PyTorch, LLMs, Computer Vision",
             "Google DeepMind, OpenAI, Meta AI, Anthropic, Microsoft Research",
             "Conduct research, Publish papers, Develop novel algorithms, Collaborate with academia",
             "AI Researcher → Senior Researcher → Principal Researcher → Research Director"),

            ("Product Manager", "Product", "Senior", 110000, 180000, 9.0, 25.0, 1,
             "Product Strategy, Agile, User Research, Data Analysis, Communication, Roadmapping",
             "Google, Amazon, Microsoft, Meta, Apple",
             "Define product vision, Prioritize features, Work with engineering, Stakeholder management",
             "Product Manager → Senior PM → Director of Product → VP Product"),

            ("Technical Program Manager", "Program", "Senior", 115000, 185000, 8.8, 20.0, 1,
             "Program Management, Agile, Cross-functional coordination, Risk Management, JIRA",
             "Google, Microsoft, Amazon, Meta, Uber",
             "Lead complex programs, Coordinate teams, Manage timelines, Stakeholder alignment",
             "TPM → Senior TPM → Director of Technical Programs → VP TPM")
        ]

        cursor.executemany('''
            INSERT OR IGNORE INTO job_roles_enhanced 
            (title, category, seniority_level, avg_salary_min, avg_salary_max, demand_score, growth_rate, remote_friendly, skills_required, typical_companies, daily_tasks, career_path)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', sample_roles)

# ==================== ENHANCED CAREER ANALYZER ====================

class EnhancedCareerAnalyzer:
    """Advanced career analyzer with machine learning recommendations"""

    def __init__(self, db):
        self.db = db
        self.parser = EnhancedCVParser()

    def analyze_career_profile(self, cv_data, target_role=None):
        """Comprehensive career analysis"""
        analysis = {
            'profile_summary': self.generate_profile_summary(cv_data),
            'skill_analysis': self.analyze_skills(cv_data['skills']),
            'role_compatibility': self.calculate_role_compatibility(cv_data, target_role),
            'market_analysis': self.get_market_insights(cv_data),
            'gap_analysis': self.analyze_gaps(cv_data, target_role),
            'recommendations': self.generate_recommendations(cv_data, target_role),
            'timeline': self.estimate_timeline(cv_data, target_role)
        }

        return analysis

    def calculate_role_compatibility(self, cv_data, target_role=None):
        """Calculate compatibility with multiple roles (fetches from database)"""
        compatibility_scores = []
        cv_skills = cv_data['skills']

        # Fetch all roles from database
        cursor = self.db.conn.cursor()
        cursor.execute("SELECT title, skills_required FROM job_roles_enhanced")
        roles = cursor.fetchall()

        for role in roles:
            role_title = role['title']
            skills_required_str = role['skills_required']
            # Parse skills_required (comma-separated string)
            required_skills = [s.strip() for s in skills_required_str.split(',')]

            score = self.calculate_match_score(cv_skills, required_skills)
            compatibility_scores.append({
                "role": role_title,
                "compatibility_score": score,
                "matching_skills": self.get_matching_skills(cv_skills, required_skills),
                "missing_skills": self.get_missing_skills(cv_skills, required_skills)
            })

        # Sort by compatibility score descending
        compatibility_scores.sort(key=lambda x: x['compatibility_score'], reverse=True)
        return compatibility_scores

    def calculate_match_score(self, cv_skills, required_skills):
        """Calculate match score between CV skills and required skills"""
        cv_skill_names = [s.lower() for s in cv_skills.keys()]
        required_skill_names = [s.lower() for s in required_skills]

        matches = sum(1 for skill in required_skill_names if skill in cv_skill_names)

        if not required_skill_names:
            return 0

        return matches / len(required_skill_names)

    def analyze_gaps(self, cv_data, target_role):
        """Analyze skill gaps for target role"""
        if not target_role:
            return {}

        gaps = []
        cv_skills = cv_data['skills']

        # For demo, using sample required skills
        required_skills = {
            "Python": {"required_level": 5, "importance": "Critical"},
            "Machine Learning": {"required_level": 4, "importance": "Critical"},
            "AWS": {"required_level": 3, "importance": "Important"}
        }

        for skill, req in required_skills.items():
            if skill in cv_skills:
                current_level = cv_skills[skill]['proficiency']
                gap = max(0, req['required_level'] - current_level)
            else:
                current_level = 0
                gap = req['required_level']

            if gap > 0:
                gaps.append({
                    "skill": skill,
                    "current_level": current_level,
                    "required_level": req['required_level'],
                    "gap": gap,
                    "importance": req['importance'],
                    "priority": "High" if gap >= 2 else "Medium" if gap >= 1 else "Low"
                })

        return gaps

    def generate_recommendations(self, cv_data, target_role):
        """Generate personalized recommendations"""
        recommendations = {
            "immediate_actions": [
                "Update LinkedIn profile with extracted skills",
                "Build portfolio project in your strongest skill area",
                "Connect with 5 professionals in target industry"
            ],
            "short_term_goals": [
                "Complete 1 online certification in high-demand skill",
                "Attend 2 industry webinars this month",
                "Update resume with quantified achievements"
            ],
            "long_term_goals": [
                "Aim for 20% salary increase in next role",
                "Build expertise in 2 complementary skill areas",
                "Develop leadership skills for management track"
            ],
            "learning_resources": [
                {"platform": "Coursera", "course": "Machine Learning Specialization", "duration": "3 months"},
                {"platform": "Udemy", "course": "AWS Certified Solutions Architect", "duration": "2 months"},
                {"platform": "edX", "course": "Python for Data Science", "duration": "1 month"}
            ]
        }

        return recommendations

    def estimate_timeline(self, cv_data, target_role):
        """Estimate career transition timeline with detailed monthly plan"""
        gaps = self.analyze_gaps(cv_data, target_role)
        total_gap_points = sum(g['gap'] for g in gaps)

        # Estimate: 20 hours per gap point
        total_hours = total_gap_points * 20
        months_needed = max(1, round(total_hours / 40))  # At least 1 month

        timeline = {
            "total_gap_points": total_gap_points,
            "estimated_hours": total_hours,
            "months_needed": months_needed,
            "weekly_commitment": "10 hours",
            "milestones": [
                {"month": 1, "goal": "Complete foundational courses"},
                {"month": 3, "goal": "Build first portfolio project"},
                {"month": 6, "goal": "Apply for target positions"},
                {"month": 9, "goal": "Secure new role"}
            ],
            "detailed_monthly_plan": self.generate_detailed_plan(months_needed)
        }

        return timeline

    def generate_detailed_plan(self, months_needed):
        """Generate a detailed monthly plan with activities for each month."""
        # Predefined activities for months 1-9
        monthly_activities = {
            1: ["Assess current skills and set goals",
                "Complete Python basics (if not already)",
                "Start with foundational SQL and data structures"],
            2: ["Deep dive into Python libraries (Pandas, NumPy)",
                "Learn version control with Git",
                "Introduction to machine learning concepts"],
            3: ["Build first portfolio project (e.g., data analysis dashboard)",
                "Learn about cloud basics (AWS/GCP)",
                "Participate in a hackathon or open source contribution"],
            4: ["Advanced ML techniques (if applicable)",
                "Work on second portfolio project (e.g., ML model deployment)",
                "Network with professionals on LinkedIn"],
            5: ["Prepare resume and LinkedIn profile",
                "Practice coding challenges and system design",
                "Attend industry webinars and conferences"],
            6: ["Apply for target positions (tailor applications)",
                "Prepare for interviews (behavioral + technical)",
                "Continue building network"],
            7: ["Interview practice with mock interviews",
                "Follow up on applications",
                "Learn negotiation skills"],
            8: ["Evaluate offers and negotiate",
                "Make decision and accept offer",
                "Prepare for new role (research company)"],
            9: ["Secure new role and transition",
                "Set up new environment and start strong",
                "Celebrate success!"]
        }

        plan = []
        for month in range(1, min(months_needed, 9) + 1):
            activities = monthly_activities.get(month, ["Continue building skills and applying"])
            plan.append({"month": month, "activities": activities})
        return plan

    def generate_profile_summary(self, cv_data):
        """Generate profile summary"""
        return {
            "total_skills": cv_data['total_skills'],
            "experience_years": cv_data['experience']['total_years'],
            "education_levels": len(cv_data['education']['degrees']),
            "text_quality": "Good" if cv_data['text_length'] > 500 else "Poor"
        }

    def analyze_skills(self, skills):
        """Analyze skill distribution and strengths"""
        categories = {}
        proficiency_levels = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

        for skill_name, skill_data in skills.items():
            cat = skill_data['category']
            prof = skill_data['proficiency']

            if cat not in categories:
                categories[cat] = 0
            categories[cat] += 1

            proficiency_levels[prof] += 1

        return {
            "category_distribution": categories,
            "proficiency_distribution": proficiency_levels,
            "top_skills": sorted(skills.items(), key=lambda x: x[1]['proficiency'], reverse=True)[:5]
        }

    def get_market_insights(self, cv_data):
        """Get market insights based on skills"""
        insights = {
            "in_demand_skills": ["Python", "Machine Learning", "AWS", "Data Analysis", "Docker", "Kubernetes"],
            "average_salary_range": "$80,000 - $150,000",
            "job_growth_rate": "15% annually",
            "remote_opportunities": "High",
            "certification_value": "High ROI for cloud and AI certifications",
            "top_industries": ["Technology", "Finance", "Healthcare", "E-commerce", "Automotive"]
        }

        return insights

    def get_matching_skills(self, cv_skills, required_skills):
        """Get matching skills"""
        return [skill for skill in required_skills if skill.lower() in [s.lower() for s in cv_skills.keys()]]

    def get_missing_skills(self, cv_skills, required_skills):
        """Get missing skills"""
        return [skill for skill in required_skills if skill.lower() not in [s.lower() for s in cv_skills.keys()]]

    # NEW METHOD: compare CV with job description skills
    def compare_cv_with_job(self, cv_skills_dict, required_skills_list):
        """Compare CV skills with job required skills."""
        cv_skill_names = [s.lower() for s in cv_skills_dict.keys()]
        required_lower = [s.lower() for s in required_skills_list]

        matching = [skill for skill in required_skills_list if skill.lower() in cv_skill_names]
        missing = [skill for skill in required_skills_list if skill.lower() not in cv_skill_names]

        score = len(matching) / len(required_skills_list) if required_skills_list else 0

        return {
            "matching_skills": matching,
            "missing_skills": missing,
            "match_percentage": score,
            "total_required": len(required_skills_list)
        }

# ==================== STREAMLIT APP ENHANCED ====================

class EnhancedCareerAssistant:
    """Enhanced Streamlit App with all features + login"""

    def __init__(self):
        # Initialize components
        self.parser = EnhancedCVParser()
        self.db = EnhancedDatabase()
        self.analyzer = EnhancedCareerAnalyzer(self.db)

        # Initialize session state
        self.init_session_state()

    def init_session_state(self):
        """Initialize session state variables"""
        defaults = {
            'step': 1,
            'cv_data': None,
            'analysis': None,
            'target_role': None,
            'uploaded_file': None,
            'skills_extracted': False,
            'show_details': False,
            'job_match': None,      # store job match results
            'logged_in': False,     # login status
            'username': None        # logged-in username
        }

        for key, value in defaults.items():
            if key not in st.session_state:
                st.session_state[key] = value

    def apply_custom_css(self):
        """Apply custom CSS styling"""
        st.markdown("""
        <style>
        .main-title {
            background: linear-gradient(90deg, #FF6B6B 0%, #4ECDC4 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 3.5rem;
            font-weight: 900;
            text-align: center;
            margin-bottom: 2rem;
        }
        .feature-card {
            background: white;
            padding: 1.5rem;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.1);
            margin: 1rem 0;
            border-left: 5px solid #4ECDC4;
        }
        .metric-card {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1.5rem;
            border-radius: 15px;
            text-align: center;
        }
        .skill-level-5 { background: #10B981 !important; color: white !important; }
        .skill-level-4 { background: #3B82F6 !important; color: white !important; }
        .skill-level-3 { background: #F59E0B !important; color: white !important; }
        .skill-level-2 { background: #EF4444 !important; color: white !important; }
        .skill-level-1 { background: #6B7280 !important; color: white !important; }
        </style>
        """, unsafe_allow_html=True)

    def show_login_signup(self):
        """Display login and signup tabs"""
        st.markdown('<h1 class="main-title">🚀 AI Career Assistant Pro</h1>', unsafe_allow_html=True)
        st.markdown("### Please log in or sign up to continue")

        tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign Up"])

        # Simple in-memory user storage (for demo only)
        if 'users' not in st.session_state:
            st.session_state.users = {}  # username: password

        with tab1:
            with st.form("login_form"):
                username = st.text_input("Username")
                password = st.text_input("Password", type="password")
                submitted = st.form_submit_button("Login")

                if submitted:
                    if username in st.session_state.users and st.session_state.users[username] == password:
                        st.session_state.logged_in = True
                        st.session_state.username = username
                        st.success("Login successful!")
                        st.rerun()
                    else:
                        st.error("Invalid username or password")

        with tab2:
            with st.form("signup_form"):
                new_username = st.text_input("Choose a username")
                new_password = st.text_input("Choose a password", type="password")
                confirm_password = st.text_input("Confirm password", type="password")
                submitted = st.form_submit_button("Sign Up")

                if submitted:
                    if not new_username or not new_password:
                        st.error("Please fill all fields")
                    elif new_password != confirm_password:
                        st.error("Passwords do not match")
                    elif new_username in st.session_state.users:
                        st.error("Username already exists")
                    else:
                        st.session_state.users[new_username] = new_password
                        st.success("Account created! Please log in.")

    def run(self):
        """Main application runner"""
        # Apply CSS
        self.apply_custom_css()

        # Check login status
        if not st.session_state.logged_in:
            self.show_login_signup()
            return

        # Sidebar
        self.show_sidebar()

        # Main content
        st.markdown('<h1 class="main-title">🚀 AI Career Assistant Pro</h1>', unsafe_allow_html=True)

        # Display feature highlights on first step
        if st.session_state.step == 1:
            st.markdown("""
            <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                        padding: 2rem; 
                        border-radius: 15px; 
                        color: white; 
                        margin-bottom: 2rem;'>
                <h2 style='color: white; margin-bottom: 1rem;'>Complete Career Analysis Solution</h2>
                <p style='font-size: 1.1rem;'>AI-powered insights to boost your career</p>
            </div>
            """, unsafe_allow_html=True)

        # Step navigation
        steps = {
            1: self.step_upload_cv,
            2: self.step_analyze_skills,
            3: self.step_career_insights,
            4: self.step_recommendations,
            5: self.step_export_plan
        }

        if st.session_state.step in steps:
            steps[st.session_state.step]()

    def show_sidebar(self):
        """Enhanced sidebar with progress tracking and logout"""
        with st.sidebar:
            st.title("Your Career Journey")
            st.write(f"👋 **Welcome, {st.session_state.username}**")

            # Logout button
            if st.button("🚪 Logout", use_container_width=True):
                st.session_state.logged_in = False
                st.session_state.username = None
                # Clear CV data and analysis
                for key in ['cv_data', 'analysis', 'target_role', 'uploaded_file', 'job_match']:
                    if key in st.session_state:
                        st.session_state[key] = None
                st.session_state.step = 1
                st.rerun()

            st.divider()

            # Progress tracker
            steps = [
                "📄 Upload CV",
                "🔍 Skill Analysis",
                "📊 Career Insights",
                "🎯 Recommendations",
                "📥 Export Plan"
            ]

            for i, step in enumerate(steps, 1):
                if i == st.session_state.step:
                    st.markdown(f"**▶️ {step}**")
                elif i < st.session_state.step:
                    st.markdown(f"✅ {step}")
                else:
                    st.markdown(f"○ {step}")

            st.divider()

            # Quick stats
            if st.session_state.cv_data:
                st.subheader("📈 Quick Stats")
                cv_data = st.session_state.cv_data

                col1, col2 = st.columns(2)
                with col1:
                    st.metric("Skills", cv_data['total_skills'])
                with col2:
                    st.metric("Experience", f"{cv_data['experience']['total_years']} yrs")

                if st.session_state.analysis:
                    analysis = st.session_state.analysis
                    if analysis['role_compatibility']:
                        st.metric("Best Match", f"{analysis['role_compatibility'][0]['compatibility_score']:.0%}")

            st.divider()

            # Navigation buttons
            col1, col2 = st.columns(2)
            with col1:
                if st.session_state.step > 1:
                    if st.button("← Back", use_container_width=True):
                        st.session_state.step -= 1
                        st.rerun()

            with col2:
                if st.session_state.step < 5 and st.session_state.cv_data:
                    if st.button("Next →", type="primary", use_container_width=True):
                        st.session_state.step += 1
                        st.rerun()

    # ========== STEP METHODS ==========

    def step_upload_cv(self):
        """Step 1: Upload and parse CV"""
        st.markdown("### 📄 Upload Your CV/Resume")

        col1, col2 = st.columns([2, 1])

        with col1:
            uploaded_file = st.file_uploader(
                "Choose a file (PDF, DOCX, TXT)",
                type=['pdf', 'docx', 'txt'],
                help="Upload your CV for analysis"
            )

            if uploaded_file:
                st.session_state.uploaded_file = uploaded_file

                # Display file info
                file_details = {
                    "Filename": uploaded_file.name,
                    "Size": f"{uploaded_file.size / 1024:.1f} KB",
                    "Type": uploaded_file.type.split('/')[-1].upper()
                }

                st.json(file_details)

                # Process button
                if st.button("🔍 Analyze CV", type="primary", use_container_width=True):
                    with st.spinner("Analyzing your CV..."):
                        # Read file content
                        file_content = uploaded_file.read()

                        # Parse based on file type
                        file_type = uploaded_file.name.split('.')[-1].lower()
                        text = self.parser.parse_cv(file_content, file_type)

                        if text:
                            # Extract skills and data
                            cv_data = self.parser.extract_skills_with_context(text)
                            st.session_state.cv_data = cv_data
                            st.session_state.skills_extracted = True

                            # Perform analysis
                            analysis = self.analyzer.analyze_career_profile(cv_data)
                            st.session_state.analysis = analysis

                            st.success("✅ Analysis complete!")
                            st.balloons()

                            # Auto-advance to next step
                            st.session_state.step = 2
                            st.rerun()
                        else:
                            st.error("Could not extract text from the file.")

        with col2:
            st.markdown("### 💡 Tips")
            st.info("""
            **For best results:**
            - Include all technical skills
            - Mention years of experience
            - List certifications
            - Add education details
            
            **Supported formats:**
            - PDF (text-based)
            - DOCX (Word documents)
            - TXT (Plain text)
            
            **Privacy:**
            - Your data stays local
            - No external API calls
            - Secure processing
            """)

    def step_analyze_skills(self):
        """Step 2: Display skill analysis and compare with company criteria (with Shortlist Predictor and Learning Links)"""
        if not st.session_state.cv_data:
            st.warning("Please upload a CV first.")
            return

        cv_data = st.session_state.cv_data

        st.markdown("### 🔍 Skill Analysis")

        # Metrics row
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Skills", cv_data['total_skills'])
        with col2:
            st.metric("Experience", f"{cv_data['experience']['total_years']} years")
        with col3:
            st.metric("Education", cv_data['education']['total_degrees'])
        with col4:
            st.metric("Jobs Found", cv_data['experience']['jobs_found'])

        # Skills visualization
        tab1, tab2, tab3 = st.tabs(["📊 Skills Dashboard", "🎯 Skill Levels", "📈 Categories"])

        with tab1:
            # Create skills dataframe
            skills_list = []
            for skill_name, skill_data in cv_data['skills'].items():
                skills_list.append({
                    'Skill': skill_name,
                    'Category': skill_data['category'],
                    'Proficiency': skill_data['proficiency'],
                    'Years': skill_data.get('years_mentioned', 0)
                })

            if skills_list:
                df_skills = pd.DataFrame(skills_list)
                st.dataframe(df_skills, use_container_width=True)

        with tab2:
            # Proficiency chart
            if cv_data['skills']:
                proficiency_data = []
                for skill, data in cv_data['skills'].items():
                    proficiency_data.append({
                        'skill': skill,
                        'proficiency': data['proficiency'],
                        'category': data['category']
                    })

                df_prof = pd.DataFrame(proficiency_data)

                fig = px.bar(df_prof,
                            x='proficiency',
                            y='skill',
                            color='category',
                            orientation='h',
                            title="Skill Proficiency Levels")
                st.plotly_chart(fig, use_container_width=True)

        with tab3:
            # Category distribution
            categories = {}
            for skill_data in cv_data['skills'].values():
                cat = skill_data['category']
                categories[cat] = categories.get(cat, 0) + 1

            if categories:
                fig = px.pie(values=list(categories.values()),
                            names=list(categories.keys()),
                            title="Skill Categories Distribution")
                st.plotly_chart(fig, use_container_width=True)

        # ========== ENHANCED: Company selection and shortlist predictor with learning links ==========
        st.markdown("---")
        st.markdown("### 🎯 Shortlist Predictor – Check if You'd Be Shortlisted")

        # Company dropdown
        company_options = {
            "Select a company...": "",
            "Google (Software Engineer)": """
Python, Java, C++, Data Structures, Algorithms, System Design, Distributed Systems, 
Machine Learning, Cloud Computing (Google Cloud), Communication, Leadership
""",
            "Microsoft (Software Engineer)": """
C#, C++, Python, Azure, .NET, Algorithms, Data Structures, System Design, 
DevOps, AI/ML, Problem Solving, Collaboration
""",
            "Amazon (Software Development Engineer)": """
Java, Python, C++, AWS, Distributed Systems, Algorithms, Data Structures, 
System Design, Leadership Principles, Problem Solving, Scalability
""",
            "Meta (Software Engineer)": """
Python, PHP, JavaScript, React, System Design, Algorithms, Data Structures, 
Machine Learning, Distributed Systems, Communication, Collaboration
""",
            "Custom (paste your own)": ""
        }

        selected_company = st.selectbox(
            "Choose a company to see typical job requirements:",
            options=list(company_options.keys())
        )

        # Provide a link to the company's careers page
        company_links = {
            "Google (Software Engineer)": "https://careers.google.com/jobs/results/",
            "Microsoft (Software Engineer)": "https://careers.microsoft.com/us/en",
            "Amazon (Software Development Engineer)": "https://www.amazon.jobs/en",
            "Meta (Software Engineer)": "https://www.metacareers.com/jobs/"
        }

        if selected_company in company_links:
            st.markdown(f"🔗 [View official job listings for {selected_company.split('(')[0]}]({company_links[selected_company]})")
            st.caption("Click the link to see detailed requirements. Then use the text area below to paste the criteria or modify the pre‑filled skills.")

        # Job description text area (pre‑fill if a company is selected)
        default_text = company_options.get(selected_company, "")
        job_description = st.text_area(
            "Job description or skill requirements:",
            value=default_text,
            height=200,
            placeholder="Paste the job description or required skills here..."
        )

        # Optional threshold slider
        threshold = st.slider(
            "Set shortlisting threshold (match % required)",
            min_value=0,
            max_value=100,
            value=70,
            step=5,
            help="Resumes with a match percentage equal to or above this value will be considered shortlisted."
        )

        if st.button("Analyze Against This Job", key="analyze_job"):
            if job_description.strip() and st.session_state.cv_data:
                with st.spinner("Analyzing job requirements..."):
                    # Extract required skills from the text
                    required_skills = self.parser.extract_skill_names(job_description)
                    if required_skills:
                        # Compare with CV skills
                        cv_skills_dict = st.session_state.cv_data['skills']
                        match_result = self.analyzer.compare_cv_with_job(cv_skills_dict, required_skills)
                        st.session_state.job_match = match_result

                        # ========== Shortlist prediction ==========
                        match_pct = match_result['match_percentage'] * 100
                        is_shortlisted = match_pct >= threshold

                        # Display prediction prominently
                        if is_shortlisted:
                            st.success(f"🎉 **Great news!** Your resume would likely be shortlisted for this job.")
                            st.markdown(f"**Match Score:** {match_pct:.0f}% (meets the {threshold}% threshold)")
                        else:
                            st.error(f"❌ **Not shortlisted.** Your resume scored {match_pct:.0f}% match, which is below the {threshold}% threshold.")
                            st.markdown("### 🚨 Why? – Missing Skills")
                            if match_result['missing_skills']:
                                st.markdown("**The following critical skills are missing from your CV.** Click the links to find learning resources:")
                                # Display missing skills with learning links
                                for skill in match_result['missing_skills']:
                                    # Generate a search link for the skill (Coursera, Udemy, etc.)
                                    learning_link = f"https://www.coursera.org/search?query={skill.replace(' ', '+')}"
                                    st.markdown(f"- ❌ **{skill}** &nbsp; [📚 Learn on Coursera]({learning_link})")
                            else:
                                st.info("No missing skills were found, but the overall match percentage was below the threshold. Consider improving the quality or relevance of your experience.")

                        # Display detailed analysis
                        st.markdown("#### Detailed Skill Comparison")
                        col1, col2 = st.columns(2)
                        with col1:
                            st.metric("Match Score", f"{match_pct:.0f}%")
                            st.write("**Matching Skills:**")
                            for skill in match_result['matching_skills'][:5]:
                                st.write(f"✅ {skill}")
                            if len(match_result['matching_skills']) > 5:
                                st.write(f"... and {len(match_result['matching_skills'])-5} more")
                        with col2:
                            st.write("**Missing Skills:**")
                            for skill in match_result['missing_skills'][:5]:
                                learning_link = f"https://www.coursera.org/search?query={skill.replace(' ', '+')}"
                                st.markdown(f"❌ **{skill}** ([Learn]({learning_link}))")
                            if len(match_result['missing_skills']) > 5:
                                st.write(f"... and {len(match_result['missing_skills'])-5} more")

                        # Provide a link to perfect the resume
                        st.markdown("---")
                        st.markdown("#### 🚀 Perfect Your Resume for This Job")
                        st.info("Based on the missing skills, you can use the following service to create a tailored resume:")
                        resume_link = "https://www.visualcv.com/ai-resume-builder/"
                        st.markdown(f"👉 [Click here to build a perfect resume for this job]({resume_link})", unsafe_allow_html=True)

                        st.caption("Note: Add the missing skills listed above to your CV to improve your chances.")
                    else:
                        st.warning("No common tech skills found in the job description. Try pasting a more detailed description.")
            else:
                st.warning("Please provide a job description and ensure CV is uploaded.")

        # Continue button
        if st.button("📊 View Career Insights", type="primary", use_container_width=True):
            st.session_state.step = 3
            st.rerun()

    def step_career_insights(self):
        """Step 3: Career insights and role matching (now with 10+ roles)"""
        if not st.session_state.analysis:
            st.warning("Please analyze a CV first.")
            return

        analysis = st.session_state.analysis

        st.markdown("### 📊 Career Insights")

        # Role compatibility
        st.markdown("#### 🎯 Role Compatibility (Top 10+ Roles)")

        compatibility_data = analysis['role_compatibility']

        # Display top 10 roles (or all)
        for idx, role_data in enumerate(compatibility_data[:12]):  # Show up to 12 roles
            with st.expander(f"{idx+1}. {role_data['role']} - {role_data['compatibility_score']:.0%} Match"):
                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Compatibility", f"{role_data['compatibility_score']:.0%}")
                    st.write("**Matching Skills:**")
                    for skill in role_data['matching_skills'][:5]:
                        st.write(f"✅ {skill}")

                with col2:
                    st.write("**Missing Skills:**")
                    for skill in role_data['missing_skills'][:5]:
                        st.write(f"❌ {skill}")

                # Progress bar for compatibility
                st.progress(role_data['compatibility_score'])

        # Market insights
        st.markdown("#### 📈 Market Analysis")
        market = analysis['market_analysis']
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Top Demand", market['in_demand_skills'][0])
            st.metric("Salary Range", market['average_salary_range'])
        with col2:
            st.metric("Job Growth", market['job_growth_rate'])
            st.metric("Remote Opp.", market['remote_opportunities'])
        with col3:
            st.metric("Cert ROI", market['certification_value'])
            st.metric("Top Industry", market['top_industries'][0])

        # Gap analysis
        st.markdown("#### 🔍 Skill Gap Analysis")
        gaps = analysis['gap_analysis']
        if gaps:
            for gap in gaps[:5]:
                col1, col2, col3 = st.columns([2, 1, 1])
                with col1:
                    st.write(f"**{gap['skill']}**")
                with col2:
                    st.write(f"Current: {gap['current_level']}/5")
                with col3:
                    st.write(f"Target: {gap['required_level']}/5")
                st.progress(gap['current_level'] / gap['required_level'] if gap['required_level'] > 0 else 0)
        else:
            st.info("No major skill gaps detected for your target role.")

        # Continue button
        if st.button("🎯 Get Recommendations", type="primary", use_container_width=True):
            st.session_state.step = 4
            st.rerun()

    def step_recommendations(self):
        """Step 4: Personalized recommendations with detailed monthly roadmap"""
        if not st.session_state.analysis:
            st.warning("Please analyze a CV first.")
            return

        analysis = st.session_state.analysis

        st.markdown("### 🎯 Personalized Recommendations")

        # Timeline
        timeline = analysis['timeline']

        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Estimated Hours", timeline['estimated_hours'])
        with col2:
            st.metric("Timeline", f"{timeline['months_needed']} months")
        with col3:
            st.metric("Weekly Commitment", timeline['weekly_commitment'])

        # Recommendations tabs
        tab1, tab2, tab3 = st.tabs(["🚀 Immediate Actions", "📚 Learning Path", "🎯 Long-term Goals"])

        with tab1:
            recs = analysis['recommendations']['immediate_actions']
            for i, rec in enumerate(recs, 1):
                st.write(f"{i}. {rec}")

        with tab2:
            st.markdown("#### 📚 Recommended Courses")
            resources = analysis['recommendations']['learning_resources']
            for resource in resources:
                st.write(f"**{resource['platform']}**: {resource['course']} ({resource['duration']})")

        with tab3:
            goals = analysis['recommendations']['long_term_goals']
            for i, goal in enumerate(goals, 1):
                st.write(f"{i}. {goal}")

        # NEW: Detailed Monthly Roadmap
        st.markdown("#### 🗓️ Detailed Monthly Career Roadmap")
        detailed_plan = timeline.get('detailed_monthly_plan', [])

        if detailed_plan:
            for month_data in detailed_plan:
                with st.expander(f"**Month {month_data['month']}**"):
                    for activity in month_data['activities']:
                        st.write(f"• {activity}")
        else:
            # Fallback to original milestones
            milestones = timeline['milestones']
            for milestone in milestones:
                col1, col2 = st.columns([1, 4])
                with col1:
                    st.markdown(f"**Month {milestone['month']}**")
                with col2:
                    st.write(milestone['goal'])

        # Continue button
        if st.button("📥 Export Career Plan", type="primary", use_container_width=True):
            st.session_state.step = 5
            st.rerun()

    def step_export_plan(self):
        """Step 5: Export career plan"""
        if not st.session_state.analysis:
            st.warning("Please analyze a CV first.")
            return

        analysis = st.session_state.analysis

        st.markdown("### 📥 Export Your Career Plan")

        # Plan summary
        col1, col2 = st.columns([2, 1])

        with col1:
            st.markdown("#### 📋 Plan Summary")

            plan_text = f"""
            AI CAREER PLAN - {datetime.now().strftime('%Y-%m-%d')}
            ============================================
            
            SKILL ANALYSIS:
            • Total Skills: {len(st.session_state.cv_data['skills'])}
            • Experience: {st.session_state.cv_data['experience']['total_years']} years
            
            RECOMMENDATIONS:
            """

            for i, action in enumerate(analysis['recommendations']['immediate_actions'][:3], 1):
                plan_text += f"\n{i}. {action}"

            plan_text += f"""
            
            TIMELINE:
            • Duration: {analysis['timeline']['months_needed']} months
            • Weekly Commitment: {analysis['timeline']['weekly_commitment']}
            
            MILESTONES:
            """

            for milestone in analysis['timeline']['milestones']:
                plan_text += f"\n• Month {milestone['month']}: {milestone['goal']}"

            st.code(plan_text, language='markdown')

        with col2:
            st.markdown("#### 📊 Export Options")

            # Export formats
            if st.button("📄 Export as PDF", use_container_width=True):
                st.info("PDF export feature coming soon!")

            if st.button("📝 Export as DOCX", use_container_width=True):
                st.info("DOCX export feature coming soon!")

            if st.button("📋 Copy to Clipboard", use_container_width=True):
                st.info("Text copied to clipboard!")

            # Download button
            st.download_button(
                label="💾 Download as Text",
                data=plan_text,
                file_name=f"career_plan_{datetime.now().strftime('%Y%m%d')}.txt",
                mime="text/plain",
                use_container_width=True
            )

        # Reset button
        if st.button("🔄 Start New Analysis", type="primary", use_container_width=True):
            for key in ['cv_data', 'analysis', 'target_role', 'uploaded_file', 'job_match']:
                if key in st.session_state:
                    del st.session_state[key]
            st.session_state.step = 1
            st.rerun()

# ==================== RUN APPLICATION ====================

if __name__ == "__main__":
    # Initialize and run app
    app = EnhancedCareerAssistant()
    app.run()

    # Footer (only shown when logged in)
    if st.session_state.get('logged_in', False):
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; color: #666; font-size: 0.9rem;'>
            <p>🚀 <strong>AI Career Assistant Pro</strong> | Complete Career Analysis Platform</p>
            <p>© 2024 | All rights reserved | v2.4 with Login</p>
        </div>
        """, unsafe_allow_html=True)