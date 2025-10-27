from code_golf_utils import load_examples, show_examples, show_legend

# Method 1: Show all training examples for task 0
examples = load_examples(0)
print("Training examples:")
show_examples(examples['train'])

# Method 2: Show test examples  
print("Test examples:")
show_examples(examples['test'])

# Method 3: Show arc-gen examples
print("Arc-gen examples:")
show_examples(examples['arc-gen'])

# Method 4: Show all examples together
all_examples = examples['train'] + examples['test'] + examples['arc-gen']
print("All examples:")
show_examples(all_examples)

# Method 5: Show with different background colors
print("Expected result (green background):")
show_examples(examples['train'], bgcolor=(200, 255, 200))

print("Your result (red background):")  
show_examples(examples['train'], bgcolor=(255, 200, 200))

# Method 6: Show just one specific example
single_example = [examples['train'][0]]  # Note: wrap in list!
print("Just the first training example:")
show_examples(single_example)

# Method 7: Show color legend
print("Color legend:")
show_legend()

# Method 8: Create custom example to show
custom_example = [{
    "input": [[1, 2], [3, 4]], 
    "output": [[0, 1], [2, 3]]
}]
print("Custom example:")
show_examples(custom_example)