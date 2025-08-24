#!/usr/bin/env python3
"""
Pathfinding Algorithm Visualizer
Created with Python and Pygame

Features:
- A* Algorithm with Manhattan Distance Heuristic
- Dijkstra's Algorithm
- Breadth-First Search (BFS)
- Interactive grid with real-time visualization
- Performance metrics (path length, nodes explored, execution time)
- Random maze generation
- Multiple interaction modes

Controls:
- 1: Set Start Point
- 2: Set End Point
- 3: Draw Walls
- 4: Erase Mode
- A: A* Algorithm
- D: Dijkstra's Algorithm
- B: BFS Algorithm
- SPACE: Run Algorithm
- C: Clear Path
- R: Generate Random Maze
- Left Click: Place/Draw
- Right Click: Erase

Author: Based on user requirements for pathfinding visualization
"""

import pygame
import heapq
import math
from collections import deque
from enum import Enum
import random
import time

# Initialize Pygame
pygame.init()

# Color definitions
class Colors:
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    RED = (255, 0, 0)
    GREEN = (0, 255, 0)
    BLUE = (0, 0, 255)
    YELLOW = (255, 255, 0)
    ORANGE = (255, 165, 0)
    PURPLE = (128, 0, 128)
    CYAN = (0, 255, 255)
    GRAY = (128, 128, 128)
    LIGHT_BLUE = (173, 216, 230)
    DARK_GREEN = (0, 100, 0)
    LIGHT_GRAY = (211, 211, 211)

# Node states
class NodeState(Enum):
    EMPTY = 0
    WALL = 1
    START = 2
    END = 3
    OPEN = 4
    CLOSED = 5
    PATH = 6

# Node class for pathfinding
class Node:
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.x = col * 25  # Grid cell size
        self.y = row * 25
        self.state = NodeState.EMPTY
        self.neighbors = []

        # Pathfinding attributes
        self.g_cost = float('inf')
        self.h_cost = 0
        self.f_cost = float('inf')
        self.parent = None
        self.distance = float('inf')  # For Dijkstra

    def reset_pathfinding_data(self):
        """Reset node data for new pathfinding operation"""
        self.g_cost = float('inf')
        self.h_cost = 0
        self.f_cost = float('inf')
        self.parent = None
        self.distance = float('inf')
        if self.state in [NodeState.OPEN, NodeState.CLOSED, NodeState.PATH]:
            self.state = NodeState.EMPTY

    def get_color(self):
        """Return color based on node state"""
        color_map = {
            NodeState.EMPTY: Colors.WHITE,
            NodeState.WALL: Colors.BLACK,
            NodeState.START: Colors.GREEN,
            NodeState.END: Colors.RED,
            NodeState.OPEN: Colors.LIGHT_BLUE,
            NodeState.CLOSED: Colors.ORANGE,
            NodeState.PATH: Colors.PURPLE
        }
        return color_map.get(self.state, Colors.WHITE)

    def draw(self, screen):
        """Draw the node on screen"""
        pygame.draw.rect(screen, self.get_color(), (self.x, self.y, 25, 25))
        pygame.draw.rect(screen, Colors.BLACK, (self.x, self.y, 25, 25), 1)

    def __lt__(self, other):
        # For priority queue comparison in A*
        return self.f_cost < other.f_cost

class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.grid = []
        self.start_node = None
        self.end_node = None

        # Create grid
        for i in range(rows):
            row = []
            for j in range(cols):
                node = Node(i, j)
                row.append(node)
            self.grid.append(row)

        # Update neighbors for all nodes
        self.update_neighbors()

    def update_neighbors(self):
        """Update neighbors for all nodes"""
        for row in self.grid:
            for node in row:
                node.neighbors = []

                # Check all 4 directions (up, down, left, right)
                directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

                for dr, dc in directions:
                    new_row = node.row + dr
                    new_col = node.col + dc

                    if (0 <= new_row < self.rows and 0 <= new_col < self.cols):
                        neighbor = self.grid[new_row][new_col]
                        if neighbor.state != NodeState.WALL:
                            node.neighbors.append(neighbor)

    def reset_pathfinding(self):
        """Reset all pathfinding data"""
        for row in self.grid:
            for node in row:
                node.reset_pathfinding_data()

    def get_node(self, row, col):
        """Get node at specific position"""
        if 0 <= row < self.rows and 0 <= col < self.cols:
            return self.grid[row][col]
        return None

    def set_start(self, row, col):
        """Set start node"""
        if self.start_node:
            self.start_node.state = NodeState.EMPTY

        node = self.get_node(row, col)
        if node:
            node.state = NodeState.START
            self.start_node = node

    def set_end(self, row, col):
        """Set end node"""
        if self.end_node:
            self.end_node.state = NodeState.EMPTY

        node = self.get_node(row, col)
        if node:
            node.state = NodeState.END
            self.end_node = node

    def set_wall(self, row, col):
        """Set wall at position"""
        node = self.get_node(row, col)
        if node and node.state == NodeState.EMPTY:
            node.state = NodeState.WALL
            self.update_neighbors()

    def clear_node(self, row, col):
        """Clear node at position"""
        node = self.get_node(row, col)
        if node and node.state == NodeState.WALL:
            node.state = NodeState.EMPTY
            self.update_neighbors()

# Heuristic function for A*
def heuristic(node1, node2):
    """Manhattan distance heuristic"""
    return abs(node1.row - node2.row) + abs(node1.col - node2.col)

class PathfindingAlgorithms:

    @staticmethod
    def reconstruct_path(end_node):
        """Reconstruct path from end to start"""
        path = []
        current = end_node
        while current.parent:
            path.append(current)
            current = current.parent
        return path[::-1]  # Reverse to get start to end

    @staticmethod
    def a_star(grid, start, end, visualize_callback=None):
        """A* pathfinding algorithm"""
        if not start or not end:
            return None, []

        # Reset all nodes
        grid.reset_pathfinding()

        # Initialize start node
        start.g_cost = 0
        start.h_cost = heuristic(start, end)
        start.f_cost = start.g_cost + start.h_cost

        open_set = [start]
        visited = set()

        while open_set:
            # Get node with lowest f_cost
            open_set.sort(key=lambda x: x.f_cost)
            current = open_set.pop(0)

            if current == end:
                path = PathfindingAlgorithms.reconstruct_path(end)
                return path, list(visited)

            visited.add(current)
            current.state = NodeState.CLOSED

            # Visualize current step
            if visualize_callback:
                visualize_callback()
                pygame.time.wait(50)  # Delay for visualization

            for neighbor in current.neighbors:
                if neighbor in visited or neighbor.state == NodeState.WALL:
                    continue

                tentative_g = current.g_cost + 1

                if tentative_g < neighbor.g_cost:
                    neighbor.parent = current
                    neighbor.g_cost = tentative_g
                    neighbor.h_cost = heuristic(neighbor, end)
                    neighbor.f_cost = neighbor.g_cost + neighbor.h_cost

                    if neighbor not in open_set:
                        open_set.append(neighbor)
                        if neighbor.state != NodeState.END:
                            neighbor.state = NodeState.OPEN

        return None, list(visited)

    @staticmethod
    def dijkstra(grid, start, end, visualize_callback=None):
        """Dijkstra's pathfinding algorithm"""
        if not start or not end:
            return None, []

        # Reset all nodes
        grid.reset_pathfinding()

        # Initialize
        start.distance = 0
        priority_queue = [(0, start)]
        visited = set()

        while priority_queue:
            current_distance, current = heapq.heappop(priority_queue)

            if current in visited:
                continue

            visited.add(current)
            current.state = NodeState.CLOSED

            if current == end:
                path = PathfindingAlgorithms.reconstruct_path(end)
                return path, list(visited)

            # Visualize current step
            if visualize_callback:
                visualize_callback()
                pygame.time.wait(50)

            for neighbor in current.neighbors:
                if neighbor in visited or neighbor.state == NodeState.WALL:
                    continue

                distance = current.distance + 1

                if distance < neighbor.distance:
                    neighbor.distance = distance
                    neighbor.parent = current
                    heapq.heappush(priority_queue, (distance, neighbor))
                    if neighbor.state != NodeState.END:
                        neighbor.state = NodeState.OPEN

        return None, list(visited)

    @staticmethod
    def bfs(grid, start, end, visualize_callback=None):
        """Breadth-First Search algorithm"""
        if not start or not end:
            return None, []

        # Reset all nodes
        grid.reset_pathfinding()

        queue = deque([start])
        visited = set([start])

        while queue:
            current = queue.popleft()

            if current == end:
                path = PathfindingAlgorithms.reconstruct_path(end)
                return path, list(visited)

            current.state = NodeState.CLOSED

            # Visualize current step
            if visualize_callback:
                visualize_callback()
                pygame.time.wait(50)

            for neighbor in current.neighbors:
                if neighbor not in visited and neighbor.state != NodeState.WALL:
                    neighbor.parent = current
                    visited.add(neighbor)
                    queue.append(neighbor)
                    if neighbor.state != NodeState.END:
                        neighbor.state = NodeState.OPEN

        return None, list(visited)

class PathfindingVisualizer:
    def __init__(self, width=1000, height=600):
        self.width = width
        self.height = height
        self.grid_width = 800
        self.grid_height = 600
        self.cell_size = 25

        # Calculate grid dimensions
        self.rows = self.grid_height // self.cell_size
        self.cols = self.grid_width // self.cell_size

        # Initialize Pygame
        self.screen = pygame.display.set_mode((self.width, self.height))
        pygame.display.set_caption("Pathfinding Algorithm Visualizer")
        self.clock = pygame.time.Clock()

        # Create grid
        self.grid = Grid(self.rows, self.cols)

        # UI state
        self.mode = 'start'  # 'start', 'end', 'wall', 'erase'
        self.algorithm = 'astar'  # 'astar', 'dijkstra', 'bfs'
        self.running = True
        self.visualizing = False

        # Fonts
        self.font = pygame.font.Font(None, 24)
        self.title_font = pygame.font.Font(None, 32)

        # Stats
        self.path_length = 0
        self.nodes_explored = 0
        self.algorithm_time = 0

    def handle_events(self):
        """Handle all events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE and not self.visualizing:
                    self.run_algorithm()
                elif event.key == pygame.K_c:
                    self.clear_grid()
                elif event.key == pygame.K_r:
                    self.generate_random_maze()
                elif event.key == pygame.K_1:
                    self.mode = 'start'
                elif event.key == pygame.K_2:
                    self.mode = 'end'
                elif event.key == pygame.K_3:
                    self.mode = 'wall'
                elif event.key == pygame.K_4:
                    self.mode = 'erase'
                elif event.key == pygame.K_a:
                    self.algorithm = 'astar'
                elif event.key == pygame.K_d:
                    self.algorithm = 'dijkstra'
                elif event.key == pygame.K_b:
                    self.algorithm = 'bfs'

            elif event.type == pygame.MOUSEBUTTONDOWN:
                if not self.visualizing:
                    self.handle_mouse_click(event.pos, event.button)

    def handle_mouse_click(self, pos, button):
        """Handle mouse clicks on grid"""
        x, y = pos
        if x >= self.grid_width or y >= self.grid_height:
            return

        col = x // self.cell_size
        row = y // self.cell_size

        if button == 1:  # Left click
            if self.mode == 'start':
                self.grid.set_start(row, col)
            elif self.mode == 'end':
                self.grid.set_end(row, col)
            elif self.mode == 'wall':
                self.grid.set_wall(row, col)
            elif self.mode == 'erase':
                self.grid.clear_node(row, col)
        elif button == 3:  # Right click - erase
            self.grid.clear_node(row, col)

    def run_algorithm(self):
        """Run the selected pathfinding algorithm"""
        if not self.grid.start_node or not self.grid.end_node:
            print("Please set both start and end points!")
            return

        self.visualizing = True
        start_time = time.time()

        # Clear previous path
        self.grid.reset_pathfinding()

        def visualize_step():
            self.draw()
            pygame.display.flip()

        # Run selected algorithm
        if self.algorithm == 'astar':
            path, visited = PathfindingAlgorithms.a_star(
                self.grid, self.grid.start_node, self.grid.end_node, visualize_step
            )
        elif self.algorithm == 'dijkstra':
            path, visited = PathfindingAlgorithms.dijkstra(
                self.grid, self.grid.start_node, self.grid.end_node, visualize_step
            )
        elif self.algorithm == 'bfs':
            path, visited = PathfindingAlgorithms.bfs(
                self.grid, self.grid.start_node, self.grid.end_node, visualize_step
            )

        end_time = time.time()
        self.algorithm_time = (end_time - start_time) * 1000  # Convert to milliseconds

        # Update stats
        self.nodes_explored = len(visited)

        # Draw path if found
        if path:
            self.path_length = len(path)
            for node in path:
                if node.state not in [NodeState.START, NodeState.END]:
                    node.state = NodeState.PATH
                pygame.time.wait(30)
                self.draw()
                pygame.display.flip()
        else:
            self.path_length = 0
            print("No path found!")

        self.visualizing = False

    def clear_grid(self):
        """Clear the entire grid"""
        if not self.visualizing:
            for row in self.grid.grid:
                for node in row:
                    if node.state not in [NodeState.START, NodeState.END]:
                        node.state = NodeState.EMPTY
                    node.reset_pathfinding_data()
            self.grid.update_neighbors()

    def generate_random_maze(self):
        """Generate a random maze"""
        if not self.visualizing:
            self.clear_grid()
            for row in self.grid.grid:
                for node in row:
                    if node.state == NodeState.EMPTY and random.random() < 0.3:
                        node.state = NodeState.WALL
            self.grid.update_neighbors()

    def draw_grid(self):
        """Draw the grid"""
        for row in self.grid.grid:
            for node in row:
                node.draw(self.screen)

    def draw_ui(self):
        """Draw the user interface"""
        # UI background
        ui_rect = pygame.Rect(self.grid_width, 0, self.width - self.grid_width, self.height)
        pygame.draw.rect(self.screen, Colors.LIGHT_GRAY, ui_rect)

        # Title
        title = self.title_font.render("Pathfinding Visualizer", True, Colors.BLACK)
        self.screen.blit(title, (self.grid_width + 10, 10))

        # Current algorithm
        algo_text = f"Algorithm: {self.algorithm.upper()}"
        algo_surface = self.font.render(algo_text, True, Colors.BLACK)
        self.screen.blit(algo_surface, (self.grid_width + 10, 50))

        # Current mode
        mode_text = f"Mode: {self.mode.upper()}"
        mode_surface = self.font.render(mode_text, True, Colors.BLACK)
        self.screen.blit(mode_surface, (self.grid_width + 10, 75))

        # Controls
        controls = [
            "CONTROLS:",
            "1 - Set Start Point",
            "2 - Set End Point", 
            "3 - Draw Walls",
            "4 - Erase Mode",
            "",
            "ALGORITHMS:",
            "A - A* Algorithm",
            "D - Dijkstra's",
            "B - BFS",
            "",
            "ACTIONS:",
            "SPACE - Run Algorithm",
            "C - Clear Path",
            "R - Random Maze",
            "",
            "STATS:",
            f"Path Length: {self.path_length}",
            f"Nodes Explored: {self.nodes_explored}",
            f"Time: {self.algorithm_time:.1f}ms"
        ]

        y_offset = 110
        for control in controls:
            if control == "CONTROLS:" or control == "ALGORITHMS:" or control == "ACTIONS:" or control == "STATS:":
                surface = self.font.render(control, True, Colors.DARK_GREEN)
            else:
                surface = self.font.render(control, True, Colors.BLACK)
            self.screen.blit(surface, (self.grid_width + 10, y_offset))
            y_offset += 25

        # Legend
        legend_y = 450
        legend_items = [
            ("START", Colors.GREEN),
            ("END", Colors.RED),
            ("WALL", Colors.BLACK),
            ("OPEN", Colors.LIGHT_BLUE),
            ("CLOSED", Colors.ORANGE),
            ("PATH", Colors.PURPLE)
        ]

        legend_title = self.font.render("LEGEND:", True, Colors.DARK_GREEN)
        self.screen.blit(legend_title, (self.grid_width + 10, legend_y))
        legend_y += 25

        for label, color in legend_items:
            # Color box
            pygame.draw.rect(self.screen, color, 
                           (self.grid_width + 10, legend_y, 15, 15))
            pygame.draw.rect(self.screen, Colors.BLACK, 
                           (self.grid_width + 10, legend_y, 15, 15), 1)

            # Label
            text = self.font.render(label, True, Colors.BLACK)
            self.screen.blit(text, (self.grid_width + 35, legend_y))
            legend_y += 20

    def draw(self):
        """Draw everything"""
        self.screen.fill(Colors.WHITE)
        self.draw_grid()
        self.draw_ui()

    def run(self):
        """Main game loop"""
        while self.running:
            self.handle_events()
            self.draw()
            pygame.display.flip()
            self.clock.tick(60)

        pygame.quit()

def main():
    """Main function to run the pathfinding visualizer"""
    visualizer = PathfindingVisualizer()
    visualizer.run()

if __name__ == "__main__":
    main()
