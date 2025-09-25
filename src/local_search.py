"""
Local search algorithms: Hill Climbing with Random Restarts
"""

import random
import math

def hill_climbing_search(environment, start, goal, max_restarts=10, max_steps=100):
    """
    Hill Climbing with Random Restarts
    Returns: best_path, best_cost, total_nodes_expanded
    """
    if start == goal:
        return [start], 0, 0
        
    best_path = None
    best_cost = float('inf')
    total_nodes = 0
    
    for restart in range(max_restarts):
        current_pos = start
        current_path = [start]
        current_cost = 0
        steps = 0
        
        while current_pos != goal and steps < max_steps:
            total_nodes += 1
            steps += 1
            
            x, y = current_pos
            neighbors = environment.get_neighbors(x, y, steps)
            
            if not neighbors:
                break  # No valid moves
                
            # Evaluate neighbors using cost + heuristic
            evaluated_neighbors = []
            for (neighbor_pos, move_cost) in neighbors:
                h_value = abs(neighbor_pos[0] - goal[0]) + abs(neighbor_pos[1] - goal[1])
                total_cost_estimate = current_cost + move_cost + h_value
                evaluated_neighbors.append((neighbor_pos, move_cost, total_cost_estimate))
                
            # Sort by estimated total cost (lower is better)
            evaluated_neighbors.sort(key=lambda x: x[2])
            
            # 80% chance greedy, 20% chance random for exploration
            if random.random() < 0.8:
                next_pos, move_cost, _ = evaluated_neighbors[0]
            else:
                next_pos, move_cost, _ = random.choice(evaluated_neighbors[:3])
                
            current_path.append(next_pos)
            current_cost += move_cost
            current_pos = next_pos
            
            # Random restart if stuck
            if steps > max_steps // 2 and current_cost > best_cost * 2:
                break
                
        # Update best solution
        if current_pos == goal and current_cost < best_cost:
            best_path = current_path
            best_cost = current_cost
            
    return best_path, best_cost, total_nodes

def simulated_annealing_search(environment, start, goal, max_steps=200):
    """
    Simulated Annealing for path planning
    Returns: path, cost, nodes_expanded
    """
    if start == goal:
        return [start], 0, 0
        
    current_pos = start
    current_path = [start]
    current_cost = 0
    temperature = 1000.0
    cooling_rate = 0.95
    nodes_expanded = 0
    
    for step in range(max_steps):
        nodes_expanded += 1
        
        if current_pos == goal:
            break
            
        x, y = current_pos
        neighbors = environment.get_neighbors(x, y, step)
        
        if not neighbors:
            break
            
        # Evaluate all neighbors
        evaluated_neighbors = []
        for (neighbor_pos, move_cost) in neighbors:
            h_value = abs(neighbor_pos[0] - goal[0]) + abs(neighbor_pos[1] - goal[1])
            total_estimate = current_cost + move_cost + h_value
            evaluated_neighbors.append((neighbor_pos, move_cost, total_estimate))
            
        # Sort by estimated cost
        evaluated_neighbors.sort(key=lambda x: x[2])
        
        # Simulated annealing acceptance
        if random.random() < math.exp(-1/temperature) or temperature > 500:
            # High temperature: explore randomly
            next_pos, move_cost, _ = random.choice(evaluated_neighbors)
        else:
            # Low temperature: exploit best move
            next_pos, move_cost, _ = evaluated_neighbors[0]
            
        current_path.append(next_pos)
        current_cost += move_cost
        current_pos = next_pos
        temperature *= cooling_rate
        
    return current_path, current_cost, nodes_expanded

def run_hill_climbing(map_file, algorithm='hillclimb'):
    """Run local search on a map file"""
    from environment import load_map
    
    env = load_map(map_file)
    if env is None or env.start is None or env.goal is None:
        print("Error: Invalid map or missing start/goal positions")
        return
        
    algo_name = "Hill Climbing" if algorithm == 'hillclimb' else "Simulated Annealing"
    print(f"Running {algo_name} on {map_file}")
    print(f"Map size: {env.width}x{env.height}")
    print(f"Start: {env.start}, Goal: {env.goal}")
    print("-" * 40)
    
    if algorithm == 'hillclimb':
        path, cost, nodes = hill_climbing_search(env, env.start, env.goal)
    else:
        path, cost, nodes = simulated_annealing_search(env, env.start, env.goal)
    
    if path and path[-1] == env.goal:
        print(f"✓ Path found! Length: {len(path)} steps")
        print(f"Total cost: {cost}")
        print(f"Nodes expanded: {nodes}")
        print(f"Path: {' -> '.join(str(pos) for pos in path)}")
    else:
        print("✗ No valid path found!")
        if path:
            print(f"Reached: {path[-1]} (goal: {env.goal})")
        
    return path is not None and path[-1] == env.goal

if __name__ == "__main__":
    run_hill_climbing("maps/map_small.txt")