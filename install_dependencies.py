#!/usr/bin/env python3
"""
Installation script for CV Analyzer dependencies
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a package using pip"""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        return True
    except subprocess.CalledProcessError:
        return False

def main():
    """Install all required dependencies"""
    print("CV Analyzer - Dependency Installation")
    print("=" * 40)
    
    # Required packages
    packages = [
        "pandas>=1.3.0",
        "matplotlib>=3.3.0",
        "numpy>=1.20.0",
        "python-docx>=0.8.11",
        "PyPDF2>=2.0.0",
        "pdfplumber>=0.6.0",
        "docx2txt>=0.8",
        "openpyxl>=3.0.0"
    ]
    
    print(f"Installing {len(packages)} packages...")
    print()
    
    failed_packages = []
    
    for package in packages:
        print(f"Installing {package}...", end=" ")
        if install_package(package):
            print("✓ Success")
        else:
            print("✗ Failed")
            failed_packages.append(package)
    
    print()
    print("Installation Summary:")
    print(f"Successfully installed: {len(packages) - len(failed_packages)}/{len(packages)} packages")
    
    if failed_packages:
        print("Failed packages:")
        for package in failed_packages:
            print(f"  - {package}")
        print("\nYou can try installing failed packages manually using:")
        print("pip install <package_name>")
    else:
        print("All packages installed successfully!")
        print("\nYou can now run the CV Analyzer:")
        print("python cv_analyzer_gui.py")

if __name__ == "__main__":
    main()