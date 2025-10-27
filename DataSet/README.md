# DataSet Directory

This directory contains CV files for testing the CV Analyzer system.

## 📁 Structure

```
DataSet/
├── samples/           # Sample CV files for demonstration
│   ├── sample_cv_1.txt   # Software Developer CV
│   ├── sample_cv_2.txt   # Data Scientist CV
│   └── sample_cv_3.txt   # QA Engineer CV
└── README.md         # This file
```

## 📄 Sample Files

The `samples/` folder contains 3 sample CV files representing different job profiles:

1. **sample_cv_1.txt** - Software Developer

   - Skills: Python, JavaScript, React, Node.js, SQL, AWS
   - Experience: 5+ years in web development

2. **sample_cv_2.txt** - Data Scientist

   - Skills: Python, R, Machine Learning, TensorFlow, Statistics
   - Experience: 4+ years in data science and ML

3. **sample_cv_3.txt** - QA Engineer
   - Skills: Manual Testing, Selenium, Automation, JIRA, Java
   - Experience: 6+ years in software testing

## 🚀 Adding Your Own CVs

To test with your own CV files:

1. **Supported Formats**: PDF, DOCX, DOC, TXT
2. **Add Files**: Place your CV files directly in the `DataSet/` folder
3. **File Names**: Any name is acceptable (e.g., `john_doe_resume.pdf`)
4. **Size Limit**: Individual files should be under 10MB for best performance

### Example:

```
DataSet/
├── samples/
├── candidate_1.pdf
├── candidate_2.docx
├── senior_developer.pdf
└── data_scientist_resume.docx
```

## 🎯 Testing with Sample Files

The sample files are designed to test different job profiles:

### Data Scientist Analysis

- Run analysis with "Data Scientist" job profile
- Expected matches: Python, R, Machine Learning, Statistics, SQL, etc.
- Expected relevance: 60-80%

### Web Developer Analysis

- Run analysis with "Web Developer" job profile
- Expected matches: HTML, CSS, JavaScript, React, Node.js, etc.
- Expected relevance: 70-85%

### Software Tester Analysis

- Run analysis with "Software Tester" job profile
- Expected matches: Manual Testing, Selenium, Automation, JIRA, etc.
- Expected relevance: 75-90%

## 📊 Performance Testing

For performance analysis:

1. Add multiple CV files to this directory
2. Use the "Batch Analysis" feature in the GUI
3. Compare algorithm performance across different file sizes and types

## 🔒 Privacy Note

- Sample files contain fictional data for demonstration purposes
- When adding real CVs, ensure you have permission to process the data
- Consider anonymizing sensitive information before testing

## 💡 Tips

- **File Organization**: Keep files organized by job type or batch for easier analysis
- **Naming Convention**: Use descriptive names like `frontend_developer_2023.pdf`
- **Mixed Formats**: Test with different file formats to verify document processing
- **File Size**: Larger files may take longer to process but provide more comprehensive analysis

---

**Ready to analyze CVs!** 🚀
