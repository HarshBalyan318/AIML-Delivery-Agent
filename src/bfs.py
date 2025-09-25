"""
Breadth-First Search algorithm for path planning
"""

from collections import deque

def bfs_search(environment, start, goal):
    """
    Breadth-First Search algorithm
    Returns: path, total_cost, nodes_expanded
    """
    if start == goal:
        return [start], 0, 0
        
    queue = deque([(start, [start], 0)])  # (position, path, cost)
    visited = set([start])
    nodes_expanded = 0
    
    while queue:
        current_pos, path, cost = queue.popleft()
        nodes_expanded += 1
        
        if current_pos == goal:
            return path, cost, nodes_expanded
            
        x, y = current_pos
        neighbors = environment.get_neighbors(x, y)
        
        for (neighbor_pos, move_cost) in neighbors:
            if neighbor_pos not in visited:
                visited.add(neighbor_pos)
                new_path = path + [neighbor_pos]
                new_cost = cost + move_cost
                queue.append((neighbor_pos, new_path, new_cost))
                
    return None, float('inf'), nodes_expanded

def run_bfs(map_file):
    """Run BFS on a map file and print results"""
    from environment import load_map
    
    env = load_map(map_file)
    if env is None or env.start is None or env.goal is None:
        print("Error: Invalid map or missing start/goal positions")
        return
        
    print(f"Running BFS on {map_file}")
    print(f"Map size: {env.width}x{env.height}")
    print(f"Start: {env.start}, Goal: {env.goal}")
    print("-" * 40)
    
    path, cost, nodes = bfs_search(env, env.start, env.goal)
    
    if path:
        print(f"✓ Path found! Length: {len(path)} steps")
        print(f"Total cost: {cost}")
        print(f"Nodes expanded: {nodes}")
        print(f"Path: {' -> '.join(str(pos) for pos in path)}")
    else:
        print("✗ No path found!")
        
    return path is not None

if __name__ == "__main__":
    # Test with a sample map
    run_bfs("maps/map_small.txt")