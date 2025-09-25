"""
Grid environment for autonomous delivery agent
Handles map loading, obstacles, terrain costs, and dynamic obstacles
"""

class Cell:
    """Represents a single cell in the grid"""
    def __init__(self, terrain_cost=1, is_obstacle=False):
        self.terrain_cost = terrain_cost
        self.is_obstacle = is_obstacle
        self.dynamic_obstacle = False

class GridEnvironment:
    """2D grid environment with terrain costs and obstacles"""
    
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [[Cell() for _ in range(width)] for _ in range(height)]
        self.dynamic_obstacles = []
        self.time_step = 0
        self.start = None
        self.goal = None
        
    def set_terrain_cost(self, x, y, cost):
        """Set movement cost for a cell"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x].terrain_cost = cost
            
    def set_obstacle(self, x, y, dynamic=False):
        """Place an obstacle at (x,y)"""
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x].is_obstacle = True
            self.grid[y][x].dynamic_obstacle = dynamic
            
    def add_dynamic_obstacle(self, path):
        """Add a dynamic obstacle that moves along a path"""
        obstacle = {
            'path': path,
            'current_index': 0
        }
        self.dynamic_obstacles.append(obstacle)
        
    def update_time(self):
        """Update time step for dynamic obstacles"""
        self.time_step += 1
        for obstacle in self.dynamic_obstacles:
            obstacle['current_index'] = (obstacle['current_index'] + 1) % len(obstacle['path'])
            
    def is_valid_position(self, x, y, time_offset=0):
        """Check if position is valid at current time + offset"""
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False
            
        # Check static obstacles
        if self.grid[y][x].is_obstacle and not self.grid[y][x].dynamic_obstacle:
            return False
            
        # Check dynamic obstacles
        for obstacle in self.dynamic_obstacles:
            check_time = (self.time_step + time_offset) % len(obstacle['path'])
            obstacle_pos = obstacle['path'][check_time]
            if (x, y) == obstacle_pos:
                return False
                
        return True
        
    def get_movement_cost(self, x, y):
        """Get cost to move to a cell"""
        return self.grid[y][x].terrain_cost
        
    def get_neighbors(self, x, y, time_offset=0):
        """Get valid neighboring positions (4-connected)"""
        neighbors = []
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # Up, Right, Down, Left
        
        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if self.is_valid_position(nx, ny, time_offset):
                cost = self.get_movement_cost(nx, ny)
                neighbors.append(((nx, ny), cost))
                
        return neighbors

def load_map(filename):
    """Load map from text file"""
    try:
        with open(filename, 'r') as f:
            lines = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        
        if not lines:
            raise ValueError("Map file is empty")
            
        # Read dimensions (first line)
        width, height = map(int, lines[0].split())
        env = GridEnvironment(width, height)
        
        # Read grid data
        grid_lines = lines[1:1+height]
        for y, line in enumerate(grid_lines):
            values = line.split()
            for x, value in enumerate(values):
                if x >= width:
                    continue
                if value == 'X':
                    env.set_obstacle(x, y)
                else:
                    try:
                        cost = int(value)
                        env.set_terrain_cost(x, y, cost)
                    except ValueError:
                        env.set_terrain_cost(x, y, 1)  # Default cost
                        
        # Read special positions (start, goal, obstacles)
        for line in lines[1+height:]:
            if line.startswith('S:'):
                env.start = tuple(map(int, line.split()[1:]))
            elif line.startswith('G:'):
                env.goal = tuple(map(int, line.split()[1:]))
            elif line.startswith('O:'):
                coords = list(map(int, line.split()[1:]))
                for i in range(0, len(coords), 2):
                    env.set_obstacle(coords[i], coords[i+1])
            elif line.startswith('D:'):
                coords = list(map(int, line.split()[1:]))
                path = [(coords[i], coords[i+1]) for i in range(0, len(coords), 2)]
                env.add_dynamic_obstacle(path)
                
        return env
        
    except Exception as e:
        print(f"Error loading map {filename}: {e}")
        return None