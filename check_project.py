"""
Project Verification Script
Author: RSK World
Website: https://rskworld.in
Email: help@rskworld.in
Phone: +91 93305 39277

This script checks all project files for errors and missing components.
"""

# Author: RSK World
# Website: https://rskworld.in
# Email: help@rskworld.in
# Phone: +91 93305 39277

import os
import sys
import ast
from pathlib import Path

def check_file_exists(filepath):
    """Check if a file exists."""
    return os.path.exists(filepath)

def check_python_syntax(filepath):
    """Check Python file syntax."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
        ast.parse(code)
        return True, None
    except SyntaxError as e:
        return False, str(e)
    except Exception as e:
        return False, str(e)

def main():
    """Main verification function."""
    print("="*60)
    print("Project Verification - Geographic Heatmap")
    print("Author: RSK World")
    print("="*60)
    
    errors = []
    warnings = []
    
    # Required Python files
    required_files = [
        'data_processor.py',
        'data_generator.py',
        'visualizer.py',
        'advanced_features.py',
        'example.py',
        'requirements.txt',
        'README.md',
        '.gitignore',
        'index.html'
    ]
    
    # Required notebooks
    required_notebooks = [
        'geographic_heatmap.ipynb',
        'advanced_features_demo.ipynb'
    ]
    
    print("\n1. Checking required files...")
    for file in required_files:
        if check_file_exists(file):
            print(f"   ✓ {file}")
        else:
            errors.append(f"Missing file: {file}")
            print(f"   ✗ {file} - MISSING")
    
    print("\n2. Checking notebooks...")
    for notebook in required_notebooks:
        if check_file_exists(notebook):
            print(f"   ✓ {notebook}")
        else:
            errors.append(f"Missing notebook: {notebook}")
            print(f"   ✗ {notebook} - MISSING")
    
    print("\n3. Checking Python syntax...")
    python_files = [
        'data_processor.py',
        'data_generator.py',
        'visualizer.py',
        'advanced_features.py',
        'example.py'
    ]
    
    for py_file in python_files:
        if check_file_exists(py_file):
            is_valid, error = check_python_syntax(py_file)
            if is_valid:
                print(f"   ✓ {py_file} - Syntax OK")
            else:
                errors.append(f"Syntax error in {py_file}: {error}")
                print(f"   ✗ {py_file} - Syntax Error: {error}")
    
    print("\n4. Checking folders...")
    required_folders = ['data', 'images', 'outputs']
    for folder in required_folders:
        if os.path.exists(folder) and os.path.isdir(folder):
            print(f"   ✓ {folder}/")
        else:
            warnings.append(f"Folder {folder}/ doesn't exist (will be created)")
            print(f"   ⚠ {folder}/ - Not found (will create)")
            os.makedirs(folder, exist_ok=True)
    
    print("\n5. Checking data files...")
    data_files = [
        'data_cities_population.csv',
        'data_timeseries_2025.csv',
        'data_events_2025.csv',
        'data_traffic.csv'
    ]
    
    for data_file in data_files:
        if check_file_exists(data_file):
            size = os.path.getsize(data_file)
            print(f"   ✓ {data_file} ({size:,} bytes)")
        else:
            warnings.append(f"Data file {data_file} not found")
            print(f"   ⚠ {data_file} - Not found")
    
    # Summary
    print("\n" + "="*60)
    print("Verification Summary")
    print("="*60)
    
    if errors:
        print(f"\n❌ ERRORS FOUND: {len(errors)}")
        for error in errors:
            print(f"   - {error}")
    else:
        print("\n✅ No errors found!")
    
    if warnings:
        print(f"\n⚠️  WARNINGS: {len(warnings)}")
        for warning in warnings:
            print(f"   - {warning}")
    else:
        print("\n✅ No warnings!")
    
    print("\n" + "="*60)
    
    return len(errors) == 0

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

