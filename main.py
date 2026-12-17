# Shortest Path in ASCII Grid Mazes
# Make.fun Bounty: u-bryanphan-tiny-maze-shortest-path-fewest-python-3eccfb3d
# Python 3.13, standard library only, no network
# Reads from /input/<id>.in, writes to /output/<id>.out

import sys
from collections import deque

def solve_maze(maze):
    """BFS shortest path in 4-directional grid maze.
    
    Args:
        maze: list of strings, each string is a row
            '.' = open cell, '#' = wall, 'S' = start, 'E' = end
    
    Returns:
        shortest path length from S to E, or -1 if unreachable
    """
    rows = len(maze)
    cols = len(maze[0]) if rows > 0 else 0
    
    # Find start and end
    start = None
    end = None
    for r in range(rows):
        for c in range(cols):
            if maze[r][c] == 'S':
                start = (r, c)
            elif maze[r][c] == 'E':
                end = (r, c)
    
    if start is None or end is None:
        return -1
    
    # BFS
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # 4-directional
    visited = set()
    visited.add(start)
    queue = deque([(start[0], start[1], 0)])  # (row, col, distance)
    
    while queue:
        r, c, d = queue.popleft()
        if (r, c) == end:
            return d
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                cell = maze[nr][nc]
                if cell != '#':  # open cell (., S, E are all traversable)
                    visited.add((nr, nc))
                    queue.append((nr, nc, d + 1))
    
    return -1  # unreachable

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    
    lines = data.split('\n')
    idx = 0
    
    try:
        T = int(lines[idx])
        idx += 1
    except (IndexError, ValueError):
        return
    
    results = []
    for _ in range(T):
        try:
            H = int(lines[idx])
            W = int(lines[idx + 1])
            idx += 2
        except (IndexError, ValueError):
            break
        
        maze = []
        for _ in range(H):
            if idx < len(lines):
                maze.append(lines[idx])
                idx += 1
        
        result = solve_maze(maze)
        results.append(str(result))
    
    # Write to /output/<id>.out
    import os
    output_dir = '/output'
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, 'maze_solver.out'), 'w') as f:
        f.write('\n'.join(results))

if __name__ == '__main__':
    main()