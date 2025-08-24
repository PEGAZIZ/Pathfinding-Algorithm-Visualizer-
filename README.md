# Pathfinding-Algorithm-Visualizer-
Pathfinding Algorithm Visualizer: Developed an interactive Python-based tool to visualize pathfinding algorithms, including A*, BFS, and Dijkstra. Implemented a dynamic GUI using Pygame, featuring real-time animations and performance metrics (nodes explored, time taken).

# Pathfinding Algorithm Visualizer - User Guide

## Overview

This Python application provides an interactive visualization of three popular pathfinding algorithms: A*, Dijkstra's Algorithm, and Breadth-First Search (BFS). Built using Pygame, it offers a comprehensive learning tool for understanding how these algorithms work in practice.

## Features

### Implemented Algorithms

1. **A* Algorithm**
   - Uses Manhattan distance heuristic
   - Optimal pathfinding with informed search
   - Efficiently finds shortest path using f(n) = g(n) + h(n)

2. **Dijkstra's Algorithm**
   - Guaranteed shortest path algorithm
   - Explores nodes in order of distance from start
   - Works well for weighted graphs (uniform cost in this implementation)

3. **Breadth-First Search (BFS)**
   - Explores all nodes at current depth before moving deeper
   - Guarantees shortest path in unweighted graphs
   - Simple but thorough exploration

### Interactive Features

- **Real-time Visualization**: Watch algorithms explore the grid step-by-step
- **Interactive Grid**: Click to place start points, end points, and walls
- **Performance Metrics**: Track path length, nodes explored, and execution time
- **Random Maze Generation**: Generate random obstacles for testing
- **Multiple Interaction Modes**: Switch between placing different elements

## Installation Requirements

```bash
pip install pygame
```

## How to Run

```bash
python pathfinding_visualizer.py
```

## Controls

### Keyboard Controls

#### Mode Selection
- **1**: Set Start Point mode
- **2**: Set End Point mode  
- **3**: Draw Walls mode
- **4**: Erase mode

#### Algorithm Selection
- **A**: Select A* Algorithm
- **D**: Select Dijkstra's Algorithm
- **B**: Select BFS Algorithm

#### Actions
- **SPACE**: Run selected algorithm
- **C**: Clear paths and reset grid
- **R**: Generate random maze

### Mouse Controls

- **Left Click**: Place/draw based on current mode
- **Right Click**: Erase walls or clear nodes

## Usage Instructions

### Basic Setup

1. **Set Start Point**: Press '1' and click on grid to place green start point
2. **Set End Point**: Press '2' and click on grid to place red end point
3. **Draw Obstacles**: Press '3' and click/drag to draw black walls
4. **Select Algorithm**: Press 'A', 'D', or 'B' to choose algorithm
5. **Run Visualization**: Press SPACE to start pathfinding

### Understanding the Visualization

#### Color Legend
- **Green**: Start point
- **Red**: End point  
- **Black**: Walls/obstacles
- **Light Blue**: Open nodes (being considered)
- **Orange**: Closed nodes (already processed)
- **Purple**: Final path

#### Performance Metrics
- **Path Length**: Number of steps in shortest path
- **Nodes Explored**: Total nodes examined by algorithm
- **Execution Time**: Time taken to find path (milliseconds)

## Algorithm Comparison

### A* Algorithm
- **Best for**: Most scenarios requiring optimal paths
- **Advantages**: Fast, optimal, uses heuristic guidance
- **Characteristics**: Explores fewer nodes than Dijkstra by using heuristic

### Dijkstra's Algorithm  
- **Best for**: When all edge weights are important
- **Advantages**: Guarantees shortest path, works with weighted graphs
- **Characteristics**: More thorough exploration than A*

### Breadth-First Search
- **Best for**: Unweighted graphs, simple pathfinding
- **Advantages**: Simple implementation, guarantees shortest path in unweighted graphs
- **Characteristics**: Systematic level-by-level exploration

## Educational Value

This visualizer helps understand:

1. **Algorithm Behavior**: See how different algorithms explore the search space
2. **Efficiency Comparison**: Compare nodes explored and execution time
3. **Heuristic Impact**: Observe how A* heuristic guides search
4. **Obstacle Navigation**: Learn how algorithms handle blocked paths
5. **Path Optimality**: Verify that algorithms find shortest paths

## Technical Implementation

### Architecture
- **Object-Oriented Design**: Separate classes for Node, Grid, Algorithms, and Visualizer
- **State Management**: Clean separation of UI state and algorithm state
- **Event-Driven Interface**: Responsive keyboard and mouse controls

### Data Structures
- **Priority Queue**: Used in A* and Dijkstra for efficient node selection
- **Queue**: Used in BFS for breadth-first exploration
- **Grid Representation**: 2D array of Node objects with neighbor relationships

### Performance Optimizations
- **Neighbor Caching**: Pre-computed neighbor relationships
- **State Reset**: Efficient clearing of algorithm data
- **Visualization Delays**: Controlled timing for clear step visualization

## Extensions and Modifications

The code is designed to be easily extensible:

1. **Add New Algorithms**: Implement new pathfinding methods in PathfindingAlgorithms class
2. **Modify Heuristics**: Change heuristic function for A* (Euclidean, Chebyshev, etc.)
3. **Weighted Graphs**: Add edge weights for more complex scenarios
4. **Diagonal Movement**: Enable 8-directional movement
5. **Maze Generation**: Implement different maze generation algorithms

## Troubleshooting

### Common Issues

1. **No Path Found**: Ensure start and end points are accessible
2. **Slow Performance**: Reduce visualization delay in algorithm code
3. **Grid Size**: Modify cell_size variable to change grid resolution

### Performance Tips

- Use smaller grid sizes for faster visualization  
- Disable step-by-step visualization for speed testing
- Generate simpler mazes for algorithm comparison

## Learning Outcomes

After using this visualizer, you should understand:

- How pathfinding algorithms systematically explore search spaces
- The difference between informed (A*) and uninformed (BFS, Dijkstra) search
- The role of heuristics in guiding search efficiency
- How obstacles affect algorithm performance and path selection
- The trade-offs between different pathfinding approaches

## Credits

This pathfinding visualizer was created based on computer science pathfinding principles and implemented using Python and Pygame for educational purposes. The implementation includes optimizations for visualization and user interaction while maintaining algorithmic accuracy.
