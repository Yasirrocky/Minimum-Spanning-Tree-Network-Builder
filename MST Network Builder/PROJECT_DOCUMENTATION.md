# MST Network Builder Game - Complete Documentation

## Table of Contents
1. [Project Overview](#project-overview)
2. [Technologies Used](#technologies-used)
3. [Project Structure](#project-structure)
4. [Installation & Setup](#installation--setup)
5. [How to Run the Project](#how-to-run-the-project)
6. [How to Play the Game](#how-to-play-the-game)
7. [Algorithm Explanation](#algorithm-explanation)
8. [Technical Implementation](#technical-implementation)
9. [API Documentation](#api-documentation)
10. [Troubleshooting](#troubleshooting)

---

## 1. Project Overview

### What is this Project?

The **MST Network Builder Game** is an interactive web-based educational game that teaches players about **Kruskal's Algorithm** and **Minimum Spanning Trees (MST)** through hands-on gameplay.

### Game Objective

Players must connect all cities (nodes) with roads (edges) at the minimum total cost by building a Minimum Spanning Tree. The game validates the player's solution against the optimal MST calculated using Kruskal's Algorithm.

### Key Features

- **Fixed 10-Node Graph**: Exactly 10 cities with random placement
- **Smart Edge Generation**: Proximity-based connections minimize crossings
- **Minimum Distance Spacing**: Nodes maintain 120px minimum distance
- **Interactive SVG Canvas**: Click and select roads to build your network
- **Real-time Feedback**: See your total cost and selected roads update instantly
- **Algorithm Validation**: Backend validates your solution using Kruskal's Algorithm
- **Enhanced UI**: Premium title, badges, and modern glassmorphism design
- **Educational**: Learn graph theory, greedy algorithms, and data structures

---

## 2. Technologies Used

### Backend
- **Python 3.7+**: Core programming language
- **Flask**: Web framework for serving the application and API endpoints

### Frontend
- **HTML5**: Structure and markup
- **CSS3**: Premium styling with glassmorphism and animations
- **JavaScript (ES6+)**: Interactive game logic and DOM manipulation
- **SVG**: Scalable Vector Graphics for rendering the network graph

### Algorithms & Data Structures
- **Kruskal's Algorithm**: For finding Minimum Spanning Tree
- **Union-Find (Disjoint Set)**: For efficient cycle detection
- **Path Compression**: Optimization technique for Union-Find
- **Union by Rank**: Another optimization for Union-Find

---

## 3. Project Structure

```
MST Network Builder/
│
├── app.py                      # Flask server (169 lines)
│   ├── Serves static files and templates
│   ├── Dynamic graph generation with configurable nodes
│   ├── Provides /api/check-network endpoint
│   └── Handles CORS for development
│
├── kruskal.py                  # Algorithm implementation (218 lines)
│   ├── DisjointSet class (Union-Find)
│   ├── kruskal_mst() function
│   └── validate_player_network() function
│
├── generate_documentation.py   # Documentation generator
│
├── README.md                   # Project README
├── PROJECT_DOCUMENTATION.md    # Comprehensive documentation
│
├── static/                     # Static assets
│   ├── css/
│   │   └── styles.css          # Premium styling
│   └── js/
│       └── script.js           # Game logic
│
└── templates/                  # HTML templates
    └── index.html              # Main game interface
```

### File Descriptions

#### app.py
- Flask application entry point
- Serves the main HTML page
- Provides REST API endpoint for network validation
- CORS headers for development

#### kruskal.py
- **DisjointSet class**: Implements Union-Find data structure
  - `find()`: Find root parent with path compression
  - `union()`: Merge sets with union by rank
- **kruskal_mst()**: Calculates optimal MST
- **validate_player_network()**: Validates player's solution

#### static/js/script.js
- **Game Data**: NODES and EDGES constants
- **Game State**: selectedEdges, optimalEdges tracking
- **Rendering**: SVG rendering for nodes and edges
- **Game Logic**: Edge selection, cost calculation
- **API Integration**: Fetch calls to backend

#### templates/index.html
- Main game interface
- SVG canvas for graph visualization
- Control panel with buttons
- Results display area

---

## 4. Installation & Setup

### Prerequisites

Before you begin, ensure you have:
- **Python 3.7 or higher** installed
- **pip** (Python package installer)
- **Modern web browser** (Chrome, Firefox, Edge, Safari)

### Installation Steps

**Step 1: Navigate to Project Directory**
```bash
cd "c:\Users\User\Desktop\MST Network Builder"
```

**Step 2: Install Flask**
```bash
pip install flask
```

That's it! The project has minimal dependencies.

### Verification
To verify Flask is installed correctly:
```bash
python -c "import flask; print(flask.__version__)"
```

---

## 5. How to Run the Project

### Starting the Server

**Option 1: Simple Start**
```bash
python app.py
```

**Option 2: With Custom Port**
Edit `app.py` line 111 to change port:
```python
app.run(debug=True, host='localhost', port=5001)  # Change port here
```

### Accessing the Game

1. Start the server using the command above
2. Open your web browser
3. Navigate to: `http://localhost:5000`
4. The game interface should appear

### Stopping the Server

Press `Ctrl+C` in the terminal where the server is running.

### Server Output

When you start the server, you'll see:
```
============================================================
MST Network Building Game - Server Starting
============================================================

📍 Server will run at: http://localhost:5000

🎮 How to play:
   1. Open http://localhost:5000 in your browser
   2. Click on roads to select/deselect them
   3. Build a network connecting all cities
   4. Click 'Check Network' to see if you found the MST!

🎯 Goal: Connect all cities with minimum total cost
   - Network must be fully connected
   - No cycles allowed
   - Minimize total road cost

Press Ctrl+C to stop the server
============================================================
```

---

## 6. How to Play the Game

### Game Interface

The game interface consists of:

1. **Graph Canvas (SVG)**
   - 10 cities labeled A through J
   - Roads connecting them with randomly assigned costs (1-10)
   - Random positioning for varied visual layouts

2. **Control Panel**
   - Check Network button
   - Reset button
   - Selected roads counter
   - Total cost display
   - Roads needed (always 9 for 10 cities)

3. **Selected Roads List**
   - Shows all roads you've selected
   - Displays the cost of each road

4. **Results Panel**
   - Shows validation results
   - Compares your cost to optimal cost
   - Highlights optimal solution if you didn't find it

### How to Play

**Step 1: Select Roads**
- Click on any road (edge) to select it
- Selected roads turn purple
- Click again to deselect

**Step 2: Build Your Network**
- Try to connect all 10 cities
- Avoid creating cycles
- Minimize total cost
- You need exactly 9 roads (n-1 for 10 cities)

**Step 3: Check Your Solution**
- Click "Check Network" button
- The backend validates your network
- Results appear in the results panel

**Step 4: Win or Improve**
- ✅ **Win**: If you found the optimal MST
- ⚠️ **Valid but not optimal**: Try to reduce cost
- ❌ **Invalid**: Fix cycles or connectivity issues

**Step 5: Reset (Optional)**
- Click "Reset" to start over
- All selections are cleared

### Game Rules

1. **Connectivity**: All 10 cities must be reachable
2. **No Cycles**: Don't create circular paths
3. **Exact Edges**: Need exactly 9 roads for 10 cities
4. **Minimum Cost**: Find the combination with lowest total cost

### Strategy Tips

1. **Start with cheapest roads**: Look for low-cost connections first
2. **Avoid cycles**: Don't connect cities that are already connected
3. **Count edges**: A spanning tree needs exactly (n-1) edges
4. **Think greedy**: Kruskal's is a greedy algorithm - pick smallest first

---

## 7. Algorithm Explanation

### Kruskal's Algorithm

Kruskal's Algorithm is a **greedy algorithm** that finds the Minimum Spanning Tree of a weighted, undirected graph.

#### How It Works

**Step 1: Sort Edges**
```
Sort all edges by weight in ascending order:
D-E (1), A-D (2), C-F (3), A-B (4), B-E (5), B-C (6), E-F (7), D-G (8), E-G (9), F-G (10)
```

**Step 2: Initialize Union-Find**
```
Each node starts in its own set:
A:{A}, B:{B}, C:{C}, D:{D}, E:{E}, F:{F}, G:{G}
```

**Step 3: Process Edges**
```
For each edge in sorted order:
  If edge connects two different sets:
    Add edge to MST
    Union the two sets
```

**Step 4: Build MST**
```
Process D-E (1): Different sets → Add to MST → {D,E}
Process A-D (2): Different sets → Add to MST → {A,D,E}
Process C-F (3): Different sets → Add to MST → {C,F}
Process A-B (4): Different sets → Add to MST → {A,B,D,E}
Process B-E (5): Same set → Skip (would create cycle)
Process B-C (6): Different sets → Add to MST → {A,B,C,D,E,F}
Process E-F (7): Same set → Skip (would create cycle)
Process D-G (8): Different sets → Add to MST → {A,B,C,D,E,F,G}

Stop: MST has 6 edges (n-1)
```

**Result**: MST = {D-E, A-D, C-F, A-B, B-C, D-G} with cost = 1+2+3+4+6+8 = 24

### Union-Find Data Structure

The **Union-Find** (Disjoint Set) data structure efficiently tracks which nodes are connected and detects cycles.

#### Operations

**1. Find(x): Find Root Parent**
```python
def find(self, x):
    if self.parent[x] != x:
        # Path compression: point directly to root
        self.parent[x] = self.find(self.parent[x])
    return self.parent[x]
```

**2. Union(x, y): Merge Sets**
```python
def union(self, x, y):
    root_x = self.find(x)
    root_y = self.find(y)
    
    if root_x == root_y:
        return False  # Would create cycle
    
    # Union by rank
    if self.rank[root_x] < self.rank[root_y]:
        self.parent[root_x] = root_y
    elif self.rank[root_x] > self.rank[root_y]:
        self.parent[root_y] = root_x
    else:
        self.parent[root_y] = root_x
        self.rank[root_x] += 1
    
    return True
```

#### Optimizations

1. **Path Compression**: When finding root, make all nodes point directly to it
2. **Union by Rank**: Always attach smaller tree under larger tree

#### Complexity
- **Time**: O(α(n)) amortized per operation (nearly constant)
- **Space**: O(n) for parent and rank arrays

Where α(n) is the inverse Ackermann function, which grows extremely slowly.

---

## 8. Technical Implementation

### Backend Architecture

#### Flask Server (app.py)

**Route: /** 
```python
@app.route('/')
def index():
    return render_template('index.html')
```
- Serves main game interface

**Route: /api/check-network**
```python
@app.route('/api/check-network', methods=['POST'])
def check_network():
    data = request.get_json()
    nodes = data.get('nodes', [])
    all_edges = data.get('all_edges', [])
    selected_edges = data.get('selected_edges', [])
    
    result = validate_player_network(nodes, all_edges, selected_edges)
    result['is_winner'] = result['is_optimal']
    
    return jsonify(result)
```
- Receives player's network
- Validates using Kruskal's algorithm
- Returns validation results

#### Algorithm Implementation (kruskal.py)

**DisjointSet Class**
```python
class DisjointSet:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        # Path compression
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        # Union by rank
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            return False
        
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True
```

**Kruskal MST Function**
```python
def kruskal_mst(nodes, edges):
    node_to_index = {node: i for i, node in enumerate(nodes)}
    sorted_edges = sorted(edges, key=lambda e: e['weight'])
    ds = DisjointSet(len(nodes))
    
    mst_edges = []
    total_cost = 0
    
    for edge in sorted_edges:
        u = node_to_index[edge['from']]
        v = node_to_index[edge['to']]
        
        if ds.union(u, v):
            mst_edges.append(edge)
            total_cost += edge['weight']
            
            if len(mst_edges) == len(nodes) - 1:
                break
    
    return mst_edges, total_cost
```

**Validation Function**
```python
def validate_player_network(nodes, all_edges, selected_edge_ids):
    # Calculate optimal MST
    optimal_edges, optimal_cost = kruskal_mst(nodes, all_edges)
    
    # Get player's selected edges
    selected_edges = [edge for edge in all_edges 
                      if edge_id_matches(edge, selected_edge_ids)]
    
    # Calculate player's cost
    player_cost = sum(edge['weight'] for edge in selected_edges)
    
    # Check for cycles
    is_valid_tree = check_no_cycles(nodes, selected_edges)
    
    # Check connectivity
    is_connected = check_all_connected(nodes, selected_edges)
    
    # Determine optimality
    is_optimal = (is_valid_tree and is_connected and 
                  player_cost == optimal_cost)
    
    return {
        'optimal_cost': optimal_cost,
        'player_cost': player_cost,
        'is_valid_tree': is_valid_tree,
        'is_connected': is_connected,
        'is_optimal': is_optimal,
        'message': generate_message(...),
        'optimal_edges': get_edge_ids(optimal_edges)
    }
```

### Frontend Architecture

#### Game Data (script.js)

**Nodes (Cities)**
```javascript
const NODES = [
    { id: 'A', x: 150, y: 100, label: 'A' },
    { id: 'B', x: 400, y: 80, label: 'B' },
    { id: 'C', x: 650, y: 100, label: 'C' },
    { id: 'D', x: 150, y: 300, label: 'D' },
    { id: 'E', x: 400, y: 280, label: 'E' },
    { id: 'F', x: 650, y: 300, label: 'F' },
    { id: 'G', x: 400, y: 500, label: 'G' }
];
```

**Edges (Roads)**
```javascript
const EDGES = [
    { from: 'A', to: 'B', weight: 4 },
    { from: 'A', to: 'D', weight: 2 },
    { from: 'B', to: 'C', weight: 6 },
    { from: 'B', to: 'E', weight: 5 },
    { from: 'C', to: 'F', weight: 3 },
    { from: 'D', to: 'E', weight: 1 },
    { from: 'D', to: 'G', weight: 8 },
    { from: 'E', to: 'F', weight: 7 },
    { from: 'E', to: 'G', weight: 9 },
    { from: 'F', to: 'G', weight: 10 }
];
```

#### Key Functions

**Rendering**
- `renderEdges()`: Draw all edges on SVG canvas
- `renderNodes()`: Draw all nodes on SVG canvas
- `updateUI()`: Update visuals based on game state

**Game Logic**
- `toggleEdge(edgeId)`: Select/deselect an edge
- `calculateTotalCost()`: Sum weights of selected edges
- `checkNetwork()`: Send network to backend for validation

**Results Display**
- `displayResults(result)`: Show validation results
- `displayError(message)`: Show error messages

---

## 9. API Documentation

### POST /api/check-network

Validates player's network against optimal MST.

#### Request

**Headers:**
```
Content-Type: application/json
```

**Body:**
```json
{
  "nodes": ["A", "B", "C", "D", "E", "F", "G"],
  "all_edges": [
    { "from": "A", "to": "B", "weight": 4 },
    { "from": "A", "to": "D", "weight": 2 },
    ...
  ],
  "selected_edges": ["A-B", "A-D", "B-C", "C-F", "D-E", "D-G"]
}
```

#### Response

**Success (200 OK):**
```json
{
  "optimal_cost": 24,
  "player_cost": 24,
  "is_valid_tree": true,
  "is_connected": true,
  "is_optimal": true,
  "is_winner": true,
  "message": "🎉 Perfect! You found the Minimum Spanning Tree!",
  "optimal_edges": ["A-B", "B-A", "A-D", "D-A", ...]
}
```

**Error (400 Bad Request):**
```json
{
  "error": "Invalid input data",
  "message": "Nodes and edges are required"
}
```

**Error (500 Internal Server Error):**
```json
{
  "error": "Server error",
  "message": "An error occurred: <error details>"
}
```

#### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| optimal_cost | integer | Cost of the optimal MST |
| player_cost | integer | Total cost of player's selection |
| is_valid_tree | boolean | No cycles in player's network |
| is_connected | boolean | All nodes are reachable |
| is_optimal | boolean | Player found optimal MST |
| is_winner | boolean | Same as is_optimal |
| message | string | Feedback message for player |
| optimal_edges | array | Edge IDs in optimal MST (bidirectional) |

---

## 10. Troubleshooting

### Common Issues and Solutions

#### Issue 1: Server Won't Start

**Error:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
pip install flask
```

#### Issue 2: Port Already in Use

**Error:** `OSError: [Errno 48] Address already in use`

**Solution:**
Change port in `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)
```

#### Issue 3: Page Not Loading

**Symptoms:** Browser shows "This site can't be reached"

**Solutions:**
1. Ensure server is running (check terminal)
2. Verify URL is `http://localhost:5000` (not https)
3. Check firewall isn't blocking port 5000
4. Try clearing browser cache

#### Issue 4: Check Network Button Not Working

**Symptoms:** Button clicked but nothing happens

**Solutions:**
1. Open browser console (F12) to check for JavaScript errors
2. Verify server is running
3. Check network tab for failed API calls
4. Ensure you've selected at least one road

#### Issue 5: Roads Not Clickable

**Symptoms:** Clicking roads doesn't select them

**Solutions:**
1. Ensure JavaScript is enabled
2. Check browser console for errors
3. Try refreshing the page
4. Clear browser cache

#### Issue 6: Optimal Solution Not Displaying

**Symptoms:** After checking, optimal edges don't highlight

**Solutions:**
1. This only shows when you DON'T find the optimal solution
2. If you found the optimal MST, it won't show (you won!)
3. Check browser console for errors

### Debug Mode

The Flask server runs in debug mode by default, which provides:
- Detailed error messages
- Automatic reloading on code changes
- Interactive debugger in browser

To disable debug mode (for production):
```python
app.run(debug=False, host='localhost', port=5000)
```

### Getting Help

If you encounter issues not listed here:
1. Check browser console (F12) for JavaScript errors
2. Check terminal for Python errors
3. Verify all files are in correct locations
4. Ensure Python version is 3.7+

---

## Appendix

### Game Data Reference

**Fixed 10-Node Graph:**
- Number of nodes: Fixed at 10 (labeled A-J)
- Graph layout: Random positioning with minimum distance constraints
- Node spacing: 120px minimum distance between nodes
- Edge weights: Randomly assigned from 1 to 10
- Total edges: Approximately 15 (10 × 1.5)

**Smart Edge Generation:**
Unlike traditional approaches that connect nodes sequentially (A→B→C→...→J→A), this implementation uses **proximity-based connections**:

1. **Calculate Distances**: Compute Euclidean distance between all node pairs
2. **Nearest Neighbor MST**: Build spanning tree by connecting nearby nodes first
3. **Additional Short Edges**: Add extra edges preferring shorter connections
4. **Result**: Minimal edge crossings and clean graph layouts

**Each Game Session:**
- Cities: A through J (always 10)
- Random positioning: Nodes placed with 120px minimum spacing
- Edge weights: New random values (1-10) each reload
- Optimal MST cost: Varies based on random edge weights and positions

**Graph Generation Algorithm:**
1. Place 10 nodes at random positions (with 120px minimum distance)
2. Calculate all pairwise distances
3. Build spanning tree using shortest edges (greedy nearest neighbor)
4. Add additional edges (preferring short edges to minimize crossings)
5. Assign random weights (1-10) to all edges

**Benefits of Proximity-Based Approach:**
- ✅ Minimal edge crossings
- ✅ Clean, readable graph layouts
- ✅ Natural-looking network structures
- ✅ Better user experience

**Note:** Each reload creates a new random graph with different positions, connections, edge weights, and optimal solutions. The game always uses exactly 10 nodes.

### Time Complexity Analysis

| Operation | Complexity | Notes |
|-----------|------------|-------|
| Sort edges | O(E log E) | E = number of edges |
| Union-Find init | O(N) | N = number of nodes |
| Find with path compression | O(α(N)) | α = inverse Ackermann |
| Union with rank | O(α(N)) | Nearly constant |
| Overall Kruskal | O(E log E) | Dominated by sorting |

### Space Complexity

| Component | Space | Notes |
|-----------|-------|-------|
| DisjointSet | O(N) | Parent and rank arrays |
| MST edges | O(N) | At most N-1 edges |
| Overall | O(N + E) | N nodes, E edges |

---

## Conclusion

The **MST Network Builder Game** is a complete, educational web application that effectively teaches Kruskal's Algorithm through interactive gameplay. It combines solid algorithmic foundations with a premium user experience.

### Key Takeaways

1. **Educational Value**: Learn graph theory and greedy algorithms
2. **Clean Implementation**: Well-structured code with clear separation of concerns
3. **Optimal Performance**: Uses path compression and union by rank
4. **User-Friendly**: Intuitive interface with real-time feedback

### Learning Outcomes

After playing this game, you will understand:
- How Kruskal's Algorithm works
- Why Union-Find is used for cycle detection
- How path compression and union by rank optimize performance
- The properties of Minimum Spanning Trees
- The difference between valid spanning trees and optimal MSTs

---

**Created:** November 2025  
**Version:** 1.0  
**Purpose:** Educational Tool for Algorithm Learning

