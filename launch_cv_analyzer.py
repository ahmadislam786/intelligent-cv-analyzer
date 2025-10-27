#!/usr/bin/env python3
"""
CV Analyzer Launcher
Quick launcher script for the CV Analyzer system
"""

import sys
import os
import subprocess
from pathlib import Path

def print_banner():
    """Print welcome banner"""
    print("🎯" + "="*60 + "🎯")
    print("    INTELLIGENT CV ANALYZER - STRING MATCHING SYSTEM")
    print("🎯" + "="*60 + "🎯")
    print()

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = [
        'pandas', 'matplotlib', 'docx2txt', 'PyPDF2', 'pdfplumber'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n💡 Run: python install_dependencies.py")
        return False
    
    print("✅ All dependencies are installed")
    return True

def show_menu():
    """Display main menu"""
    print("\n📋 Choose an option:")
    print("1. 🖥️  Launch GUI Application (Recommended)")
    print("2. 🔧 Install Dependencies")
    print("3. 📁 Check Dataset")
    print("4. ❓ Show Help")
    print("5. 🚪 Exit")
    print()

def launch_gui():
    """Launch the GUI application"""
    print("🖥️ Launching GUI Application...")
    try:
        subprocess.run([sys.executable, "cv_analyzer_gui.py"])
    except FileNotFoundError:
        print("❌ cv_analyzer_gui.py not found!")
    except Exception as e:
        print(f"❌ Error launching GUI: {str(e)}")



def install_dependencies():
    """Install required dependencies"""
    print("🔧 Installing Dependencies...")
    try:
        subprocess.run([sys.executable, "install_dependencies.py"])
    except FileNotFoundError:
        print("❌ install_dependencies.py not found!")
        print("💡 Try: pip install -r requirements.txt")
    except Exception as e:
        print(f"❌ Error installing dependencies: {str(e)}")

def check_dataset():
    """Check dataset directory"""
    print("📁 Checking Dataset...")
    
    dataset_path = Path("DataSet")
    if dataset_path.exists():
        files = list(dataset_path.iterdir())
        pdf_files = [f for f in files if f.suffix.lower() == '.pdf']
        docx_files = [f for f in files if f.suffix.lower() in ['.docx', '.doc']]
        
        print(f"✅ Dataset directory found")
        print(f"   📄 PDF files: {len(pdf_files)}")
        print(f"   📝 DOCX files: {len(docx_files)}")
        print(f"   📁 Total files: {len(files)}")
        
        if len(files) == 0:
            print("⚠️  Dataset directory is empty")
            print("💡 Add some CV files (PDF/DOCX) to the DataSet directory")
    else:
        print("❌ DataSet directory not found")
        print("💡 Create a 'DataSet' directory and add CV files")
    


def show_help():
    """Show help information"""
    print("❓ CV Analyzer Help")
    print("="*50)
    print()
    print("📖 Quick Start Guide:")
    print("1. Install dependencies: python install_dependencies.py")
    print("2. Add CV files to DataSet/ directory")
    print("3. Launch GUI: python cv_analyzer_gui.py")
    print()
    print("📁 File Structure:")
    print("   cv_analyzer.py        - Core analysis engine")
    print("   cv_analyzer_gui.py    - GUI application")
    print("   launch_cv_analyzer.py - Interactive launcher")
    print("   DataSet/              - Your CV files go here")
    print()
    print("🔍 Supported File Formats:")
    print("   - PDF files (.pdf)")
    print("   - Word documents (.docx, .doc)")
    print("   - Text files (.txt)")
    print()
    print("🎯 Job Profiles Available:")
    print("   - Data Scientist")
    print("   - Web Developer")
    print("   - Software Tester")
    print("   - Mobile Developer")
    print("   - DevOps Engineer")
    print()
    print("📊 Algorithms Implemented:")
    print("   - Brute Force (O(n×m))")
    print("   - Rabin-Karp (O(n+m) average)")
    print("   - KMP (O(n+m) guaranteed)")
    print()

def main():
    """Main launcher function"""
    print_banner()
    
    # Check if we're in the right directory
    if not Path("cv_analyzer.py").exists():
        print("❌ cv_analyzer.py not found!")
        print("💡 Make sure you're in the correct directory")
        return
    
    while True:
        show_menu()
        
        try:
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                if check_dependencies():
                    launch_gui()
                else:
                    print("💡 Install dependencies first (option 2)")
            
            elif choice == '2':
                install_dependencies()
            
            elif choice == '3':
                check_dataset()
            
            elif choice == '4':
                show_help()
            
            elif choice == '5':
                print("👋 Thank you for using CV Analyzer!")
                break
            
            else:
                print("❌ Invalid choice. Please enter 1-5.")
        
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {str(e)}")
        
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()