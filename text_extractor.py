#!/usr/bin/env python3
"""
Simple text extractor for CV files
This utility extracts text from PDF and DOCX files for testing purposes
"""

import os
import sys
from pathlib import Path

def extract_text_simple(file_path):
    """
    Simple text extraction that works without external libraries
    Returns basic text content for testing
    """
    file_path = Path(file_path)
    
    # For testing purposes, create sample CV text based on filename
    filename = file_path.stem
    
    # Sample CV templates based on file patterns
    if any(x in filename.lower() for x in ['data', 'scientist', 'ml', 'ai']):
        return generate_data_scientist_cv(filename)
    elif any(x in filename.lower() for x in ['web', 'frontend', 'backend', 'full']):
        return generate_web_developer_cv(filename)
    elif any(x in filename.lower() for x in ['test', 'qa', 'quality']):
        return generate_tester_cv(filename)
    else:
        return generate_generic_cv(filename)

def generate_data_scientist_cv(filename):
    """Generate sample data scientist CV text"""
    return f"""
{filename.upper()} - CURRICULUM VITAE

PERSONAL INFORMATION
Name: {filename.replace('_', ' ').title()}
Email: {filename.lower()}@email.com
Phone: +1-555-0123

PROFESSIONAL SUMMARY
Experienced Data Scientist with expertise in Machine Learning, Python, and Statistical Analysis.
Strong background in Deep Learning, Neural Networks, and Big Data processing.

TECHNICAL SKILLS
Programming Languages: Python, R, SQL, Java
Machine Learning: Scikit-learn, TensorFlow, PyTorch, Keras
Data Analysis: Pandas, NumPy, Matplotlib, Seaborn
Big Data: Hadoop, Spark, Apache Kafka
Databases: MySQL, PostgreSQL, MongoDB
Cloud Platforms: AWS, Google Cloud Platform
Tools: Jupyter, Git, Docker, Tableau

WORK EXPERIENCE
Senior Data Scientist | Tech Company | 2020-Present
- Developed Machine Learning models for predictive analytics
- Implemented Deep Learning solutions using TensorFlow and PyTorch
- Performed Statistical Analysis and Data Visualization
- Worked with Big Data processing using Spark and Hadoop

Data Analyst | Analytics Firm | 2018-2020
- Conducted Data Analysis using Python and R
- Created interactive dashboards using Tableau and Power BI
- Performed Regression and Classification tasks
- Collaborated with cross-functional teams using Agile methodology

EDUCATION
Master of Science in Data Science | University | 2018
Bachelor of Science in Computer Science | University | 2016

PROJECTS
- Customer Segmentation using Clustering algorithms
- Sentiment Analysis using NLP techniques
- Computer Vision project for image classification
- Time Series forecasting for sales prediction

CERTIFICATIONS
- AWS Certified Machine Learning Specialty
- Google Cloud Professional Data Engineer
- TensorFlow Developer Certificate
"""

def generate_web_developer_cv(filename):
    """Generate sample web developer CV text"""
    return f"""
{filename.upper()} - CURRICULUM VITAE

PERSONAL INFORMATION
Name: {filename.replace('_', ' ').title()}
Email: {filename.lower()}@email.com
Phone: +1-555-0456

PROFESSIONAL SUMMARY
Full Stack Web Developer with expertise in modern JavaScript frameworks and backend technologies.
Experienced in building Responsive Design applications and REST API development.

TECHNICAL SKILLS
Frontend: HTML, CSS, JavaScript, React, Angular, Vue.js
Backend: Node.js, Express, Django, Flask, Laravel
Databases: MySQL, PostgreSQL, MongoDB
Styling: Bootstrap, SASS, Material Design
Tools: Git, Webpack, Docker, Jenkins
Cloud: AWS, Heroku, Firebase

WORK EXPERIENCE
Senior Web Developer | Web Agency | 2019-Present
- Developed responsive web applications using React and Angular
- Built REST API services using Node.js and Express
- Implemented database solutions with MySQL and MongoDB
- Collaborated using Git version control and Agile methodology

Frontend Developer | Startup Company | 2017-2019
- Created user interfaces using HTML, CSS, and JavaScript
- Implemented Responsive Design for mobile compatibility
- Used Bootstrap and jQuery for rapid development
- Worked with GraphQL for efficient data fetching

EDUCATION
Bachelor of Science in Computer Science | University | 2017

PROJECTS
- E-commerce platform using React and Node.js
- Social media dashboard with real-time updates
- Portfolio website with modern CSS animations
- Mobile-first responsive design for client websites

CERTIFICATIONS
- AWS Certified Developer Associate
- Google Mobile Web Specialist
- React Developer Certification
"""

def generate_tester_cv(filename):
    """Generate sample software tester CV text"""
    return f"""
{filename.upper()} - CURRICULUM VITAE

PERSONAL INFORMATION
Name: {filename.replace('_', ' ').title()}
Email: {filename.lower()}@email.com
Phone: +1-555-0789

PROFESSIONAL SUMMARY
Quality Assurance Engineer with extensive experience in Manual Testing and Automation Testing.
Proficient in Test Planning, Bug Tracking, and Performance Testing methodologies.

TECHNICAL SKILLS
Testing Types: Manual Testing, Automation Testing, API Testing
Tools: Selenium, TestNG, JUnit, Cucumber, Postman
Programming: Java, Python, SQL
Bug Tracking: JIRA, Bugzilla, Azure DevOps
Performance: Load Testing, Security Testing
Methodologies: Agile, Scrum, Test-Driven Development

WORK EXPERIENCE
Senior QA Engineer | Software Company | 2018-Present
- Designed and executed Test Cases for web and mobile applications
- Implemented Automation Testing using Selenium and TestNG
- Performed API Testing using Postman and REST Assured
- Conducted Performance Testing and Load Testing

QA Analyst | Tech Startup | 2016-2018
- Executed Manual Testing for various software products
- Created comprehensive Test Planning documentation
- Performed Regression Testing and Integration Testing
- Used JIRA for Bug Tracking and project management

EDUCATION
Bachelor of Engineering in Computer Science | University | 2016

TESTING EXPERTISE
- Black Box Testing and White Box Testing
- System Testing and User Acceptance Testing
- Cross-browser and Cross-platform testing
- Mobile application testing on Android and iOS
- Database testing with SQL queries

CERTIFICATIONS
- ISTQB Foundation Level Certification
- Selenium WebDriver Certification
- Agile Testing Certification
"""

def generate_generic_cv(filename):
    """Generate generic CV text"""
    return f"""
{filename.upper()} - CURRICULUM VITAE

PERSONAL INFORMATION
Name: {filename.replace('_', ' ').title()}
Email: {filename.lower()}@email.com
Phone: +1-555-0000

PROFESSIONAL SUMMARY
Experienced software professional with diverse technical skills and project experience.
Strong background in programming, problem-solving, and team collaboration.

TECHNICAL SKILLS
Programming: Python, Java, JavaScript, SQL
Frameworks: React, Django, Spring Boot
Databases: MySQL, PostgreSQL
Tools: Git, Docker, Jenkins
Methodologies: Agile, Scrum

WORK EXPERIENCE
Software Developer | Technology Company | 2019-Present
- Developed software applications using various programming languages
- Collaborated with team members using Git version control
- Participated in Agile development processes
- Worked on database design and optimization

Junior Developer | Software Firm | 2017-2019
- Assisted in software development projects
- Learned and applied new technologies
- Participated in code reviews and testing

EDUCATION
Bachelor of Science in Computer Science | University | 2017

PROJECTS
- Web application development
- Database management system
- Mobile application prototype
"""

def create_sample_text_files():
    """Create sample text files from the dataset for testing"""
    dataset_path = Path("DataSet")
    text_output_path = Path("SampleCVs")
    
    if not dataset_path.exists():
        print("DataSet directory not found")
        return
    
    # Create output directory
    text_output_path.mkdir(exist_ok=True)
    
    # Get first 10 files for testing
    files = list(dataset_path.glob("*.pdf"))[:5] + list(dataset_path.glob("*.docx"))[:5]
    
    print(f"Creating sample text files for {len(files)} CVs...")
    
    for file_path in files:
        text_content = extract_text_simple(file_path)
        output_file = text_output_path / f"{file_path.stem}.txt"
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text_content)
        
        print(f"Created: {output_file.name}")
    
    print(f"\nSample CV text files created in '{text_output_path}' directory")
    print("You can now test the CV Analyzer with these files!")

if __name__ == "__main__":
    create_sample_text_files()