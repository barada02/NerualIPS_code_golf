from code_golf_utils import load_examples, show_examples, show_legend

def show_task_examples(task_num=0):
    """Show examples for a specific task number."""
    examples = load_examples(task_num)
    
    print(f"=== TASK {task_num:03d} EXAMPLES ===")
    
    # Show training examples
    if examples['train']:
        print(f"\nTRAINING EXAMPLES ({len(examples['train'])}):")
        show_examples(examples['train'])
    
    # Show test examples  
    if examples['test']:
        print(f"\nTEST EXAMPLES ({len(examples['test'])}):")
        show_examples(examples['test'])
        
    # Show arc-gen examples
    if examples['arc-gen']:
        print(f"\nARC-GEN EXAMPLES ({len(examples['arc-gen'])}):")
        show_examples(examples['arc-gen'])
        
    print("\nCOLOR LEGEND:")
    show_legend()

if __name__ == "__main__":
    # Show task 0 examples
    show_task_examples(0)
    
    # Uncomment to show a real task (if you have the JSON files)
    # show_task_examples(1)