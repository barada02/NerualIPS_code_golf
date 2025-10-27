"""
File Analysis Script for NeurIPS 2025 Google Code Golf Championship
Analyzes all solution files for size, complexity, patterns, and potential scores.
NO VALIDATION - Fast analysis only. Use verify_solutions.py for testing correctness.

Usage: python analyze_solutions.py
Output: Creates file_analysis_report.csv with detailed file metrics and statistics
"""

import os
import csv
import json
import copy
import importlib.util
import sys
import traceback
import re


def load_task_data(task_num, data_dir="../Data"):
    """Load task data from JSON file."""
    try:
        task_file = os.path.join(data_dir, f"task{task_num:03d}.json")
        with open(task_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def calculate_score(file_size, is_correct):
    """Calculate score based on code golf rules."""
    if not is_correct:
        return 0.001
    return max(1, 2500 - file_size)


def analyze_file_info(task_file):
    """Analyze file information without running the code."""
    if not os.path.exists(task_file):
        return None
    
    info = {}
    
    try:
        # Basic file info
        with open(task_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        info['file_size'] = len(content)
        info['line_count'] = len(content.split('\n'))
        info['char_count'] = len(content)
        info['has_function_p'] = 'def p(' in content or 'p=' in content
        
        # Count different constructs
        info['lambda_count'] = content.count('lambda')
        info['for_count'] = content.count('for ')
        info['if_count'] = content.count('if ')
        info['import_count'] = content.count('import')
        
        # Check for common patterns
        info['uses_comprehension'] = '[' in content and 'for' in content
        info['uses_zip'] = 'zip(' in content
        info['uses_map'] = 'map(' in content
        info['uses_range'] = 'range(' in content
        
        # Syntax check (basic)
        try:
            compile(content, task_file, 'exec')
            info['syntax_valid'] = True
            info['syntax_error'] = None
        except SyntaxError as e:
            info['syntax_valid'] = False
            info['syntax_error'] = f"Line {e.lineno}: {e.msg}"
        
        return info
        
    except Exception as e:
        return {'error': f"File analysis error: {str(e)[:100]}"}


def get_code_complexity_score(content):
    """Calculate a simple complexity score for the code."""
    score = 0
    
    # Penalty for length
    score += len(content) * 0.1
    
    # Penalty for nested structures
    score += content.count('[') * 2
    score += content.count('(') * 1
    score += content.count('for') * 3
    score += content.count('if') * 2
    score += content.count('lambda') * 5
    
    # Bonus for concise constructs
    score -= content.count('zip') * 2
    score -= content.count('map') * 2
    
    return round(score, 2)


def analyze_solutions(submission_dir="submission", data_dir="../Data"):
    """Analyze all solution files and generate detailed report without validation."""
    if not os.path.exists(submission_dir):
        print(f"Error: Submission directory '{submission_dir}' not found")
        return
    
    results = []
    
    # Get all Python files in submission directory
    solution_files = [f for f in os.listdir(submission_dir) if f.endswith('.py')]
    
    print(f"Found {len(solution_files)} solution files to analyze...")
    print("Analyzing file properties (no validation - use verify_solutions.py for that)...")
    
    for filename in sorted(solution_files):
        if len(results) % 50 == 0:  # Progress indicator
            print(f"  Progress: {len(results)}/{len(solution_files)} files analyzed...")
        
        # Extract task number from filename
        task_match = re.search(r'task(\d+)\.py', filename)
        if not task_match:
            continue
            
        task_num = int(task_match.group(1))
        task_file = os.path.join(submission_dir, filename)
        
        # Analyze file without running it
        file_info = analyze_file_info(task_file)
        if file_info is None or 'error' in file_info:
            continue
        
        # Read file content for analysis
        with open(task_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Calculate potential scores (assuming correct solutions)
        best_case_score = calculate_score(file_info['file_size'], True)
        worst_case_score = calculate_score(file_info['file_size'], False)
        
        # Get complexity score
        complexity = get_code_complexity_score(content)
        
        # Count task data examples (if available)
        task_data = load_task_data(task_num, data_dir)
        example_counts = {
            'train_examples': len(task_data.get('train', [])) if task_data else 0,
            'test_examples': len(task_data.get('test', [])) if task_data else 0,
            'arc_gen_examples': len(task_data.get('arc-gen', [])) if task_data else 0
        }
        
        # Store comprehensive results
        results.append({
            'task_name': f"task{task_num:03d}",
            'task_number': task_num,
            'filename': filename,
            'file_size_bytes': file_info['file_size'],
            'line_count': file_info['line_count'],
            'char_count': file_info['char_count'],
            'best_case_score': best_case_score,
            'worst_case_score': worst_case_score,
            'complexity_score': complexity,
            'has_function_p': file_info['has_function_p'],
            'syntax_valid': file_info['syntax_valid'],
            'syntax_error': file_info.get('syntax_error', ''),
            'lambda_count': file_info['lambda_count'],
            'for_loop_count': file_info['for_count'],
            'if_statement_count': file_info['if_count'],
            'import_count': file_info['import_count'],
            'uses_comprehension': file_info['uses_comprehension'],
            'uses_zip': file_info['uses_zip'],
            'uses_map': file_info['uses_map'],
            'uses_range': file_info['uses_range'],
            'train_examples': example_counts['train_examples'],
            'test_examples': example_counts['test_examples'],
            'arc_gen_examples': example_counts['arc_gen_examples'],
            'total_examples': sum(example_counts.values())
        })
    
    # Write results to CSV
    output_file = "file_analysis_report.csv"
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = [
            'task_name', 'task_number', 'filename', 'file_size_bytes', 'line_count', 'char_count',
            'best_case_score', 'worst_case_score', 'complexity_score', 'has_function_p', 'syntax_valid', 'syntax_error',
            'lambda_count', 'for_loop_count', 'if_statement_count', 'import_count',
            'uses_comprehension', 'uses_zip', 'uses_map', 'uses_range',
            'train_examples', 'test_examples', 'arc_gen_examples', 'total_examples'
        ]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for result in results:
            writer.writerow(result)
    
    # Calculate and print summary statistics
    total_files = len(results)
    syntax_valid_files = sum(1 for r in results if r['syntax_valid'])
    total_file_size = sum(r['file_size_bytes'] for r in results)
    avg_file_size = total_file_size / total_files if total_files > 0 else 0
    best_case_total_score = sum(r['best_case_score'] for r in results)
    
    # Find extremes
    if results:
        smallest_file = min(results, key=lambda x: x['file_size_bytes'])
        largest_file = max(results, key=lambda x: x['file_size_bytes'])
        highest_score = max(results, key=lambda x: x['best_case_score'])
        most_complex = max(results, key=lambda x: x['complexity_score'])
    
    print(f"\n=== FILE ANALYSIS SUMMARY ===")
    print(f"Total files analyzed: {total_files}")
    print(f"Syntax valid files: {syntax_valid_files}")
    print(f"Syntax errors: {total_files - syntax_valid_files}")
    print(f"Total file size: {total_file_size:,} bytes")
    print(f"Average file size: {avg_file_size:.1f} bytes")
    print(f"Best case total score: {best_case_total_score:.1f}")
    
    if results:
        print(f"\n=== EXTREMES ===")
        print(f"Smallest file: {smallest_file['filename']} ({smallest_file['file_size_bytes']} bytes)")
        print(f"Largest file: {largest_file['filename']} ({largest_file['file_size_bytes']} bytes)")
        print(f"Highest potential score: {highest_score['filename']} ({highest_score['best_case_score']:.1f} points)")
        print(f"Most complex: {most_complex['filename']} (complexity: {most_complex['complexity_score']:.1f})")
    
    print(f"\n📊 Results saved to: {output_file}")
    print(f"🔍 Use 'python verify_solutions.py' for validation testing")
    print(f"📈 Use Excel/LibreOffice to analyze the CSV data in detail")


if __name__ == "__main__":
    analyze_solutions()