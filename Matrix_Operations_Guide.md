# Matrix Operations with Python Standard Libraries

A comprehensive guide for matrix manipulation using only Python's standard library modules for the ARC-AGI competition.

## 🧰 Available Standard Libraries
- `collections` - Counter, defaultdict, deque
- `itertools` - combinations, permutations, groupby, cycle
- `math` - mathematical functions
- `operator` - functional operators
- `re` - regular expressions (for pattern matching)
- `string` - string constants and utilities
- `struct` - binary data handling

---

## 📐 Basic Matrix Operations

### Grid Creation & Initialization
```python
# Empty grids
[[0] * cols for _ in range(rows)]
[[0 for _ in range(cols)] for _ in range(rows)]

# Copy grids
[row[:] for row in grid]
copy.deepcopy(grid)

# Grid from pattern
[[i % 2 for i in range(cols)] for _ in range(rows)]
```

### Dimensions & Properties
```python
# Shape
rows, cols = len(grid), len(grid[0])

# Flatten
flat = [cell for row in grid for cell in row]

# Color counting
from collections import Counter
colors = Counter(flat)
```

---

## 🔄 Matrix Transformations

### Rotation Operations
```python
# 90° clockwise
rotated = [[grid[rows-1-j][i] for j in range(rows)] for i in range(cols)]

# 90° counter-clockwise  
rotated = [[grid[j][cols-1-i] for j in range(rows)] for i in range(cols)]

# 180°
rotated = [[grid[rows-1-i][cols-1-j] for j in range(cols)] for i in range(rows)]
```

### Reflection Operations
```python
# Horizontal flip
flipped = [row[::-1] for row in grid]

# Vertical flip
flipped = grid[::-1]

# Diagonal flip (transpose)
transposed = [[grid[j][i] for j in range(rows)] for i in range(cols)]
```

### Translation & Shifting
```python
# Shift right
shifted = [[0] + row[:-1] for row in grid]

# Shift down
shifted = [[0] * cols] + grid[:-1]

# Circular shift using itertools.cycle
from itertools import cycle, islice
shifted_row = list(islice(cycle(row), start, start + len(row)))
```

---

## 🎯 Pattern Detection & Analysis

### Using `itertools` for Patterns
```python
from itertools import groupby, combinations, permutations

# Group consecutive identical elements
groups = [list(g) for k, g in groupby(row)]

# Find all 2x2 combinations
for i, j in combinations(range(size), 2):
    # Process pairs

# Generate all permutations of a sequence
for perm in permutations([0, 1, 2]):
    # Test permutation
```

### Pattern Matching with `re`
```python
import re

# Convert row to string for pattern matching
row_str = ''.join(map(str, row))
pattern = re.compile(r'123+')  # Find 1 followed by 2 followed by one or more 3s
matches = pattern.findall(row_str)
```

### Neighbor Analysis
```python
# 4-connectivity
directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]

# 8-connectivity  
directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]

# Get valid neighbors
def get_neighbors(r, c, rows, cols):
    return [(r+dr, c+dc) for dr, dc in directions 
            if 0 <= r+dr < rows and 0 <= c+dc < cols]
```

---

## 🧮 Mathematical Operations

### Using `math` Module
```python
import math

# Distance calculations
distance = math.sqrt((x2-x1)**2 + (y2-y1)**2)

# Angles and geometry
angle = math.atan2(dy, dx)
cos_val = math.cos(angle)

# Logarithms for scaling
scaled = math.log2(value)
```

### Using `operator` Module
```python
from operator import add, mul, xor, and_, or_

# Element-wise operations
result = [add(a, b) for a, b in zip(row1, row2)]

# Functional programming
from functools import reduce
total = reduce(add, row)  # Sum all elements
```

---

## 🔍 Advanced Pattern Operations

### Connected Components (using BFS/DFS)
```python
from collections import deque

def find_components(grid, target_color):
    visited = set()
    components = []
    
    def bfs(start_r, start_c):
        queue = deque([(start_r, start_c)])
        component = []
        
        while queue:
            r, c = queue.popleft()
            if (r, c) in visited:
                continue
                
            visited.add((r, c))
            component.append((r, c))
            
            for nr, nc in get_neighbors(r, c, len(grid), len(grid[0])):
                if grid[nr][nc] == target_color and (nr, nc) not in visited:
                    queue.append((nr, nc))
        
        return component
    
    # Find all components
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == target_color and (r, c) not in visited:
                components.append(bfs(r, c))
    
    return components
```

### Shape Detection
```python
# Rectangle detection
def find_rectangles(grid, color):
    rectangles = []
    # Implementation using itertools.combinations for corner detection
    
# Line detection  
def find_lines(grid, color):
    lines = []
    # Horizontal lines
    for r in range(len(grid)):
        line_segments = []
        for k, g in groupby(enumerate(grid[r]), key=lambda x: x[1] == color):
            if k:  # If it's the target color
                segment = list(g)
                if len(segment) > 1:  # Line must have length > 1
                    line_segments.append(segment)
    return lines
```

### Symmetry Detection
```python
def has_horizontal_symmetry(grid):
    return grid == grid[::-1]

def has_vertical_symmetry(grid):
    return all(row == row[::-1] for row in grid)

def has_diagonal_symmetry(grid):
    rows, cols = len(grid), len(grid[0])
    if rows != cols:
        return False
    return all(grid[i][j] == grid[j][i] for i in range(rows) for j in range(cols))
```

---

## 🔢 Counting & Statistics

### Using `collections.Counter`
```python
from collections import Counter

# Color frequency
color_count = Counter(cell for row in grid for cell in row)
most_common = color_count.most_common(1)[0][0]

# Pattern counting
pattern_count = Counter()
for r in range(len(grid)-1):
    for c in range(len(grid[0])-1):
        pattern = (grid[r][c], grid[r][c+1], grid[r+1][c], grid[r+1][c+1])
        pattern_count[pattern] += 1
```

### Statistical Analysis
```python
# Using only built-ins and math
def grid_stats(grid):
    flat = [cell for row in grid for cell in row]
    
    # Basic stats
    total = sum(flat)
    count = len(flat)
    mean = total / count if count > 0 else 0
    
    # Variance
    variance = sum((x - mean) ** 2 for x in flat) / count if count > 0 else 0
    std_dev = math.sqrt(variance)
    
    return {
        'mean': mean,
        'std_dev': std_dev,
        'min': min(flat),
        'max': max(flat),
        'unique': len(set(flat))
    }
```

---

## 🎨 Color & Value Operations

### Color Mapping & Transformation
```python
# Color replacement
def replace_color(grid, old_color, new_color):
    return [[new_color if cell == old_color else cell for cell in row] for row in grid]

# Color swapping
def swap_colors(grid, color1, color2):
    return [[color2 if cell == color1 else color1 if cell == color2 else cell 
             for cell in row] for row in grid]

# Conditional coloring
def conditional_color(grid, condition_func, new_color):
    return [[new_color if condition_func(cell, r, c) else cell 
             for c, cell in enumerate(row)] for r, row in enumerate(grid)]
```

### Gradient & Progressive Operations
```python
# Create gradient using math functions
def create_gradient(rows, cols):
    return [[int(math.sin(r * math.pi / rows) * 9) for c in range(cols)] 
            for r in range(rows)]

# Progressive transformation
def progressive_transform(grid, func):
    result = [row[:] for row in grid]
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            result[r][c] = func(grid[r][c], r, c)
    return result
```

---

## 🔄 Sequence & Pattern Generation

### Using `itertools` for Complex Patterns
```python
from itertools import cycle, repeat, chain, product

# Repeating patterns
pattern = cycle([0, 1, 2])
row = [next(pattern) for _ in range(10)]

# Cartesian products for grid generation
colors = [0, 1, 2]
grid = [[a * b for a in colors] for b in colors]

# Chain multiple sequences
combined = list(chain([0, 1], [2, 3], [4, 5]))
```

### Rule-Based Generation
```python
# Cellular automata-like rules
def apply_rule(grid, rule_func):
    rows, cols = len(grid), len(grid[0])
    new_grid = [[0] * cols for _ in range(rows)]
    
    for r in range(rows):
        for c in range(cols):
            neighbors = [grid[nr][nc] for nr, nc in get_neighbors(r, c, rows, cols)]
            new_grid[r][c] = rule_func(grid[r][c], neighbors)
    
    return new_grid

# Example rule: Conway's Game of Life style
def life_rule(current, neighbors):
    alive_neighbors = sum(1 for n in neighbors if n == 1)
    if current == 1 and alive_neighbors in [2, 3]:
        return 1
    elif current == 0 and alive_neighbors == 3:
        return 1
    return 0
```

---

## 🎪 Practical ARC-AGI Techniques

### Common ARC Patterns
```python
# Border detection
def find_border(grid, color):
    rows, cols = len(grid), len(grid[0])
    border = []
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == color:
                if r == 0 or r == rows-1 or c == 0 or c == cols-1:
                    border.append((r, c))
                elif any(grid[r+dr][c+dc] != color for dr, dc in directions 
                        if 0 <= r+dr < rows and 0 <= c+dc < cols):
                    border.append((r, c))
    return border

# Fill enclosed regions
def flood_fill(grid, start_r, start_c, new_color):
    old_color = grid[start_r][start_c]
    if old_color == new_color:
        return grid
    
    result = [row[:] for row in grid]
    stack = [(start_r, start_c)]
    
    while stack:
        r, c = stack.pop()
        if result[r][c] != old_color:
            continue
            
        result[r][c] = new_color
        
        for nr, nc in get_neighbors(r, c, len(grid), len(grid[0])):
            if result[nr][nc] == old_color:
                stack.append((nr, nc))
    
    return result
```

### Template Matching
```python
def find_template(grid, template):
    """Find all occurrences of a template in the grid"""
    rows, cols = len(grid), len(grid[0])
    t_rows, t_cols = len(template), len(template[0])
    matches = []
    
    for r in range(rows - t_rows + 1):
        for c in range(cols - t_cols + 1):
            if all(grid[r+i][c+j] == template[i][j] 
                   for i in range(t_rows) for j in range(t_cols)):
                matches.append((r, c))
    
    return matches
```

---

## 💡 Code Golf Optimization Tips

### Minimize Character Count
```python
# Use list comprehensions
g = [[0]*c for _ in range(r)]  # Instead of nested loops

# Use operator module
from operator import add
result = list(map(add, row1, row2))  # Element-wise addition

# Use enumerate and zip
for i, (a, b) in enumerate(zip(list1, list2)):

# Use generator expressions where possible
total = sum(cell for row in grid for cell in row)
```

### Memory Efficient Operations
```python
# Generator for large operations
def process_grid(grid):
    for r, row in enumerate(grid):
        yield [process_cell(cell, r, c) for c, cell in enumerate(row)]

# In-place modifications when possible
for r in range(len(grid)):
    for c in range(len(grid[0])):
        grid[r][c] = transform(grid[r][c])
```

---

## 🚀 Quick Reference Functions

Save these optimized functions for common operations:

```python
# Utilities
def copy_grid(g): return [row[:] for row in g]
def get_shape(g): return len(g), len(g[0])
def flatten(g): return [cell for row in g for cell in row]

# Transformations  
def rotate_90(g): return [[g[len(g)-1-j][i] for j in range(len(g))] for i in range(len(g[0]))]
def flip_h(g): return [row[::-1] for row in g]
def flip_v(g): return g[::-1]

# Analysis
def count_colors(g): return Counter(flatten(g))
def find_color(g, c): return [(r, i) for r, row in enumerate(g) for i, cell in enumerate(row) if cell == c]

# Pattern operations
def replace_all(g, old, new): return [[new if cell == old else cell for cell in row] for row in g]
```

This guide provides a comprehensive foundation for matrix manipulation using only Python's standard libraries. Each technique can be combined and optimized for specific ARC-AGI tasks!