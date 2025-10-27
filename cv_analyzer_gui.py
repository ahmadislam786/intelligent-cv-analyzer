#!/usr/bin/env python3
"""
Enhanced CV Analyzer GUI Application
A modern desktop application for intelligent CV analysis using string matching algorithms
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext, simpledialog
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
import json
from pathlib import Path
import threading
from cv_analyzer import CVAnalyzer, CVAnalysisResult

# Modern color scheme
COLORS = {
    'primary': '#2E86AB',      # Blue
    'secondary': '#A23B72',    # Purple
    'accent': '#F18F01',       # Orange
    'success': '#C73E1D',      # Red-orange
    'background': '#F5F5F5',   # Light gray
    'surface': '#FFFFFF',      # White
    'text': '#2C3E50',         # Dark blue-gray
    'text_light': '#7F8C8D',   # Light gray
    'border': '#BDC3C7'        # Light border
}

class CVAnalyzerGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🎯 Intelligent CV Analyzer - Advanced String Matching")
        self.root.geometry("1400x900")
        self.root.configure(bg=COLORS['background'])
        
        # Set window icon and properties
        self.root.resizable(True, True)
        self.root.minsize(1200, 800)
        
        # Initialize analyzer
        self.analyzer = CVAnalyzer()
        self.current_results = []
        
        # Configure modern styling
        self.setup_styles()
        
        # Create GUI components
        self.create_widgets()
        
        # Center window on screen
        self.center_window()
    
    def setup_styles(self):
        """Configure modern ttk styles"""
        style = ttk.Style()
        
        # Configure notebook style
        style.configure('Modern.TNotebook', 
                       background=COLORS['background'],
                       borderwidth=0)
        style.configure('Modern.TNotebook.Tab',
                       padding=[20, 10],
                       font=('Segoe UI', 10, 'bold'))
        
        # Configure frame styles
        style.configure('Card.TFrame',
                       background=COLORS['surface'],
                       relief='flat',
                       borderwidth=1)
        
        # Configure button styles
        style.configure('Primary.TButton',
                       font=('Segoe UI', 10, 'bold'),
                       padding=[15, 8])
        
        style.configure('Secondary.TButton',
                       font=('Segoe UI', 9),
                       padding=[12, 6])
        
        # Configure label styles
        style.configure('Title.TLabel',
                       font=('Segoe UI', 18, 'bold'),
                       background=COLORS['background'],
                       foreground=COLORS['primary'])
        
        style.configure('Subtitle.TLabel',
                       font=('Segoe UI', 11),
                       background=COLORS['background'],
                       foreground=COLORS['text_light'])
        
        style.configure('Header.TLabel',
                       font=('Segoe UI', 12, 'bold'),
                       background=COLORS['surface'],
                       foreground=COLORS['text'])
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f'{width}x{height}+{x}+{y}')
        
    def create_widgets(self):
        """Create and arrange modern GUI widgets"""
        
        # Header section with gradient-like effect
        header_frame = tk.Frame(self.root, bg=COLORS['primary'], height=100)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Title with icon
        title_container = tk.Frame(header_frame, bg=COLORS['primary'])
        title_container.pack(expand=True, fill='both')
        
        title_label = tk.Label(title_container, 
                              text="🎯 Intelligent CV Analyzer", 
                              font=('Segoe UI', 24, 'bold'),
                              bg=COLORS['primary'],
                              fg='white')
        title_label.pack(pady=(15, 5))
        
        subtitle_label = tk.Label(title_container,
                                 text="Advanced String Matching Algorithms • Brute Force • Rabin-Karp • KMP",
                                 font=('Segoe UI', 11),
                                 bg=COLORS['primary'],
                                 fg='#E8F4FD')
        subtitle_label.pack(pady=(0, 15))
        
        # Main content area
        main_frame = tk.Frame(self.root, bg=COLORS['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Create modern notebook for tabs
        self.notebook = ttk.Notebook(main_frame, style='Modern.TNotebook')
        self.notebook.pack(fill='both', expand=True)
        
        # Tab 1: Single CV Analysis
        self.create_single_analysis_tab()
        
        # Tab 2: Batch Analysis
        self.create_batch_analysis_tab()
        
        # Tab 3: Performance Comparison
        self.create_performance_tab()
        
        # Tab 4: Job Descriptions
        self.create_job_descriptions_tab()
        
    def create_single_analysis_tab(self):
        """Create enhanced single CV analysis tab"""
        # Main container with padding
        single_frame = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(single_frame, text="📄 Single CV Analysis")
        
        # Scrollable content
        canvas = tk.Canvas(single_frame, bg=COLORS['background'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(single_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=COLORS['background'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # File selection card
        file_card = tk.Frame(scrollable_frame, bg=COLORS['surface'], relief='flat', bd=1)
        file_card.pack(fill='x', padx=15, pady=(15, 10))
        
        # Card header
        file_header = tk.Frame(file_card, bg=COLORS['surface'])
        file_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(file_header, text="📁 CV File Selection", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # File input section
        file_input_frame = tk.Frame(file_card, bg=COLORS['surface'])
        file_input_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        self.cv_file_var = tk.StringVar()
        
        # File path display
        file_path_frame = tk.Frame(file_input_frame, bg=COLORS['surface'])
        file_path_frame.pack(fill='x', pady=(0, 10))
        
        tk.Label(file_path_frame, text="Selected File:", 
                font=('Segoe UI', 10, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        self.file_display = tk.Entry(file_path_frame, textvariable=self.cv_file_var, 
                                    font=('Segoe UI', 10), state='readonly',
                                    bg='#F8F9FA', fg=COLORS['text'],
                                    relief='flat', bd=5)
        self.file_display.pack(fill='x', pady=(5, 0))
        
        # Browse button
        browse_btn = tk.Button(file_input_frame, text="🔍 Browse CV File", 
                              command=self.browse_cv_file,
                              font=('Segoe UI', 11, 'bold'),
                              bg=COLORS['primary'], fg='white',
                              relief='flat', bd=0, padx=20, pady=10,
                              cursor='hand2')
        browse_btn.pack(pady=(10, 0))
        
        # Hover effects for browse button
        def on_enter(e):
            browse_btn.config(bg=COLORS['secondary'])
        def on_leave(e):
            browse_btn.config(bg=COLORS['primary'])
        
        browse_btn.bind("<Enter>", on_enter)
        browse_btn.bind("<Leave>", on_leave)
        
        # Job configuration card
        job_card = tk.Frame(scrollable_frame, bg=COLORS['surface'], relief='flat', bd=1)
        job_card.pack(fill='x', padx=15, pady=10)
        
        # Card header
        job_header = tk.Frame(job_card, bg=COLORS['surface'])
        job_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(job_header, text="⚙️ Analysis Configuration", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Job selection section
        job_config_frame = tk.Frame(job_card, bg=COLORS['surface'])
        job_config_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        # Job title selection
        job_title_frame = tk.Frame(job_config_frame, bg=COLORS['surface'])
        job_title_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(job_title_frame, text="Job Position:", 
                font=('Segoe UI', 10, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        self.job_title_var = tk.StringVar(value="Data Scientist")
        job_combo = ttk.Combobox(job_title_frame, textvariable=self.job_title_var,
                                values=list(self.analyzer.job_descriptions.keys()),
                                font=('Segoe UI', 10), width=30)
        job_combo.pack(anchor='w', pady=(5, 0))
        
        # Options frame
        options_frame = tk.Frame(job_config_frame, bg=COLORS['surface'])
        options_frame.pack(fill='x', pady=(0, 15))
        
        self.case_sensitive_var = tk.BooleanVar()
        case_check = tk.Checkbutton(options_frame, text="Case Sensitive Matching",
                                   variable=self.case_sensitive_var,
                                   font=('Segoe UI', 10),
                                   bg=COLORS['surface'], fg=COLORS['text'],
                                   selectcolor=COLORS['accent'])
        case_check.pack(anchor='w')
        
        # Action buttons frame
        buttons_frame = tk.Frame(job_config_frame, bg=COLORS['surface'])
        buttons_frame.pack(fill='x', pady=(10, 0))
        
        # Analyze button
        analyze_btn = tk.Button(buttons_frame, text="🚀 Analyze CV", 
                               command=self.analyze_single_cv,
                               font=('Segoe UI', 12, 'bold'),
                               bg=COLORS['accent'], fg='white',
                               relief='flat', bd=0, padx=25, pady=12,
                               cursor='hand2')
        analyze_btn.pack(side='left', padx=(0, 10))
        
        # Performance button
        perf_btn = tk.Button(buttons_frame, text="📊 Show Performance", 
                            command=self.show_single_cv_performance,
                            font=('Segoe UI', 11),
                            bg=COLORS['secondary'], fg='white',
                            relief='flat', bd=0, padx=20, pady=12,
                            cursor='hand2')
        perf_btn.pack(side='left')
        
        # Button hover effects
        def on_analyze_enter(e): analyze_btn.config(bg='#E67E00')
        def on_analyze_leave(e): analyze_btn.config(bg=COLORS['accent'])
        def on_perf_enter(e): perf_btn.config(bg='#8B2F5C')
        def on_perf_leave(e): perf_btn.config(bg=COLORS['secondary'])
        
        analyze_btn.bind("<Enter>", on_analyze_enter)
        analyze_btn.bind("<Leave>", on_analyze_leave)
        perf_btn.bind("<Enter>", on_perf_enter)
        perf_btn.bind("<Leave>", on_perf_leave)
        
        # Results display card
        results_card = tk.Frame(scrollable_frame, bg=COLORS['surface'], relief='flat', bd=1)
        results_card.pack(fill='both', expand=True, padx=15, pady=10)
        
        # Results header
        results_header = tk.Frame(results_card, bg=COLORS['surface'])
        results_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(results_header, text="📊 Analysis Results", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Results table frame
        table_frame = tk.Frame(results_card, bg=COLORS['surface'])
        table_frame.pack(fill='both', expand=True, padx=20, pady=(0, 15))
        
        # Create modern treeview for results
        columns = ('Algorithm', 'Keyword', 'Matches', 'Positions', 'Time (ms)', 'Comparisons')
        self.single_tree = ttk.Treeview(table_frame, columns=columns, show='headings', height=12)
        
        # Configure column headers and widths
        column_configs = {
            'Algorithm': {'width': 120, 'anchor': 'center'},
            'Keyword': {'width': 150, 'anchor': 'w'},
            'Matches': {'width': 80, 'anchor': 'center'},
            'Positions': {'width': 120, 'anchor': 'center'},
            'Time (ms)': {'width': 100, 'anchor': 'center'},
            'Comparisons': {'width': 120, 'anchor': 'center'}
        }
        
        for col in columns:
            self.single_tree.heading(col, text=col)
            config = column_configs[col]
            self.single_tree.column(col, width=config['width'], anchor=config['anchor'])
        
        # Configure treeview styling
        style = ttk.Style()
        style.configure("Treeview", font=('Segoe UI', 9))
        style.configure("Treeview.Heading", font=('Segoe UI', 10, 'bold'))
        
        # Scrollbars with modern styling
        v_scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.single_tree.yview)
        h_scrollbar = ttk.Scrollbar(table_frame, orient='horizontal', command=self.single_tree.xview)
        self.single_tree.configure(yscrollcommand=v_scrollbar.set, xscrollcommand=h_scrollbar.set)
        
        # Grid layout
        self.single_tree.grid(row=0, column=0, sticky='nsew')
        v_scrollbar.grid(row=0, column=1, sticky='ns')
        h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Summary card
        summary_card = tk.Frame(scrollable_frame, bg=COLORS['surface'], relief='flat', bd=1)
        summary_card.pack(fill='x', padx=15, pady=10)
        
        # Summary header
        summary_header = tk.Frame(summary_card, bg=COLORS['surface'])
        summary_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(summary_header, text="📋 Analysis Summary", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Summary content
        summary_content = tk.Frame(summary_card, bg=COLORS['surface'])
        summary_content.pack(fill='x', padx=20, pady=(0, 15))
        
        self.summary_text = tk.Text(summary_content, height=4, wrap='word',
                                   font=('Segoe UI', 10),
                                   bg='#F8F9FA', fg=COLORS['text'],
                                   relief='flat', bd=5, padx=10, pady=10)
        self.summary_text.pack(fill='x')
        
        # Pack scrollable content
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
    def create_batch_analysis_tab(self):
        """Create enhanced batch analysis tab"""
        batch_frame = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(batch_frame, text="📁 Batch Analysis")
        
        # Main container with padding
        main_container = tk.Frame(batch_frame, bg=COLORS['background'])
        main_container.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Directory selection card
        dir_card = tk.Frame(main_container, bg=COLORS['surface'], relief='flat', bd=1)
        dir_card.pack(fill='x', pady=(0, 15))
        
        # Card header
        dir_header = tk.Frame(dir_card, bg=COLORS['surface'])
        dir_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(dir_header, text="📂 CV Directory Selection", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Directory input section
        dir_input_frame = tk.Frame(dir_card, bg=COLORS['surface'])
        dir_input_frame.pack(fill='x', padx=20, pady=(0, 15))
        
        self.cv_dir_var = tk.StringVar(value="DataSet")
        
        tk.Label(dir_input_frame, text="Selected Directory:", 
                font=('Segoe UI', 10, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        self.dir_display = tk.Entry(dir_input_frame, textvariable=self.cv_dir_var, 
                                   font=('Segoe UI', 10), state='readonly',
                                   bg='#F8F9FA', fg=COLORS['text'],
                                   relief='flat', bd=5)
        self.dir_display.pack(fill='x', pady=(5, 10))
        
        # Browse directory button
        browse_dir_btn = tk.Button(dir_input_frame, text="🔍 Browse Directory", 
                                  command=self.browse_cv_directory,
                                  font=('Segoe UI', 11, 'bold'),
                                  bg=COLORS['primary'], fg='white',
                                  relief='flat', bd=0, padx=20, pady=10,
                                  cursor='hand2')
        browse_dir_btn.pack()
        
        # Hover effect
        def on_dir_enter(e): browse_dir_btn.config(bg=COLORS['secondary'])
        def on_dir_leave(e): browse_dir_btn.config(bg=COLORS['primary'])
        browse_dir_btn.bind("<Enter>", on_dir_enter)
        browse_dir_btn.bind("<Leave>", on_dir_leave)
        
        # Batch configuration card
        config_card = tk.Frame(main_container, bg=COLORS['surface'], relief='flat', bd=1)
        config_card.pack(fill='x', pady=(0, 15))
        
        # Card header
        config_header = tk.Frame(config_card, bg=COLORS['surface'])
        config_header.pack(fill='x', padx=20, pady=(15, 10))
        
        tk.Label(config_header, text="⚙️ Batch Analysis Configuration", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Configuration content
        config_content = tk.Frame(config_card, bg=COLORS['surface'])
        config_content.pack(fill='x', padx=20, pady=(0, 15))
        
        # Job title selection
        job_frame = tk.Frame(config_content, bg=COLORS['surface'])
        job_frame.pack(fill='x', pady=(0, 15))
        
        tk.Label(job_frame, text="Target Job Position:", 
                font=('Segoe UI', 10, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        self.batch_job_title_var = tk.StringVar(value="Data Scientist")
        batch_job_combo = ttk.Combobox(job_frame, textvariable=self.batch_job_title_var,
                                      values=list(self.analyzer.job_descriptions.keys()),
                                      font=('Segoe UI', 10), width=30)
        batch_job_combo.pack(anchor='w', pady=(5, 0))
        
        # Options
        options_frame = tk.Frame(config_content, bg=COLORS['surface'])
        options_frame.pack(fill='x', pady=(0, 15))
        
        self.batch_case_sensitive_var = tk.BooleanVar()
        batch_case_check = tk.Checkbutton(options_frame, text="Case Sensitive Matching",
                                         variable=self.batch_case_sensitive_var,
                                         font=('Segoe UI', 10),
                                         bg=COLORS['surface'], fg=COLORS['text'],
                                         selectcolor=COLORS['accent'])
        batch_case_check.pack(anchor='w')
        
        # Analysis button and progress
        action_frame = tk.Frame(config_content, bg=COLORS['surface'])
        action_frame.pack(fill='x')
        
        # Analyze button
        analyze_batch_btn = tk.Button(action_frame, text="🚀 Analyze All CVs", 
                                     command=self.analyze_batch_cvs,
                                     font=('Segoe UI', 12, 'bold'),
                                     bg=COLORS['accent'], fg='white',
                                     relief='flat', bd=0, padx=25, pady=12,
                                     cursor='hand2')
        analyze_batch_btn.pack(pady=(0, 15))
        
        # Progress bar with modern styling
        progress_frame = tk.Frame(action_frame, bg=COLORS['surface'])
        progress_frame.pack(fill='x')
        
        tk.Label(progress_frame, text="Analysis Progress:", 
                font=('Segoe UI', 10, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        self.progress_var = tk.DoubleVar()
        self.progress_bar = ttk.Progressbar(progress_frame, variable=self.progress_var, 
                                           maximum=100, length=400, mode='determinate')
        self.progress_bar.pack(fill='x', pady=(5, 0))
        
        # Button hover effect
        def on_batch_enter(e): analyze_batch_btn.config(bg='#E67E00')
        def on_batch_leave(e): analyze_batch_btn.config(bg=COLORS['accent'])
        analyze_batch_btn.bind("<Enter>", on_batch_enter)
        analyze_batch_btn.bind("<Leave>", on_batch_leave)
        
        # Results display card
        results_card = tk.Frame(main_container, bg=COLORS['surface'], relief='flat', bd=1)
        results_card.pack(fill='both', expand=True, pady=(0, 15))
        
        # Results header with export button
        results_header = tk.Frame(results_card, bg=COLORS['surface'])
        results_header.pack(fill='x', padx=20, pady=(15, 10))
        
        header_left = tk.Frame(results_header, bg=COLORS['surface'])
        header_left.pack(side='left', fill='x', expand=True)
        
        tk.Label(header_left, text="🏆 CV Rankings & Results", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Export button in header
        export_btn = tk.Button(results_header, text="📤 Export Results", 
                              command=self.export_results,
                              font=('Segoe UI', 10, 'bold'),
                              bg=COLORS['secondary'], fg='white',
                              relief='flat', bd=0, padx=15, pady=8,
                              cursor='hand2')
        export_btn.pack(side='right')
        
        # Results table frame
        table_frame = tk.Frame(results_card, bg=COLORS['surface'])
        table_frame.pack(fill='both', expand=True, padx=20, pady=(0, 15))
        
        # Create enhanced treeview for batch results
        batch_columns = ('Rank', 'CV File', 'Relevance Score (%)', 'Matched Keywords', 'Total Keywords')
        self.batch_tree = ttk.Treeview(table_frame, columns=batch_columns, show='headings', height=18)
        
        # Configure columns with better widths
        column_configs = {
            'Rank': {'width': 60, 'anchor': 'center'},
            'CV File': {'width': 250, 'anchor': 'w'},
            'Relevance Score (%)': {'width': 140, 'anchor': 'center'},
            'Matched Keywords': {'width': 130, 'anchor': 'center'},
            'Total Keywords': {'width': 120, 'anchor': 'center'}
        }
        
        for col in batch_columns:
            self.batch_tree.heading(col, text=col)
            config = column_configs[col]
            self.batch_tree.column(col, width=config['width'], anchor=config['anchor'])
        
        # Scrollbars
        batch_v_scrollbar = ttk.Scrollbar(table_frame, orient='vertical', command=self.batch_tree.yview)
        batch_h_scrollbar = ttk.Scrollbar(table_frame, orient='horizontal', command=self.batch_tree.xview)
        self.batch_tree.configure(yscrollcommand=batch_v_scrollbar.set, xscrollcommand=batch_h_scrollbar.set)
        
        # Grid layout
        self.batch_tree.grid(row=0, column=0, sticky='nsew')
        batch_v_scrollbar.grid(row=0, column=1, sticky='ns')
        batch_h_scrollbar.grid(row=1, column=0, sticky='ew')
        
        table_frame.grid_rowconfigure(0, weight=1)
        table_frame.grid_columnconfigure(0, weight=1)
        
        # Export button hover effect
        def on_export_enter(e): export_btn.config(bg='#8B2F5C')
        def on_export_leave(e): export_btn.config(bg=COLORS['secondary'])
        export_btn.bind("<Enter>", on_export_enter)
        export_btn.bind("<Leave>", on_export_leave)
        
    def create_performance_tab(self):
        """Create enhanced performance comparison tab"""
        perf_frame = tk.Frame(self.notebook, bg=COLORS['background'])
        self.notebook.add(perf_frame, text="📊 Performance Analysis")
        
        # Main container
        main_container = tk.Frame(perf_frame, bg=COLORS['background'])
        main_container.pack(fill='both', expand=True, padx=15, pady=15)
        
        # Control panel card
        control_card = tk.Frame(main_container, bg=COLORS['surface'], relief='flat', bd=1)
        control_card.pack(fill='x', pady=(0, 15))
        
        # Control header
        control_header = tk.Frame(control_card, bg=COLORS['surface'])
        control_header.pack(fill='x', padx=20, pady=15)
        
        header_left = tk.Frame(control_header, bg=COLORS['surface'])
        header_left.pack(side='left', fill='x', expand=True)
        
        tk.Label(header_left, text="📈 Algorithm Performance Dashboard", 
                font=('Segoe UI', 14, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        tk.Label(header_left, text="Compare execution time, efficiency, and accuracy of string matching algorithms", 
                font=('Segoe UI', 10),
                bg=COLORS['surface'], fg=COLORS['text_light']).pack(anchor='w', pady=(2, 0))
        
        # Generate button
        generate_btn = tk.Button(control_header, text="🔄 Generate Charts", 
                                command=self.generate_performance_charts,
                                font=('Segoe UI', 11, 'bold'),
                                bg=COLORS['accent'], fg='white',
                                relief='flat', bd=0, padx=20, pady=10,
                                cursor='hand2')
        generate_btn.pack(side='right')
        
        # Charts display card
        charts_card = tk.Frame(main_container, bg=COLORS['surface'], relief='flat', bd=1)
        charts_card.pack(fill='both', expand=True)
        
        # Charts header
        charts_header = tk.Frame(charts_card, bg=COLORS['surface'])
        charts_header.pack(fill='x', padx=20, pady=(15, 5))
        
        tk.Label(charts_header, text="📊 Performance Visualization", 
                font=('Segoe UI', 12, 'bold'),
                bg=COLORS['surface'], fg=COLORS['text']).pack(anchor='w')
        
        # Charts content frame
        charts_content = tk.Frame(charts_card, bg=COLORS['surface'])
        charts_content.pack(fill='both', expand=True, padx=20, pady=(5, 15))
        
        # Create matplotlib figure with modern styling
        plt.style.use('default')  # Reset to default style
        self.fig, ((self.ax1, self.ax2), (self.ax3, self.ax4)) = plt.subplots(2, 2, figsize=(14, 10))
        self.fig.patch.set_facecolor('white')
        self.fig.suptitle('Algorithm Performance Analysis', fontsize=16, fontweight='bold', color=COLORS['text'])
        
        # Adjust subplot spacing
        self.fig.subplots_adjust(hspace=0.3, wspace=0.3, top=0.93, bottom=0.07, left=0.08, right=0.95)
        
        self.canvas = FigureCanvasTkAgg(self.fig, charts_content)
        self.canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Button hover effect
        def on_generate_enter(e): generate_btn.config(bg='#E67E00')
        def on_generate_leave(e): generate_btn.config(bg=COLORS['accent'])
        generate_btn.bind("<Enter>", on_generate_enter)
        generate_btn.bind("<Leave>", on_generate_leave)
        
    def create_job_descriptions_tab(self):
        """Create job descriptions management tab"""
        job_frame = ttk.Frame(self.notebook)
        self.notebook.add(job_frame, text="Job Descriptions")
        
        # Job selection
        job_select_frame = ttk.LabelFrame(job_frame, text="Select Job Description")
        job_select_frame.pack(fill='x', padx=10, pady=5)
        
        self.selected_job_var = tk.StringVar(value="Data Scientist")
        job_select_combo = ttk.Combobox(job_select_frame, textvariable=self.selected_job_var,
                                       values=list(self.analyzer.job_descriptions.keys()))
        job_select_combo.pack(side='left', padx=5, pady=5)
        job_select_combo.bind('<<ComboboxSelected>>', self.load_job_description)
        
        ttk.Button(job_select_frame, text="Load", 
                  command=self.load_job_description).pack(side='left', padx=5, pady=5)
        
        # Job description editor
        editor_frame = ttk.LabelFrame(job_frame, text="Keywords (one per line)")
        editor_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        self.job_desc_text = scrolledtext.ScrolledText(editor_frame, height=20)
        self.job_desc_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(job_frame)
        button_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Button(button_frame, text="Save Changes",
                  command=self.save_job_description).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Add New Job",
                  command=self.add_new_job).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Export Job Descriptions",
                  command=self.export_job_descriptions).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Import Job Descriptions",
                  command=self.import_job_descriptions).pack(side='left', padx=5)
        
        # Load initial job description
        self.load_job_description()
        
    def browse_cv_file(self):
        """Browse for CV file"""
        filename = filedialog.askopenfilename(
            title="Select CV File",
            filetypes=[
                ("All supported", "*.pdf;*.docx;*.doc;*.txt"),
                ("PDF files", "*.pdf"),
                ("Word documents", "*.docx;*.doc"),
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )
        if filename:
            self.cv_file_var.set(filename)
    
    def browse_cv_directory(self):
        """Browse for CV directory"""
        directory = filedialog.askdirectory(title="Select CV Directory")
        if directory:
            self.cv_dir_var.set(directory)
    
    def analyze_single_cv(self):
        """Analyze single CV"""
        cv_file = self.cv_file_var.get()
        if not cv_file:
            messagebox.showerror("Error", "Please select a CV file")
            return
        
        job_title = self.job_title_var.get()
        case_sensitive = self.case_sensitive_var.get()
        
        try:
            # Show progress
            self.root.config(cursor="wait")
            self.root.update()
            
            # Analyze CV
            result = self.analyzer.analyze_cv(cv_file, job_title, case_sensitive)
            
            # Store result for performance analysis
            self.last_single_result = result
            
            # Clear previous results
            for item in self.single_tree.get_children():
                self.single_tree.delete(item)
            
            # Display results
            for algorithm, matches in result.algorithm_results.items():
                for match in matches:
                    positions_str = str(match.positions[:5])  # Show first 5 positions
                    if len(match.positions) > 5:
                        positions_str += "..."
                    
                    self.single_tree.insert('', 'end', values=(
                        algorithm,
                        match.keyword,
                        match.count,
                        positions_str,
                        f"{match.execution_time * 1000:.2f}",
                        match.comparisons
                    ))
            
            # Update summary
            summary = f"CV: {result.filename}\n"
            summary += f"Relevance Score: {result.relevance_score:.1f}%\n"
            summary += f"Matched Keywords: {len(result.matched_keywords)} / {len(result.matched_keywords) + len(result.missing_keywords)}\n"
            summary += f"Total Execution Time: {result.total_execution_time * 1000:.2f} ms"
            
            self.summary_text.delete(1.0, tk.END)
            self.summary_text.insert(1.0, summary)
            
        except Exception as e:
            messagebox.showerror("Error", f"Analysis failed: {str(e)}")
        finally:
            self.root.config(cursor="")
    
    def analyze_batch_cvs(self):
        """Analyze batch of CVs"""
        cv_dir = self.cv_dir_var.get()
        if not cv_dir or not Path(cv_dir).exists():
            messagebox.showerror("Error", "Please select a valid CV directory")
            return
        
        job_title = self.batch_job_title_var.get()
        case_sensitive = self.batch_case_sensitive_var.get()
        
        # Run analysis in separate thread
        def run_batch_analysis():
            try:
                self.current_results = self.analyzer.batch_analyze_cvs(cv_dir, job_title, case_sensitive)
                self.root.after(0, self.display_batch_results)
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Error", f"Batch analysis failed: {str(e)}"))
        
        # Start analysis thread
        self.progress_var.set(0)
        threading.Thread(target=run_batch_analysis, daemon=True).start()
    
    def display_batch_results(self):
        """Display batch analysis results"""
        # Clear previous results
        for item in self.batch_tree.get_children():
            self.batch_tree.delete(item)
        
        # Sort results by relevance score
        sorted_results = sorted(self.current_results, key=lambda x: x.relevance_score, reverse=True)
        
        # Display results
        for i, result in enumerate(sorted_results, 1):
            total_keywords = len(result.matched_keywords) + len(result.missing_keywords)
            self.batch_tree.insert('', 'end', values=(
                i,
                result.filename,
                f"{result.relevance_score:.1f}",
                len(result.matched_keywords),
                total_keywords
            ))
        
        self.progress_var.set(100)
        messagebox.showinfo("Complete", f"Analyzed {len(self.current_results)} CVs successfully")
    
    def generate_performance_charts(self):
        """Generate performance comparison charts"""
        if not self.current_results:
            # Check if we have single CV results
            if hasattr(self, 'last_single_result') and self.last_single_result:
                # Use single CV result for demonstration
                self.current_results = [self.last_single_result]
                messagebox.showinfo("Info", "Using single CV analysis results for performance demonstration.")
            else:
                messagebox.showwarning("Warning", "No analysis results available. Please run single CV analysis or batch analysis first.")
                return
        
        # Generate performance report
        report = self.analyzer.generate_performance_report(self.current_results)
        
        if not report:
            return
        
        # Clear previous plots
        for ax in [self.ax1, self.ax2, self.ax3, self.ax4]:
            ax.clear()
        
        # Chart 1: Execution Time Comparison
        algorithms = list(report['algorithm_performance'].keys())
        exec_times = [report['algorithm_performance'][alg]['average_execution_time'] * 1000 
                     for alg in algorithms]
        
        self.ax1.bar(algorithms, exec_times, color=['#ff9999', '#66b3ff', '#99ff99'])
        self.ax1.set_title('Average Execution Time (ms)')
        self.ax1.set_ylabel('Time (ms)')
        
        # Chart 2: Comparisons Count
        comparisons = [report['algorithm_performance'][alg]['average_comparisons'] 
                      for alg in algorithms]
        
        self.ax2.bar(algorithms, comparisons, color=['#ffcc99', '#ff99cc', '#ccff99'])
        self.ax2.set_title('Average Comparisons')
        self.ax2.set_ylabel('Comparisons')
        
        # Chart 3: Relevance Score Distribution
        scores = [r.relevance_score for r in self.current_results]
        self.ax3.hist(scores, bins=10, color='skyblue', alpha=0.7, edgecolor='black')
        self.ax3.set_title('Relevance Score Distribution')
        self.ax3.set_xlabel('Relevance Score (%)')
        self.ax3.set_ylabel('Number of CVs')
        
        # Chart 4: CV Results or Algorithm Efficiency
        if len(self.current_results) > 1:
            # Multiple CVs - show top 10
            top_10 = sorted(self.current_results, key=lambda x: x.relevance_score, reverse=True)[:10]
            cv_names = [r.filename[:15] + "..." if len(r.filename) > 15 else r.filename for r in top_10]
            cv_scores = [r.relevance_score for r in top_10]
            
            self.ax4.barh(cv_names, cv_scores, color='lightgreen')
            self.ax4.set_title('Top CVs by Relevance Score')
            self.ax4.set_xlabel('Relevance Score (%)')
        else:
            # Single CV - show algorithm efficiency
            efficiency_ratios = [report['algorithm_performance'][alg]['efficiency_ratio'] 
                               for alg in algorithms]
            
            self.ax4.bar(algorithms, efficiency_ratios, color=['#ff6b6b', '#4ecdc4', '#45b7d1'])
            self.ax4.set_title('Algorithm Efficiency Ratio')
            self.ax4.set_ylabel('Matches per Comparison')
            self.ax4.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        self.canvas.draw()
    
    def load_job_description(self, event=None):
        """Load selected job description"""
        job_title = self.selected_job_var.get()
        if job_title in self.analyzer.job_descriptions:
            keywords = self.analyzer.job_descriptions[job_title]
            self.job_desc_text.delete(1.0, tk.END)
            self.job_desc_text.insert(1.0, '\n'.join(keywords))
    
    def save_job_description(self):
        """Save job description changes"""
        job_title = self.selected_job_var.get()
        keywords_text = self.job_desc_text.get(1.0, tk.END).strip()
        keywords = [kw.strip() for kw in keywords_text.split('\n') if kw.strip()]
        
        self.analyzer.job_descriptions[job_title] = keywords
        messagebox.showinfo("Success", f"Job description for '{job_title}' saved successfully")
    
    def add_new_job(self):
        """Add new job description"""
        job_title = tk.simpledialog.askstring("New Job", "Enter job title:")
        if job_title:
            self.analyzer.job_descriptions[job_title] = []
            self.selected_job_var.set(job_title)
            
            # Update comboboxes
            job_titles = list(self.analyzer.job_descriptions.keys())
            for combo in [self.job_title_var, self.batch_job_title_var]:
                combo.set(job_title)
            
            self.load_job_description()
    
    def export_job_descriptions(self):
        """Export job descriptions to JSON"""
        filename = filedialog.asksaveasfilename(
            title="Export Job Descriptions",
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w') as f:
                    json.dump(self.analyzer.job_descriptions, f, indent=2)
                messagebox.showinfo("Success", f"Job descriptions exported to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Export failed: {str(e)}")
    
    def import_job_descriptions(self):
        """Import job descriptions from JSON"""
        filename = filedialog.askopenfilename(
            title="Import Job Descriptions",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    imported_jobs = json.load(f)
                
                # Merge with existing job descriptions
                self.analyzer.job_descriptions.update(imported_jobs)
                
                # Update comboboxes
                job_titles = list(self.analyzer.job_descriptions.keys())
                
                # Refresh the job description display
                self.load_job_description()
                
                messagebox.showinfo("Success", f"Imported {len(imported_jobs)} job descriptions from {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Import failed: {str(e)}")
    
    def export_results(self):
        """Export analysis results in multiple formats"""
        if not self.current_results:
            messagebox.showwarning("Warning", "No results to export")
            return
        
        # Create export options dialog
        export_window = tk.Toplevel(self.root)
        export_window.title("Export Options")
        export_window.geometry("400x300")
        export_window.transient(self.root)
        export_window.grab_set()
        
        # Export format selection
        format_frame = ttk.LabelFrame(export_window, text="Export Format")
        format_frame.pack(fill='x', padx=10, pady=5)
        
        export_format = tk.StringVar(value="csv")
        ttk.Radiobutton(format_frame, text="CSV (Spreadsheet)", variable=export_format, value="csv").pack(anchor='w', padx=5, pady=2)
        ttk.Radiobutton(format_frame, text="JSON (Detailed)", variable=export_format, value="json").pack(anchor='w', padx=5, pady=2)
        ttk.Radiobutton(format_frame, text="Markdown Report", variable=export_format, value="md").pack(anchor='w', padx=5, pady=2)
        
        # Export options
        options_frame = ttk.LabelFrame(export_window, text="Export Options")
        options_frame.pack(fill='x', padx=10, pady=5)
        
        include_algorithm_details = tk.BooleanVar(value=True)
        include_performance_metrics = tk.BooleanVar(value=True)
        include_keyword_analysis = tk.BooleanVar(value=True)
        
        ttk.Checkbutton(options_frame, text="Include Algorithm Details", variable=include_algorithm_details).pack(anchor='w', padx=5, pady=2)
        ttk.Checkbutton(options_frame, text="Include Performance Metrics", variable=include_performance_metrics).pack(anchor='w', padx=5, pady=2)
        ttk.Checkbutton(options_frame, text="Include Keyword Analysis", variable=include_keyword_analysis).pack(anchor='w', padx=5, pady=2)
        
        # Buttons
        button_frame = ttk.Frame(export_window)
        button_frame.pack(fill='x', padx=10, pady=10)
        
        def do_export():
            format_type = export_format.get()
            
            if format_type == "md":
                filename = filedialog.asksaveasfilename(
                    title="Export Markdown Report",
                    defaultextension=".md",
                    filetypes=[("Markdown files", "*.md"), ("All files", "*.*")]
                )
                
                if filename:
                    try:
                        job_title = self.batch_job_title_var.get()
                        report_content = self.analyzer.generate_markdown_report(self.current_results, job_title)
                        
                        with open(filename, 'w', encoding='utf-8') as f:
                            f.write(report_content)
                        
                        messagebox.showinfo("Success", f"Markdown report exported to {filename}")
                        export_window.destroy()
                    except Exception as e:
                        messagebox.showerror("Error", f"Export failed: {str(e)}")
            
            else:
                filetypes = [("CSV files", "*.csv")] if format_type == "csv" else [("JSON files", "*.json")]
                filetypes.append(("All files", "*.*"))
                
                filename = filedialog.asksaveasfilename(
                    title=f"Export {format_type.upper()} Results",
                    defaultextension=f".{format_type}",
                    filetypes=filetypes
                )
                
                if filename:
                    try:
                        self.analyzer.export_detailed_report(self.current_results, filename)
                        messagebox.showinfo("Success", f"Results exported to {filename}")
                        export_window.destroy()
                    except Exception as e:
                        messagebox.showerror("Error", f"Export failed: {str(e)}")
        
        ttk.Button(button_frame, text="Export", command=do_export).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Cancel", command=export_window.destroy).pack(side='left', padx=5)
    
    def show_single_cv_performance(self):
        """Show performance analysis for single CV"""
        if not hasattr(self, 'last_single_result') or not self.last_single_result:
            messagebox.showwarning("Warning", "Please analyze a CV first")
            return
        
        # Switch to performance tab and generate charts
        self.notebook.select(2)  # Performance Analysis tab is index 2
        self.current_results = [self.last_single_result]
        self.generate_performance_charts()

def main():
    """Main function to run the GUI application"""
    root = tk.Tk()
    app = CVAnalyzerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()