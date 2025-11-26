# MST Network Builder 🌐

An interactive web-based educational game that teaches **Kruskal's Algorithm** and **Minimum Spanning Trees (MST)** through hands-on gameplay.

![MST Network Builder](Screenshot_2.png)

## 🎯 Overview

The MST Network Builder is an engaging game where you connect cities (nodes) with roads (edges) at minimum cost by building a Minimum Spanning Tree. The game uses **proximity-based edge generation** to minimize crossings and create clean, visually appealing graphs. It validates your solution using Kruskal's Algorithm with Union-Find data structure.

### Key Features

- 🔷 **Fixed 10-Node Graph** - Consistent game with random positioning for visual variety
- 🎯 **Smart Edge Connections** - Proximity-based connections minimize edge crossings
- 🎮 **Interactive SVG Canvas** - Click and select roads to build your network
- ⚡ **Real-time Feedback** - See your cost and selected roads update instantly
- 🧠 **Algorithm Validation** - Backend validates using Kruskal's Algorithm
- 🎨 **Premium UI** - Enhanced title, badges, and modern glassmorphism design
- 📚 **Educational** - Learn graph theory, greedy algorithms, and data structures

## 🚀 Quick Start

### Prerequisites

- **Python 3.7+** installed
- **Modern web browser** (Chrome, Firefox, Edge, Safari)

### Installation

1. **Install Flask**
```bash
pip install flask
```

2. **Run the server**
```bash
python app.py
```

3. **Open your browser**
```
http://localhost:5000
```

## 🎮 How to Play

1. **Select Roads** - Click on any road (edge) to select/deselect it
   - Selected roads turn purple
   - Roads show their cost

2. **Build Your Network** - Connect all 10 cities
   - You need exactly 9 roads (n-1 edges for 10 nodes)
   - Avoid creating cycles
   - Minimize total cost

3. **Check Your Solution** - Click "Check Network" button
   - ✅ Win if you found the optimal MST
   - ⚠️ Valid but not optimal? Try reducing cost
   - ❌ Invalid? Fix cycles or connectivity issues

4. **Reset** - Click "Reset" to clear and try again
   - Reload page for a new random graph

### Game Rules

- ✓ All 10 cities must be reachable (fully connected)
- ✓ No cycles allowed (tree structure)
- ✓ Use exactly 9 roads for 10 cities
- ✓ Minimize the total cost

## 📁 Project Structure

```
MST Network Builder/
│
├── app.py                      # Flask server
├── kruskal.py                  # Kruskal's Algorithm implementation
├── README.md                   # This file
│
├── static/
│   ├── css/
│   │   └── styles.css          # Premium styling
│   └── js/
│       └── script.js           # Game logic
│
└── templates/
    └── index.html              # Main game interface
```

## 🧮 Algorithm Explanation

### Kruskal's Algorithm

This game implements **Kruskal's Algorithm**, a greedy algorithm for finding the Minimum Spanning Tree:

1. **Sort** all edges by weight (ascending order)
2. **Initialize** Union-Find data structure
3. **Process** edges in sorted order:
   - If edge connects different sets → Add to MST
   - Union the two sets
4. **Stop** when MST has (n-1) edges

**Example for 10-node graph:**

Optimal MST varies based on randomly generated edge weights each reload.

**Total Cost = Variable** (depends on random edge weights)

### Union-Find (Disjoint Set)

The Union-Find data structure efficiently:
- Detects cycles in O(α(n)) time
- Tracks connected components
- Uses **path compression** and **union by rank** optimizations

## 🛠️ Technical Stack

### Backend
- **Python 3.7+** - Core programming language
- **Flask** - Web framework for server and API

### Frontend
- **HTML5** - Structure
- **CSS3** - Premium styling with glassmorphism
- **JavaScript ES6+** - Interactive game logic
- **SVG** - Scalable vector graphics for the graph

### Algorithms
- **Kruskal's Algorithm** - MST calculation
- **Union-Find** - Cycle detection
- **Path Compression** - Optimization
- **Union by Rank** - Optimization

## 📡 API Reference

### POST `/api/check-network`

Validates player's network against optimal MST.

**Request:**
```json
{
  "nodes": ["A", "B", "C", "D", "E", "F", "G"],
  "all_edges": [
    { "from": "A", "to": "B", "weight": 4 },
    ...
  ],
  "selected_edges": ["A-B", "A-D", "B-C", "C-F", "D-E", "D-G"]
}
```

**Response:**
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

## 🎓 Learning Outcomes

After playing this game, you will understand:

- ✓ How Kruskal's Algorithm works
- ✓ Why Union-Find is used for cycle detection
- ✓ Path compression and union by rank optimizations
- ✓ Properties of Minimum Spanning Trees
- ✓ Difference between valid spanning trees and optimal MSTs

## 🐛 Troubleshooting

### Server won't start?
```bash
# Install Flask
pip install flask
```

### Port already in use?
Edit `app.py` line 111:
```python
app.run(debug=True, host='localhost', port=5001)  # Change port
```

### Page not loading?
- Ensure server is running
- Use `http://localhost:5000` (not https)
- Check firewall settings
- Clear browser cache

### Check Network button not working?
- Open browser console (F12) for errors
- Verify server is running
- Ensure at least one road is selected

## 📊 Game Data

**Fixed 10-Node Graph:**
- **Nodes:** Always 10 cities (labeled A-J)
- **Placement:** Random positioning with 120px minimum distance between nodes
- **Edges:** Approximately 15 roads (proximity-based connections)
- **Weights:** Randomly assigned from 1 to 10

**Smart Edge Generation:**
1. Calculate distances between all node pairs
2. Build spanning tree using **nearest neighbor connections**
3. Add additional short edges for complexity
4. This approach **minimizes edge crossings** for clean layouts

**Graph Features:**
- Guaranteed connectivity through spanning tree
- Nodes spread apart (minimum 120px distance)
- Edges prefer connecting nearby nodes
- Clean, non-overlapping graph layouts

**Note:** Each page reload creates a new random graph with:
- Different node positions
- Different edge connections (based on new positions)
- Different edge weights  
- Different optimal MST solution

The number of nodes is always fixed at 10 (A through J).

## 📝 Strategy Tips

1. **Start with cheapest roads** - Kruskal's is a greedy algorithm
2. **Avoid cycles** - Don't connect already-connected cities
3. **Count edges** - You need exactly 9 edges for 10 cities
4. **Think greedy** - Always pick the smallest available edge
5. **Try different layouts** - Reload for new random positioning

## 📄 License

This project is created for educational purposes. Feel free to use and modify for learning.

## 🤝 Contributing

This is an educational project. Suggestions and improvements are welcome!

---

**Created:** November 2024  
**Updated:** November 2025  
**Version:** 2.0  
**Purpose:** Educational Tool for Algorithm Learning with Enhanced UI

**Features Added in v2.0:**
- Proximity-based edge connections for minimal crossings
- Minimum distance constraints for node spacing
- Enhanced header with MST NETWORK BUILDER title
- Interactive feature badges
- Improved board and footer sections

**Enjoy learning algorithms! 🚀**
