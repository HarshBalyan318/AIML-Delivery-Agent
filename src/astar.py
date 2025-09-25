"""
A* Search algorithm with admissible heuristics
"""

import math
from queue import PriorityQueue

def manhattan_distance(pos1, pos2):
    """Manhattan distance heuristic"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def euclidean_distance(pos1, pos2):
    """Euclidean distance heuristic"""
    return math.sqrt((pos1[0] - pos2[0])**2 + (pos1[1] - pos2[1])**2)

def a_star_search(environment, start, goal, heuristic='manhattan'):
    """
    A* Search algorithm
    Returns: path, total_cost, nodes_expanded
    """
    if start == goal:
        return [start], 0, 0
        
    if heuristic == 'manhattan':
        h_func = manhattan_distance
    else:
        h_func = euclidean_distance
        
    open_set = PriorityQueue()
    open_set.put((0, 0, start, [start]))  # (f_score, g_score, position, path)
    
    g_scores = {start: 0}
    nodes_expanded = 0
    
    while not open_set.empty():
        f_score, g_score, current_pos, path = open_set.get()
        nodes_expanded += 1
        
        if current_pos == goal:
            return path, g_score, nodes_expanded
            
        x, y = current_pos
        neighbors = environment.get_neighbors(x, y)
        
        for (neighbor_pos, move_cost) in neighbors:
            new_g = g_score + move_cost
            
            # If we found a better path to this neighbor
            if neighbor_pos not in g_scores or new_g < g_scores[neighbor_pos]:
                g_scores[neighbor_pos] = new_g
                h_score = h_func(neighbor_pos, goal)
                f_score = new_g + h_score
                new_path = path + [neighbor_pos]
                open_set.put((f_score, new_g, neighbor_pos, new_path))
                
    return None, float('inf'), nodes_expanded

def run_astar(map_file, heuristic='manhattan'):
    """Run A* on a map file and print results"""
    from environment import load_map
    
    env = load_map(map_file)
    if env is None or env.start is None or env.goal is None:
        print("Error: Invalid map or missing start/goal positions")
        return
        
    print(f"Running A* ({heuristic}) on {map_file}")
    print(f"Map size: {env.width}x{env.height}")
    print(f"Start: {env.start}, Goal: {env.goal}")
    print("-" * 40)
    
    path, cost, nodes = a_star_search(env, env.start, env.goal, heuristic)
    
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
    run_astar("maps/map_small.txt")