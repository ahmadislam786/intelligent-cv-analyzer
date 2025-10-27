#!/usr/bin/env python3
"""
Intelligent CV Analyzer using String Matching Algorithms
Author: AI Assistant
Date: October 2025

This system implements Brute Force, Rabin-Karp, and KMP algorithms
for automated skill extraction and job fit evaluation from CVs.
"""

import os
import time
import re
import json
from typing import List, Dict, Tuple, Set
from dataclasses import dataclass
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import matplotlib.pyplot as plt
import pandas as pd
from collections import defaultdict

# For document processing
try:
    import docx2txt
    import PyPDF2
    import pdfplumber
    DOCX_AVAILABLE = True
    PDF_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False
    PDF_AVAILABLE = False

@dataclass
class MatchResult:
    """Data class to store pattern matching results"""
    keyword: str
    positions: List[int]
    count: int
    algorithm: str
    execution_time: float
    comparisons: int

@dataclass
class CVAnalysisResult:
    """Data class to store complete CV analysis results"""
    filename: str
    matched_keywords: List[str]
    missing_keywords: List[str]
    relevance_score: float
    algorithm_results: Dict[str, List[MatchResult]]
    total_execution_time: float

class StringMatchingAlgorithms:
    """Implementation of string matching algorithms with performance tracking"""
    
    def __init__(self):
        self.comparison_count = 0
    
    def reset_comparisons(self):
        """Reset comparison counter"""
        self.comparison_count = 0
    
    def brute_force_search(self, text: str, pattern: str, case_sensitive: bool = False) -> List[int]:
        """
        Brute Force string matching algorithm
        Time Complexity: O(n*m) where n=text length, m=pattern length
        """
        self.reset_comparisons()
        
        if not case_sensitive:
            text = text.lower()
            pattern = pattern.lower()
        
        positions = []
        n, m = len(text), len(pattern)
        
        for i in range(n - m + 1):
            j = 0
            while j < m:
                self.comparison_count += 1
                if text[i + j] != pattern[j]:
                    break
                j += 1
            
            if j == m:  # Pattern found
                positions.append(i)
        
        return positions
    
    def rabin_karp_search(self, text: str, pattern: str, case_sensitive: bool = False) -> List[int]:
        """
        Rabin-Karp string matching algorithm using rolling hash
        Time Complexity: O(n+m) average case, O(n*m) worst case
        """
        self.reset_comparisons()
        
        if not case_sensitive:
            text = text.lower()
            pattern = pattern.lower()
        
        positions = []
        n, m = len(text), len(pattern)
        
        if m > n:
            return positions
        
        # Hash parameters
        d = 256  # Number of characters in alphabet
        q = 101  # A prime number
        
        # Calculate hash values
        pattern_hash = 0
        text_hash = 0
        h = 1
        
        # Calculate h = pow(d, m-1) % q
        for i in range(m - 1):
            h = (h * d) % q
        
        # Calculate initial hash values
        for i in range(m):
            pattern_hash = (d * pattern_hash + ord(pattern[i])) % q
            text_hash = (d * text_hash + ord(text[i])) % q
        
        # Slide pattern over text
        for i in range(n - m + 1):
            self.comparison_count += 1
            
            # Check if hash values match
            if pattern_hash == text_hash:
                # Check characters one by one
                match = True
                for j in range(m):
                    self.comparison_count += 1
                    if text[i + j] != pattern[j]:
                        match = False
                        break
                
                if match:
                    positions.append(i)
            
            # Calculate hash for next window
            if i < n - m:
                text_hash = (d * (text_hash - ord(text[i]) * h) + ord(text[i + m])) % q
                if text_hash < 0:
                    text_hash += q
        
        return positions
    
    def kmp_search(self, text: str, pattern: str, case_sensitive: bool = False) -> List[int]:
        """
        Knuth-Morris-Pratt string matching algorithm
        Time Complexity: O(n+m)
        """
        self.reset_comparisons()
        
        if not case_sensitive:
            text = text.lower()
            pattern = pattern.lower()
        
        positions = []
        n, m = len(text), len(pattern)
        
        if m == 0:
            return positions
        
        # Build failure function (LPS array)
        lps = self._build_lps_array(pattern)
        
        i = j = 0  # i for text, j for pattern
        
        while i < n:
            self.comparison_count += 1
            
            if text[i] == pattern[j]:
                i += 1
                j += 1
            
            if j == m:
                positions.append(i - j)
                j = lps[j - 1]
            elif i < n and text[i] != pattern[j]:
                if j != 0:
                    j = lps[j - 1]
                else:
                    i += 1
        
        return positions
    
    def _build_lps_array(self, pattern: str) -> List[int]:
        """Build Longest Proper Prefix which is also Suffix array for KMP"""
        m = len(pattern)
        lps = [0] * m
        length = 0
        i = 1
        
        while i < m:
            if pattern[i] == pattern[length]:
                length += 1
                lps[i] = length
                i += 1
            else:
                if length != 0:
                    length = lps[length - 1]
                else:
                    lps[i] = 0
                    i += 1
        
        return lps

class DocumentProcessor:
    """Handle document text extraction from various formats"""
    
    @staticmethod
    def extract_text_from_pdf(file_path: str) -> str:
        """Extract text from PDF file"""
        if not PDF_AVAILABLE:
            return "PDF processing not available. Please install required libraries."
        
        text = ""
        try:
            # Try pdfplumber first (better text extraction)
            with pdfplumber.open(file_path) as pdf:
                for page in pdf.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        except Exception as e:
            try:
                # Fallback to PyPDF2
                with open(file_path, 'rb') as file:
                    pdf_reader = PyPDF2.PdfReader(file)
                    for page in pdf_reader.pages:
                        text += page.extract_text() + "\n"
            except Exception as e2:
                return f"Error extracting PDF text: {str(e2)}"
        
        return text.strip()
    
    @staticmethod
    def extract_text_from_docx(file_path: str) -> str:
        """Extract text from DOCX file"""
        if not DOCX_AVAILABLE:
            return "DOCX processing not available. Please install required libraries."
        
        try:
            text = docx2txt.process(file_path)
            return text.strip()
        except Exception as e:
            return f"Error extracting DOCX text: {str(e)}"
    
    @staticmethod
    def extract_text_from_txt(file_path: str) -> str:
        """Extract text from TXT file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read().strip()
        except UnicodeDecodeError:
            try:
                with open(file_path, 'r', encoding='latin-1') as file:
                    return file.read().strip()
            except Exception as e:
                return f"Error reading text file: {str(e)}"
        except Exception as e:
            return f"Error reading text file: {str(e)}"
    
    @staticmethod
    def extract_text(file_path: str) -> str:
        """Extract text from file based on extension"""
        file_path = Path(file_path)
        extension = file_path.suffix.lower()
        
        if extension == '.pdf':
            return DocumentProcessor.extract_text_from_pdf(str(file_path))
        elif extension in ['.docx', '.doc']:
            return DocumentProcessor.extract_text_from_docx(str(file_path))
        elif extension == '.txt':
            return DocumentProcessor.extract_text_from_txt(str(file_path))
        else:
            return f"Unsupported file format: {extension}"

class CVAnalyzer:
    """Main CV Analyzer class implementing the complete system"""
    
    def __init__(self):
        self.algorithms = StringMatchingAlgorithms()
        self.processor = DocumentProcessor()
        self.job_descriptions = self._load_default_job_descriptions()
    
    def _load_default_job_descriptions(self) -> Dict[str, List[str]]:
        """Load default job descriptions with required skills"""
        return {
            "Data Scientist": [
                "Python", "R", "Machine Learning", "Deep Learning", "Statistics",
                "SQL", "Pandas", "NumPy", "Scikit-learn", "TensorFlow", "PyTorch",
                "Data Analysis", "Data Visualization", "Jupyter", "Git", "AWS",
                "Big Data", "Hadoop", "Spark", "Tableau", "Power BI"
            ],
            "Web Developer": [
                "HTML", "CSS", "JavaScript", "React", "Angular", "Vue.js",
                "Node.js", "Express", "MongoDB", "MySQL", "PostgreSQL",
                "Git", "REST API", "GraphQL", "TypeScript", "Bootstrap",
                "jQuery", "PHP", "Laravel", "Django", "Flask"
            ],
            "Software Tester": [
                "Manual Testing", "Automation Testing", "Selenium", "TestNG",
                "JUnit", "Cucumber", "API Testing", "Performance Testing",
                "Load Testing", "Security Testing", "Regression Testing",
                "Test Planning", "Test Cases", "Bug Tracking", "JIRA",
                "Agile", "Scrum", "Python", "Java", "SQL"
            ]
        }
    
    def analyze_cv_with_algorithm(self, cv_text: str, keywords: List[str], 
                                algorithm_name: str, case_sensitive: bool = False) -> List[MatchResult]:
        """Analyze CV using specified algorithm"""
        results = []
        
        for keyword in keywords:
            start_time = time.time()
            
            if algorithm_name == "Brute Force":
                positions = self.algorithms.brute_force_search(cv_text, keyword, case_sensitive)
            elif algorithm_name == "Rabin-Karp":
                positions = self.algorithms.rabin_karp_search(cv_text, keyword, case_sensitive)
            elif algorithm_name == "KMP":
                positions = self.algorithms.kmp_search(cv_text, keyword, case_sensitive)
            else:
                raise ValueError(f"Unknown algorithm: {algorithm_name}")
            
            execution_time = time.time() - start_time
            
            result = MatchResult(
                keyword=keyword,
                positions=positions,
                count=len(positions),
                algorithm=algorithm_name,
                execution_time=execution_time,
                comparisons=self.algorithms.comparison_count
            )
            
            results.append(result)
        
        return results
    
    def analyze_cv(self, cv_file_path: str, job_title: str, 
                  case_sensitive: bool = False) -> CVAnalysisResult:
        """Complete CV analysis using all three algorithms"""
        
        # Extract text from CV
        cv_text = self.processor.extract_text(cv_file_path)
        
        if cv_text.startswith("Error") or cv_text.startswith("Unsupported"):
            raise ValueError(f"Failed to process CV: {cv_text}")
        
        # Get job requirements
        if job_title not in self.job_descriptions:
            raise ValueError(f"Job title '{job_title}' not found in job descriptions")
        
        keywords = self.job_descriptions[job_title]
        
        # Analyze with all algorithms
        algorithm_results = {}
        total_start_time = time.time()
        
        for algorithm in ["Brute Force", "Rabin-Karp", "KMP"]:
            algorithm_results[algorithm] = self.analyze_cv_with_algorithm(
                cv_text, keywords, algorithm, case_sensitive
            )
        
        total_execution_time = time.time() - total_start_time
        
        # Calculate relevance score (using KMP results as reference)
        kmp_results = algorithm_results["KMP"]
        matched_keywords = [r.keyword for r in kmp_results if r.count > 0]
        missing_keywords = [r.keyword for r in kmp_results if r.count == 0]
        relevance_score = (len(matched_keywords) / len(keywords)) * 100
        
        return CVAnalysisResult(
            filename=Path(cv_file_path).name,
            matched_keywords=matched_keywords,
            missing_keywords=missing_keywords,
            relevance_score=relevance_score,
            algorithm_results=algorithm_results,
            total_execution_time=total_execution_time
        )
    
    def batch_analyze_cvs(self, cv_directory: str, job_title: str, 
                         case_sensitive: bool = False) -> List[CVAnalysisResult]:
        """Analyze multiple CVs in a directory"""
        results = []
        cv_dir = Path(cv_directory)
        
        # Supported file extensions
        supported_extensions = {'.pdf', '.docx', '.doc', '.txt'}
        
        cv_files = [f for f in cv_dir.iterdir() 
                   if f.is_file() and f.suffix.lower() in supported_extensions]
        
        for cv_file in cv_files:
            try:
                result = self.analyze_cv(str(cv_file), job_title, case_sensitive)
                results.append(result)
                print(f"Processed: {cv_file.name}")
            except Exception as e:
                print(f"Error processing {cv_file.name}: {str(e)}")
        
        return results
    
    def generate_performance_report(self, results: List[CVAnalysisResult]) -> Dict:
        """Generate comprehensive performance comparison report"""
        if not results:
            return {}
        
        report = {
            'algorithm_performance': {},
            'cv_rankings': [],
            'summary_statistics': {},
            'keyword_analysis': {},
            'efficiency_metrics': {}
        }
        
        # Algorithm performance comparison
        for algorithm in ["Brute Force", "Rabin-Karp", "KMP"]:
            total_time = 0
            total_comparisons = 0
            total_matches = 0
            execution_times = []
            
            for result in results:
                algo_results = result.algorithm_results[algorithm]
                for match_result in algo_results:
                    total_time += match_result.execution_time
                    total_comparisons += match_result.comparisons
                    total_matches += match_result.count
                    execution_times.append(match_result.execution_time)
            
            # Calculate additional metrics
            avg_time = total_time / len(results) if results else 0
            std_dev_time = (sum((t - avg_time)**2 for t in execution_times) / len(execution_times))**0.5 if execution_times else 0
            
            report['algorithm_performance'][algorithm] = {
                'total_execution_time': total_time,
                'average_execution_time': avg_time,
                'std_dev_execution_time': std_dev_time,
                'total_comparisons': total_comparisons,
                'average_comparisons': total_comparisons / len(results) if results else 0,
                'total_matches_found': total_matches,
                'efficiency_ratio': total_matches / total_comparisons if total_comparisons > 0 else 0
            }
        
        # CV rankings with additional metrics
        sorted_results = sorted(results, key=lambda x: x.relevance_score, reverse=True)
        for i, result in enumerate(sorted_results, 1):
            total_keywords = len(result.matched_keywords) + len(result.missing_keywords)
            report['cv_rankings'].append({
                'rank': i,
                'filename': result.filename,
                'relevance_score': result.relevance_score,
                'matched_keywords': len(result.matched_keywords),
                'total_keywords': total_keywords,
                'match_ratio': len(result.matched_keywords) / total_keywords if total_keywords > 0 else 0,
                'processing_time': result.total_execution_time
            })
        
        # Enhanced summary statistics
        scores = [r.relevance_score for r in results]
        processing_times = [r.total_execution_time for r in results]
        
        report['summary_statistics'] = {
            'total_cvs_processed': len(results),
            'average_relevance_score': sum(scores) / len(scores) if scores else 0,
            'median_relevance_score': sorted(scores)[len(scores)//2] if scores else 0,
            'highest_score': max(scores) if scores else 0,
            'lowest_score': min(scores) if scores else 0,
            'score_std_dev': (sum((s - sum(scores)/len(scores))**2 for s in scores) / len(scores))**0.5 if scores else 0,
            'cvs_above_50_percent': len([s for s in scores if s >= 50]),
            'cvs_above_75_percent': len([s for s in scores if s >= 75]),
            'average_processing_time': sum(processing_times) / len(processing_times) if processing_times else 0
        }
        
        # Keyword frequency analysis
        keyword_counts = defaultdict(int)
        keyword_matches = defaultdict(int)
        
        for result in results:
            for keyword in result.matched_keywords:
                keyword_matches[keyword] += 1
            
            # Count all keywords (matched + missing)
            all_keywords = result.matched_keywords + result.missing_keywords
            for keyword in all_keywords:
                keyword_counts[keyword] += 1
        
        # Calculate keyword statistics
        most_common_keywords = sorted(keyword_matches.items(), key=lambda x: x[1], reverse=True)[:10]
        least_common_keywords = sorted(keyword_matches.items(), key=lambda x: x[1])[:10]
        
        report['keyword_analysis'] = {
            'most_common_matched': most_common_keywords,
            'least_common_matched': least_common_keywords,
            'keyword_match_rates': {k: (keyword_matches[k] / keyword_counts[k] * 100) 
                                   for k in keyword_counts if keyword_counts[k] > 0}
        }
        
        # Algorithm efficiency comparison
        bf_perf = report['algorithm_performance']['Brute Force']
        rk_perf = report['algorithm_performance']['Rabin-Karp']
        kmp_perf = report['algorithm_performance']['KMP']
        
        report['efficiency_metrics'] = {
            'fastest_algorithm': min(['Brute Force', 'Rabin-Karp', 'KMP'], 
                                   key=lambda x: report['algorithm_performance'][x]['average_execution_time']),
            'most_efficient_algorithm': max(['Brute Force', 'Rabin-Karp', 'KMP'],
                                          key=lambda x: report['algorithm_performance'][x]['efficiency_ratio']),
            'time_improvement_rk_vs_bf': ((bf_perf['average_execution_time'] - rk_perf['average_execution_time']) 
                                         / bf_perf['average_execution_time'] * 100) if bf_perf['average_execution_time'] > 0 else 0,
            'time_improvement_kmp_vs_bf': ((bf_perf['average_execution_time'] - kmp_perf['average_execution_time']) 
                                          / bf_perf['average_execution_time'] * 100) if bf_perf['average_execution_time'] > 0 else 0
        }
        
        return report
    
    def export_detailed_report(self, results: List[CVAnalysisResult], output_file: str):
        """Export detailed analysis report to various formats"""
        if not results:
            raise ValueError("No results to export")
        
        report = self.generate_performance_report(results)
        output_path = Path(output_file)
        
        if output_path.suffix.lower() == '.json':
            # Export as JSON
            with open(output_path, 'w') as f:
                json.dump({
                    'analysis_results': [
                        {
                            'filename': r.filename,
                            'relevance_score': r.relevance_score,
                            'matched_keywords': r.matched_keywords,
                            'missing_keywords': r.missing_keywords,
                            'total_execution_time': r.total_execution_time,
                            'algorithm_details': {
                                alg: [
                                    {
                                        'keyword': match.keyword,
                                        'count': match.count,
                                        'positions': match.positions,
                                        'execution_time': match.execution_time,
                                        'comparisons': match.comparisons
                                    } for match in matches
                                ] for alg, matches in r.algorithm_results.items()
                            }
                        } for r in results
                    ],
                    'performance_report': report
                }, f, indent=2, default=str)
        
        elif output_path.suffix.lower() == '.csv':
            # Export as CSV
            data = []
            for result in results:
                data.append({
                    'CV_File': result.filename,
                    'Relevance_Score': result.relevance_score,
                    'Matched_Keywords_Count': len(result.matched_keywords),
                    'Total_Keywords': len(result.matched_keywords) + len(result.missing_keywords),
                    'Matched_Keywords': ', '.join(result.matched_keywords),
                    'Missing_Keywords': ', '.join(result.missing_keywords),
                    'Total_Processing_Time_ms': result.total_execution_time * 1000,
                    'BF_Avg_Time_ms': sum(m.execution_time for m in result.algorithm_results['Brute Force']) * 1000 / len(result.algorithm_results['Brute Force']),
                    'RK_Avg_Time_ms': sum(m.execution_time for m in result.algorithm_results['Rabin-Karp']) * 1000 / len(result.algorithm_results['Rabin-Karp']),
                    'KMP_Avg_Time_ms': sum(m.execution_time for m in result.algorithm_results['KMP']) * 1000 / len(result.algorithm_results['KMP']),
                    'BF_Total_Comparisons': sum(m.comparisons for m in result.algorithm_results['Brute Force']),
                    'RK_Total_Comparisons': sum(m.comparisons for m in result.algorithm_results['Rabin-Karp']),
                    'KMP_Total_Comparisons': sum(m.comparisons for m in result.algorithm_results['KMP'])
                })
            
            df = pd.DataFrame(data)
            df.to_csv(output_path, index=False)
        
        else:
            raise ValueError(f"Unsupported export format: {output_path.suffix}")
    
    def generate_markdown_report(self, results: List[CVAnalysisResult], job_title: str) -> str:
        """Generate a comprehensive markdown report"""
        if not results:
            return "# CV Analysis Report\n\nNo results to display."
        
        report = self.generate_performance_report(results)
        
        md_content = f"""# CV Analysis Report - {job_title}

## Executive Summary

- **Total CVs Analyzed**: {report['summary_statistics']['total_cvs_processed']}
- **Average Relevance Score**: {report['summary_statistics']['average_relevance_score']:.1f}%
- **CVs Above 50% Match**: {report['summary_statistics']['cvs_above_50_percent']}
- **CVs Above 75% Match**: {report['summary_statistics']['cvs_above_75_percent']}
- **Best Match**: {report['cv_rankings'][0]['filename']} ({report['cv_rankings'][0]['relevance_score']:.1f}%)

## Algorithm Performance Comparison

| Algorithm | Avg Time (ms) | Avg Comparisons | Efficiency Ratio | Total Matches |
|-----------|---------------|-----------------|------------------|---------------|
"""
        
        for alg, perf in report['algorithm_performance'].items():
            md_content += f"| {alg} | {perf['average_execution_time']*1000:.2f} | {perf['average_comparisons']:.0f} | {perf['efficiency_ratio']:.4f} | {perf['total_matches_found']} |\n"
        
        md_content += f"""
## Top 10 CV Rankings

| Rank | CV File | Relevance Score | Matched Keywords | Processing Time (ms) |
|------|---------|-----------------|------------------|---------------------|
"""
        
        for cv in report['cv_rankings'][:10]:
            md_content += f"| {cv['rank']} | {cv['filename']} | {cv['relevance_score']:.1f}% | {cv['matched_keywords']}/{cv['total_keywords']} | {cv['processing_time']*1000:.2f} |\n"
        
        md_content += f"""
## Keyword Analysis

### Most Common Matched Keywords
"""
        for keyword, count in report['keyword_analysis']['most_common_matched'][:5]:
            match_rate = report['keyword_analysis']['keyword_match_rates'].get(keyword, 0)
            md_content += f"- **{keyword}**: Found in {count} CVs ({match_rate:.1f}% match rate)\n"
        
        md_content += f"""
## Performance Insights

- **Fastest Algorithm**: {report['efficiency_metrics']['fastest_algorithm']}
- **Most Efficient Algorithm**: {report['efficiency_metrics']['most_efficient_algorithm']}
- **Rabin-Karp vs Brute Force**: {report['efficiency_metrics']['time_improvement_rk_vs_bf']:.1f}% time improvement
- **KMP vs Brute Force**: {report['efficiency_metrics']['time_improvement_kmp_vs_bf']:.1f}% time improvement

## Recommendations

Based on the analysis:
"""
        
        avg_score = report['summary_statistics']['average_relevance_score']
        if avg_score < 30:
            md_content += "- Consider expanding the candidate pool or adjusting job requirements\n"
        elif avg_score > 70:
            md_content += "- Excellent candidate pool with high relevance scores\n"
        else:
            md_content += "- Good candidate pool with moderate to high relevance scores\n"
        
        if report['efficiency_metrics']['time_improvement_kmp_vs_bf'] > 20:
            md_content += "- KMP algorithm shows significant performance improvement for large-scale analysis\n"
        
        md_content += f"""
---
*Report generated on {time.strftime('%Y-%m-%d %H:%M:%S')}*
"""
        
        return md_content

if __name__ == "__main__":
    # Simple command line interface
    analyzer = CVAnalyzer()
    print("CV Analyzer - String Matching Algorithms")
    print("For GUI interface, run: python cv_analyzer_gui.py")
    print("For interactive launcher, run: python launch_cv_analyzer.py")