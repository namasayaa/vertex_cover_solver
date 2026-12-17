# Minimum Vertex Cover Solver
# Make.fun Bounty: u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142
# Python 3.13, standard library only, no network
# Reads from /input/<id>.in, writes to /output/<id>.out

import sys


def minimum_vertex_cover(n, edges):
    """Find the minimum vertex cover size for an undirected graph using exact branch-and-bound algorithm."""
    if not edges:
        return 0

    best = n  # Upper bound: all vertices

    def recurse(remaining_edges, current_size):
        nonlocal best

        # Pruning: if current size already >= best found, stop
        if current_size >= best:
            return

        # If no remaining edges, we have a valid cover
        if not remaining_edges:
            best = min(best, current_size)
            return

        # Pick the first edge
        u, v = remaining_edges[0]

        # Branch 1: include u in the cover
        # Remove all edges incident to u
        new_edges1 = [(a, b) for a, b in remaining_edges[1:] if a != u and b != u]
        recurse(new_edges1, current_size + 1)

        # Branch 2: include v in the cover
        # Remove all edges incident to v
        new_edges2 = [(a, b) for a, b in remaining_edges[1:] if a != v and b != v]
        recurse(new_edges2, current_size + 1)

    # Normalize edges and sort for deterministic behavior
    normalized = sorted([(min(a, b), max(a, b)) for a, b in edges])
    recurse(normalized, 0)

    return best


def solve(data):
    """Main solve function. Reads graph data and outputs minimum vertex cover sizes."""
    tokens = data.split()
    idx = 0

    try:
        T = int(tokens[idx])
        idx += 1
    except (IndexError, ValueError):
        return ""

    output_lines = []

    for _ in range(T):
        try:
            N = int(tokens[idx])
            M = int(tokens[idx + 1])
            idx += 2
        except (IndexError, ValueError):
            break

        edges = []
        for _ in range(M):
            try:
                u = int(tokens[idx])
                v = int(tokens[idx + 1])
                edges.append((u, v))
                idx += 2
            except (IndexError, ValueError):
                break

        # Compute minimum vertex cover size
        mc_size = minimum_vertex_cover(N, edges)
        output_lines.append(str(mc_size))

    return '\n'.join(output_lines)


if __name__ == '__main__':
    # Read all input from stdin
    data = sys.stdin.read()
    result = solve(data)
    if result:
        print(result, end='')
    # Write to /output directory
    import os
    output_dir = '/output'
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, 'vertex_cover.out'), 'w') as f:
        f.write(result if result else '')