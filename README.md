# Autonomous Delivery Agent 🤖

An intelligent agent that navigates a 2D grid city to deliver packages using various AI search algorithms. This project implements path planning with static and dynamic obstacles, terrain cost modeling, and real-time replanning capabilities.

## 🚀 Features

- **Multiple Search Algorithms**: BFS, A* (Manhattan & Euclidean heuristics), Hill Climbing, Simulated Annealing
- **Dynamic Environment**: Handles both static and moving obstacles
- **Terrain Cost Modeling**: Different movement costs (1-8) for various terrains
- **Real-time Replanning**: Dynamic obstacle avoidance with path replanning
- **Comprehensive Testing**: 4 different map configurations with varying complexity

## 📁 Project Structure

AIML-Delivery-Agent/
├── src/ # Source code
│ ├── environment.py # Grid environment modeling
│ ├── bfs.py # Breadth-First Search algorithm
│ ├── astar.py # A* Search algorithm with heuristics
│ ├── local_search.py # Hill Climbing & Simulated Annealing
│ └── main.py # CLI interface and comparison tool
├── maps/ # Test maps
│ ├── map_small.txt # 5×5 grid - basic navigation
│ ├── map_medium.txt # 7×7 grid - moderate complexity
│ ├── map_large.txt # 10×10 grid - complex environment
│ └── map_dynamic.txt # 6×6 grid - dynamic obstacles
├── requirements.md # Setup and installation instructions
└── README.md # This file


## ⚡ Quick Start

### Prerequisites
- Python 3.6 or higher
- No external dependencies required

### Basic Usage
```bash
# Run with default A* algorithm on small map
python src/main.py --map maps/map_small.txt

# Compare all algorithms on medium map
python src/main.py --map maps/map_medium.txt --compare

# Demo dynamic replanning with obstacles
python src/main.py --map maps/map_dynamic.txt --algorithm astar --dynamic


🧩 Algorithms Implemented
Algorithm	Type	Completeness	Optimality	Best For
BFS	Uninformed	✅ Yes	✅ Uniform costs	Small maps
A*	Informed	✅ Yes	✅ With admissible heuristics	All maps
Hill Climbing	Local Search	❌ No	❌ No	Dynamic environments
Simulated Annealing	Local Search	❌ No	❌ No	Real-time plan


🎯 Usage Examples
Basic Path Planning
bash
# BFS on small map
python src/main.py --map maps/map_small.txt --algorithm bfs

# A* with Euclidean heuristic
python src/main.py --map maps/map_medium.txt --algorithm astar --heuristic euclidean

# Hill Climbing on large map
python src/main.py --map maps/map_large.txt --algorithm hillclimb

Algorithm Comparison
bash
# Compare all algorithms on medium map
python src/main.py --map maps/map_medium.txt --compare
Dynamic Obstacle Demo
bash
# Show dynamic replanning capability
python src/main.py --map maps/map_dynamic.txt --algorithm astar --dynamic


📊 Map Specifications
Map File Format

width height
terrain_grid (X for obstacles, numbers for costs)
S: start_x start_y
G: goal_x goal_y
O: obstacle_x obstacle_y (multiple)
D: dynamic_obstacle_path (sequence)

Available Maps
map_small.txt: 5×5 grid with basic obstacles

map_medium.txt: 7×7 grid with varied terrain costs

map_large.txt: 10×10 complex environment

map_dynamic.txt: 6×6 grid with moving obstacles

🔧 Project Details
Environment Modeling
Grid-based: 2D grid with cell-based movement

Movement: 4-connected (up, down, left, right)

Costs: Integer movement costs ≥ 1

Obstacles: Static (permanent) and Dynamic (moving)

Key Features Demonstrated
Path Planning: Multiple algorithm implementations

Cost Optimization: Terrain-aware path finding

Dynamic Replanning: Real-time obstacle avoidance

Performance Analysis: Algorithm comparison metrics

📈 Performance Metrics
The project evaluates algorithms based on:

Path Cost: Total movement cost of solution

Nodes Expanded: Computational efficiency

Execution Time: Planning speed

Success Rate: Path finding reliability

👨‍💻 Development
Running Tests

# Test individual algorithms
python src/bfs.py
python src/astar.py
python src/local_search.py

# Test complete system
python src/main.py --map maps/map_small.txt


Adding New Maps
Create new .txt files in the maps/ directory following the established format.

🤝 Contributing
This project was developed as part of CSA2001 - Fundamentals of AI and ML course requirements. The codebase is designed for educational purposes and algorithm demonstration.

📄 License
Academic project developed for educational purposes. Part of the AI/ML curriculum requirements.

Developer: Harsh Balyan
Course: CSA2001 - Fundamentals of AI and ML
Repository: https://github.com/HarshBalyan318/AIML-Delivery-Agent


## **How to Add This README to Your Project:**

### **Option 1: Create in VS Code**
```powershell
# Create README.md file
@"
[PASTE THE ENTIRE CONTENT ABOVE HERE]
"@ | Out-File -FilePath "README.md" -Encoding UTF8