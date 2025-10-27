#!/usr/bin/env python3

# Import the utility functions
from code_golf_utils import load_examples, verify_program, show_examples, show_legend

def test_task(task_num=0):
    """Test a task solution."""
    print(f"Testing Task {task_num:03d}")
    print("=" * 40)
    
    # Load the examples for this task
    examples = load_examples(task_num)
    
    print(f"Loaded {len(examples['train'])} training examples")
    print(f"Loaded {len(examples['test'])} test examples") 
    print(f"Loaded {len(examples['arc-gen'])} arc-gen examples")
    print()
    
    # Show the examples visually (if matplotlib is available)
    try:
        print("Training Examples:")
        show_examples(examples['train'])
        
        print("\nTest Examples:")
        show_examples(examples['test'])
        
        print("\nColor Legend:")
        show_legend()
    except ImportError:
        print("Matplotlib not available - skipping visualization")
        print("First training example:")
        print("Input:", examples['train'][0]['input'])
        print("Output:", examples['train'][0]['output'])
    
    # Verify your solution
    print("\nVerifying your solution...")
    verify_program(task_num, examples)

if __name__ == "__main__":
    # Test task 0 (the built-in example)
    test_task(0)