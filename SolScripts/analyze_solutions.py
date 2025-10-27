"""
Solution Analysis Script for NeurIPS 2025 Google Code Golf Championship
Analyzes all solution files in submission folder and generates CSV report with scoring.

Usage: python analyze_solutions.py
Output: Creates analysis_report.csv with detailed scoring and validation results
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


def validate_solution(task_file, task_data):
    """Validate a solution file against task data."""
    if not os.path.exists(task_file):
        return False, "File not found"
    
    if not task_data:
        return False, "No task data available"
    
    try:
        # Import the solution module
        spec = importlib.util.spec_from_file_location("solution", task_file)
        if spec is None:
            return False, "Unable to import solution file"
        
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        
        if not hasattr(module, "p"):
            return False, "Function p() not found in solution"
        
        program = getattr(module, "p")
        if not callable(program):
            return False, "Function p() is not callable"
        
        # Test on all examples
        all_examples = task_data.get("train", []) + task_data.get("test", []) + task_data.get("arc-gen", [])
        
        for example in all_examples:
            example_copy = copy.deepcopy(example)
            try:
                result = program(example_copy["input"])
                
                # Convert result to proper format
                result = json.dumps(result)
                result = result.replace("true", "1").replace("false", "0")
                
                # Check for unsafe characters
                unsafe_chars = re.compile(r"[^0-9,\[\]\s\.]")
                if unsafe_chars.search(result):
                    return False, f"Invalid output format: {result[:100]}"
                
                result = json.loads(result)
                
                # Compare arrays without numpy for compatibility
                def arrays_equal(a1, a2):
                    if len(a1) != len(a2):
                        return False
                    for i in range(len(a1)):
                        if len(a1[i]) != len(a2[i]):
                            return False
                        for j in range(len(a1[i])):
                            if a1[i][j] != a2[i][j]:
                                return False
                    return True
                
                if not arrays_equal(result, example_copy["output"]):
                    return False, "Output mismatch on test case"
                    
            except Exception as e:
                return False, f"Runtime error: {str(e)[:100]}"
        
        return True, "All tests passed"
        
    except Exception as e:
        return False, f"Import/execution error: {str(e)[:100]}"


def analyze_solutions(submission_dir="submission", data_dir="../Data"):
    """Analyze all solution files and generate report."""
    if not os.path.exists(submission_dir):
        print(f"Error: Submission directory '{submission_dir}' not found")
        return
    
    results = []
    
    # Get all Python files in submission directory
    solution_files = [f for f in os.listdir(submission_dir) if f.endswith('.py')]
    
    print(f"Found {len(solution_files)} solution files to analyze...")
    
    for filename in sorted(solution_files):
        print(f"Analyzing {filename}...")
        
        # Extract task number from filename (assuming format like task001.py)
        task_match = re.search(r'task(\d+)\.py', filename)
        if not task_match:
            print(f"  Warning: Could not extract task number from {filename}")
            continue
            
        task_num = int(task_match.group(1))
        task_file = os.path.join(submission_dir, filename)
        
        # Get file size
        file_size = os.path.getsize(task_file)
        
        # Load task data
        task_data = load_task_data(task_num, data_dir)
        
        # Validate solution
        is_correct, validation_msg = validate_solution(task_file, task_data)
        
        # Calculate score
        score = calculate_score(file_size, is_correct)
        
        # Store results
        results.append({
            'task_name': f"task{task_num:03d}",
            'filename': filename,
            'file_size': file_size,
            'score': score,
            'validation_status': 'PASS' if is_correct else 'FAIL',
            'validation_message': validation_msg
        })
        
        print(f"  Size: {file_size} bytes, Score: {score}, Status: {'PASS' if is_correct else 'FAIL'}")
    
    # Write results to CSV
    output_file = "analysis_report.csv"
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['task_name', 'filename', 'file_size', 'score', 'validation_status', 'validation_message']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for result in results:
            writer.writerow(result)
    
    # Print summary
    total_files = len(results)
    passed_files = sum(1 for r in results if r['validation_status'] == 'PASS')
    total_score = sum(r['score'] for r in results)
    
    print(f"\n=== ANALYSIS SUMMARY ===")
    print(f"Total files analyzed: {total_files}")
    print(f"Passed validation: {passed_files}")
    print(f"Failed validation: {total_files - passed_files}")
    print(f"Total score: {total_score:.3f}")
    print(f"Average score per task: {total_score/total_files:.3f}" if total_files > 0 else "No files analyzed")
    print(f"Results saved to: {output_file}")


if __name__ == "__main__":
    analyze_solutions()