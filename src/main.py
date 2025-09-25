"""
Main CLI interface for Autonomous Delivery Agent
"""

import argparse
import time
import sys
import os

# Add parent directory to path to import modules
sys.path.append(os.path.dirname(__file__))

from environment import load_map
from bfs import bfs_search
from astar import a_star_search
from local_search import hill_climbing_search, simulated_annealing_search

def run_algorithm(env, algorithm, heuristic='manhattan'):
    """Run specified algorithm and return results"""
    start_time = time.time()
    
    if algorithm == 'bfs':
        path, cost, nodes = bfs_search(env, env.start, env.goal)
    elif algorithm == 'astar':
        path, cost, nodes = a_star_search(env, env.start, env.goal, heuristic)
    elif algorithm == 'hillclimb':
        path, cost, nodes = hill_climbing_search(env, env.start, env.goal)
    elif algorithm == 'annealing':
        path, cost, nodes = simulated_annealing_search(env, env.start, env.goal)
    else:
        raise ValueError(f"Unknown algorithm: {algorithm}")
        
    execution_time = time.time() - start_time
    
    return {
        'path': path,
        'cost': cost,
        'nodes_expanded': nodes,
        'time': execution_time,
        'success': path is not None and (algorithm in ['hillclimb', 'annealing'] or path[-1] == env.goal)
    }

def demo_dynamic_replanning(env, algorithm, heuristic='manhattan'):
    """Demonstrate dynamic replanning with obstacle appearance"""
    print("\n" + "="*60)
    print("DYNAMIC REPLANNING DEMONSTRATION")
    print("="*60)
    
    # Initial plan
    print("1. Initial path planning...")
    result1 = run_algorithm(env, algorithm, heuristic)
    
    if not result1['success']:
        print("Initial planning failed. Cannot demonstrate replanning.")
        return
        
    print(f"Initial path: {len(result1['path'])} steps, cost: {result1['cost']}")
    
    # Simulate obstacle appearing on the path
    if len(result1['path']) > 2:
        obstacle_pos = result1['path'][2]  # Obstacle appears at 3rd position
        print(f"2. Obstacle appears at position {obstacle_pos}!")
        env.set_obstacle(obstacle_pos[0], obstacle_pos[1])
        
        # Replan
        print("3. Replanning with new obstacle...")
        result2 = run_algorithm(env, algorithm, heuristic)
        
        if result2['success']:
            print(f"Replanned path: {len(result2['path'])} steps, cost: {result2['cost']}")
            print("✓ Replanning successful!")
        else:
            print("✗ Replanning failed - no path found!")
            
        # Compare results
        print("\nComparison:")
        print(f"Initial cost: {result1['cost']}, Replanned cost: {result2['cost']}")
        print(f"Cost increase: {result2['cost'] - result1['cost']}")
    else:
        print("Path too short for dynamic obstacle demonstration")

def main():
    parser = argparse.ArgumentParser(description='Autonomous Delivery Agent')
    parser.add_argument('--map', required=True, help='Path to map file')
    parser.add_argument('--algorithm', choices=['bfs', 'astar', 'hillclimb', 'annealing'],
                       default='astar', help='Path planning algorithm')
    parser.add_argument('--heuristic', choices=['manhattan', 'euclidean'],
                       default='manhattan', help='Heuristic for A*')
    parser.add_argument('--dynamic', action='store_true', 
                       help='Demonstrate dynamic replanning')
    parser.add_argument('--compare', action='store_true',
                       help='Compare all algorithms')
    
    args = parser.parse_args()
    
    # Load environment
    env = load_map(args.map)
    if env is None:
        print(f"Error: Could not load map {args.map}")
        return
        
    if env.start is None or env.goal is None:
        print("Error: Map must contain start (S:) and goal (G:) positions")
        return
        
    print("="*60)
    print("AUTONOMOUS DELIVERY AGENT")
    print("="*60)
    print(f"Map: {args.map} ({env.width}x{env.height})")
    print(f"Start: {env.start}, Goal: {env.goal}")
    print(f"Algorithm: {args.algorithm}")
    if args.algorithm == 'astar':
        print(f"Heuristic: {args.heuristic}")
    print("-" * 60)
    
    if args.compare:
        # Compare all algorithms
        algorithms = [
            ('BFS', 'bfs', 'manhattan'),
            ('A* Manhattan', 'astar', 'manhattan'),
            ('A* Euclidean', 'astar', 'euclidean'),
            ('Hill Climbing', 'hillclimb', 'manhattan'),
            ('Simulated Annealing', 'annealing', 'manhattan')
        ]
        
        print("COMPARING ALL ALGORITHMS")
        print("-" * 60)
        
        results = []
        for name, algo, heur in algorithms:
            if algo == 'astar':
                result = run_algorithm(env, algo, heur)
            else:
                result = run_algorithm(env, algo, 'manhattan')
                
            results.append((name, result))
            
        print("\nRESULTS SUMMARY:")
        print("-" * 60)
        print(f"{'Algorithm':<20} {'Success':<8} {'Cost':<8} {'Nodes':<8} {'Time (s)':<10}")
        print("-" * 60)
        
        for name, result in results:
            success = "✓" if result['success'] else "✗"
            cost = result['cost'] if result['success'] else "N/A"
            nodes = result['nodes_expanded']
            time_taken = f"{result['time']:.4f}"
            print(f"{name:<20} {success:<8} {cost:<8} {nodes:<8} {time_taken:<10}")
            
    else:
        # Run single algorithm
        result = run_algorithm(env, args.algorithm, args.heuristic)
        
        if result['success']:
            print(f"✓ PATH FOUND!")
            print(f"Path length: {len(result['path'])} steps")
            print(f"Total cost: {result['cost']}")
            print(f"Nodes expanded: {result['nodes_expanded']}")
            print(f"Execution time: {result['time']:.4f} seconds")
            print(f"Path: {' -> '.join(str(pos) for pos in result['path'])}")
        else:
            print("✗ NO PATH FOUND!")
            
        # Demo dynamic replanning if requested
        if args.dynamic:
            demo_dynamic_replanning(env, args.algorithm, args.heuristic)

if __name__ == "__main__":
    main()