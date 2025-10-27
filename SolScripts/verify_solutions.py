"""
Solution Verification Script for NeurIPS 2025 Google Code Golf Championship
Quick verification of solution files without detailed scoring analysis.

Usage: python verify_solutions.py [task_number]
       python verify_solutions.py              # Verify all solutions
       python verify_solutions.py 1           # Verify only task001.py

Features:
- Fast validation without visualization
- Batch processing of all solutions
- Individual task verification
- Detailed error reporting
"""

import os
import json
import copy
import importlib.util
import sys
import traceback
import re
import signal
import time


def timeout_handler(signum, frame):
    raise TimeoutError("Solution execution timed out")


def run_with_timeout(func, args, timeout_seconds=5):
    """Run a function with a timeout."""
    if sys.platform == "win32":
        # Windows doesn't support signal.alarm, use a simple time check
        start_time = time.time()
        try:
            result = func(*args)
            if time.time() - start_time > timeout_seconds:
                raise TimeoutError("Solution execution timed out")
            return result
        except Exception as e:
            if time.time() - start_time > timeout_seconds:
                raise TimeoutError("Solution execution timed out")
            raise e
    else:
        # Unix systems can use signal.alarm
        signal.signal(signal.SIGALRM, timeout_handler)
        signal.alarm(timeout_seconds)
        try:
            result = func(*args)
            signal.alarm(0)  # Cancel the alarm
            return result
        except Exception as e:
            signal.alarm(0)  # Cancel the alarm
            raise e


def load_task_data(task_num, data_dir="../Data"):
    """Load task data from JSON file."""
    try:
        task_file = os.path.join(data_dir, f"task{task_num:03d}.json")
        with open(task_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    """Load task data from JSON file."""
    try:
        task_file = os.path.join(data_dir, f"task{task_num:03d}.json")
        with open(task_file, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        return None


def verify_solution(task_file, task_data, verbose=True):
    """Verify a single solution file against task data."""
    if not os.path.exists(task_file):
        if verbose:
            print(f"❌ File not found: {task_file}")
        return False, "File not found"
    
    if not task_data:
        if verbose:
            print(f"❌ No task data available for verification")
        return False, "No task data available"
    
    try:
        # Import the solution module
        spec = importlib.util.spec_from_file_location("solution", task_file)
        if spec is None:
            if verbose:
                print(f"❌ Unable to import solution file")
            return False, "Unable to import solution file"
        
        module = importlib.util.module_from_spec(spec)
        
        # Capture and handle syntax errors during import
        try:
            spec.loader.exec_module(module)
        except SyntaxError as e:
            error_msg = f"Syntax error at line {e.lineno}: {e.msg}"
            if e.text:
                error_msg += f"\n   Code: {e.text.strip()}"
            if verbose:
                print(f"❌ {error_msg}")
                print(f"   File: {e.filename}")
            return False, error_msg
        except Exception as e:
            error_msg = f"Import error: {str(e)}"
            if verbose:
                print(f"❌ {error_msg}")
            return False, error_msg
        
        if not hasattr(module, "p"):
            if verbose:
                print(f"❌ Function p() not found in solution")
            return False, "Function p() not found"
        
        program = getattr(module, "p")
        if not callable(program):
            if verbose:
                print(f"❌ Function p() is not callable")
            return False, "Function p() is not callable"
        
        # Test on all example sets
        test_results = {}
        
        for example_set in ['train', 'test', 'arc-gen']:
            examples = task_data.get(example_set, [])
            if not examples:
                continue
                
            passed = 0
            total = len(examples)
            
            for i, example in enumerate(examples):
                example_copy = copy.deepcopy(example)
                try:
                    # Run with timeout to prevent hanging
                    result = run_with_timeout(program, [example_copy["input"]], timeout_seconds=5)
                    
                    # Convert result to proper format
                    result = json.dumps(result)
                    result = result.replace("true", "1").replace("false", "0")
                    
                    # Check for unsafe characters (competition constraint)
                    unsafe_chars = re.compile(r"[^0-9,\[\]\s\.]")
                    if unsafe_chars.search(result):
                        if verbose:
                            print(f"❌ Invalid output format in {example_set} example {i+1}")
                        return False, f"Invalid output format in {example_set}"
                    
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
                    
                    if arrays_equal(result, example_copy["output"]):
                        passed += 1
                    else:
                        if verbose:
                            print(f"❌ Output mismatch in {example_set} example {i+1}")
                        return False, f"Output mismatch in {example_set}"
                        
                except TimeoutError:
                    if verbose:
                        print(f"❌ Timeout (>5s) in {example_set} example {i+1}")
                    return False, f"Timeout in {example_set} - solution takes too long"
                except Exception as e:
                    if verbose:
                        print(f"❌ Runtime error in {example_set} example {i+1}: {str(e)[:100]}")
                    return False, f"Runtime error in {example_set}: {str(e)[:100]}"
            
            test_results[example_set] = (passed, total)
        
        # Report results
        if verbose:
            print(f"✅ All tests passed!")
            for example_set, (passed, total) in test_results.items():
                if total > 0:
                    print(f"   {example_set}: {passed}/{total}")
        
        return True, "All tests passed"
        
    except Exception as e:
        if verbose:
            print(f"❌ Import/execution error: {str(e)[:100]}")
        return False, f"Import/execution error: {str(e)[:100]}"


def verify_single_task(task_num, submission_dir="submission", data_dir="../Data"):
    """Verify a single task solution."""
    filename = f"task{task_num:03d}.py"
    task_file = os.path.join(submission_dir, filename)
    
    print(f"Verifying {filename}...")
    print(f"File size: {os.path.getsize(task_file) if os.path.exists(task_file) else 'N/A'} bytes")
    print()
    
    # Load task data
    task_data = load_task_data(task_num, data_dir)
    
    # Verify solution
    is_correct, message = verify_solution(task_file, task_data, verbose=True)
    
    print()
    if is_correct:
        print(f"🎉 Task {task_num:03d} solution is READY for submission!")
    else:
        print(f"⚠️  Task {task_num:03d} solution needs fixes: {message}")


def verify_all_solutions(submission_dir="submission", data_dir="../Data", stop_on_error=False):
    """Verify all solution files in batch mode."""
    if not os.path.exists(submission_dir):
        print(f"Error: Submission directory '{submission_dir}' not found")
        return
    
    # Get all Python files in submission directory
    solution_files = [f for f in os.listdir(submission_dir) if f.endswith('.py')]
    
    if not solution_files:
        print("No solution files found in submission directory")
        return
    
    print(f"Found {len(solution_files)} solution files to verify...")
    if stop_on_error:
        print("🛑 STOP-ON-ERROR MODE: Will halt on first error for debugging")
    print("=" * 50)
    
    passed = 0
    failed = 0
    
    for filename in sorted(solution_files):
        # Extract task number from filename
        task_match = re.search(r'task(\d+)\.py', filename)
        if not task_match:
            print(f"⚠️  Skipping {filename}: Could not extract task number")
            continue
            
        task_num = int(task_match.group(1))
        task_file = os.path.join(submission_dir, filename)
        
        print(f"Verifying {filename}... ", end="", flush=True)
        
        # Load task data and verify
        task_data = load_task_data(task_num, data_dir)
        is_correct, message = verify_solution(task_file, task_data, verbose=stop_on_error)
        
        if is_correct:
            print("✅ PASS")
            passed += 1
        else:
            print(f"❌ FAIL - {message}")
            failed += 1
            
            if stop_on_error:
                print(f"\n{'='*60}")
                print(f"🛑 STOPPED on first error in {filename}")
                print(f"{'='*60}")
                print(f"📍 Error details: {message}")
                print(f"📂 File location: {task_file}")
                print(f"� Task number: {task_num}")
                
                # Show file contents for context
                print(f"\n📄 File contents:")
                try:
                    with open(task_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                        lines = content.split('\n')
                        for i, line in enumerate(lines[:10], 1):  # Show first 10 lines
                            print(f"   {i:2d}: {line}")
                        if len(lines) > 10:
                            print(f"   ... ({len(lines)-10} more lines)")
                except Exception as e:
                    print(f"   Could not read file: {e}")
                
                print(f"\n�🔧 Fix this file and run again to continue verification")
                print(f"{'='*60}")
                return
    
    print("=" * 50)
    print(f"SUMMARY: {passed} passed, {failed} failed out of {passed + failed} solutions")
    
    if failed == 0:
        print("🎉 All solutions are ready for submission!")
    else:
        print(f"⚠️  {failed} solutions need attention before submission")


def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) == 1:
        # Verify all solutions
        verify_all_solutions()
    elif len(sys.argv) == 2:
        arg = sys.argv[1]
        if arg == "--stop-on-error" or arg == "-s":
            # Stop on first error mode
            verify_all_solutions(stop_on_error=True)
        else:
            try:
                task_num = int(arg)
                verify_single_task(task_num)
            except ValueError:
                print("Error: Task number must be an integer")
                print("Usage: python verify_solutions.py [options] [task_number]")
    else:
        print("Usage: python verify_solutions.py [options] [task_number]")
        print("  No arguments: verify all solutions (continue on errors)")
        print("  --stop-on-error or -s: stop on first error for debugging") 
        print("  task_number: verify specific task only")


if __name__ == "__main__":
    main()