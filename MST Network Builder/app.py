"""
MST Network Builder - Pure Python Backend
All graph generation logic in Python
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from kruskal import validate_player_network
import os
import math
import random

app = Flask(__name__)
app.secret_key = os.urandom(24)

# CORS headers for development
@app.after_request
def after_request(response):
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
    response.headers.add('Access-Control-Allow-Methods', 'GET, POST')
    return response


def get_node_label(index):
    """Generate node label. Uses A-Z for first 26 nodes."""
    if index < 26:
        return chr(65 + index)  # A, B, C, ..., Z
    else:
        return f"N{index + 1}"


def generate_graph(num_nodes=10):
    """
    Generate a random graph with guaranteed connectivity.
    Fixed to 10 nodes with random positioning and minimum distance constraints.
    
    Returns:
        tuple: (nodes, edges) where nodes have id, x, y, label
               and edges have from, to, weight
    """
    # Fixed to 10 nodes
    num_nodes = 10
    
    nodes = []
    
    # Generate nodes with random positions
    # Use margins to keep nodes away from edges
    margin_x = 100
    margin_y = 100
    canvas_width = 800
    canvas_height = 600
    min_distance = 120  # Minimum distance between nodes
    
    # Place nodes with minimum distance constraint
    max_attempts = 1000  # Prevent infinite loop
    
    for i in range(num_nodes):
        attempts = 0
        placed = False
        
        while not placed and attempts < max_attempts:
            # Random position within canvas bounds with margins
            x = random.randint(margin_x, canvas_width - margin_x)
            y = random.randint(margin_y, canvas_height - margin_y)
            
            # Check distance from all existing nodes
            valid_position = True
            for existing_node in nodes:
                distance = math.sqrt((x - existing_node['x'])**2 + (y - existing_node['y'])**2)
                if distance < min_distance:
                    valid_position = False
                    break
            
            if valid_position:
                label = get_node_label(i)
                nodes.append({
                    'id': label,
                    'x': x,
                    'y': y,
                    'label': label
                })
                placed = True
            
            attempts += 1
        
        # If couldn't place with min distance, place anyway (fallback)
        if not placed:
            label = get_node_label(i)
            x = random.randint(margin_x, canvas_width - margin_x)
            y = random.randint(margin_y, canvas_height - margin_y)
            nodes.append({
                'id': label,
                'x': x,
                'y': y,
                'label': label
            })
    
    edges = []
    node_ids = [node['id'] for node in nodes]
    
    # Create a spanning tree based on spatial proximity to minimize crossings
    # Calculate distances between all pairs of nodes
    edge_distances = []
    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            dist = math.sqrt((nodes[i]['x'] - nodes[j]['x'])**2 + 
                           (nodes[i]['y'] - nodes[j]['y'])**2)
            edge_distances.append({
                'nodes': (i, j),
                'distance': dist,
                'edge': tuple(sorted([node_ids[i], node_ids[j]]))
            })
    
    # Sort edges by distance (shortest first)
    edge_distances.sort(key=lambda e: e['distance'])
    
    # Use a simple greedy approach to build spanning tree with short edges
    # This minimizes crossings by preferring nearby connections
    spanning_edges = set()
    connected = set([0])  # Start with first node
    
    while len(connected) < num_nodes:
        # Find shortest edge that connects a new node
        for edge_info in edge_distances:
            i, j = edge_info['nodes']
            # Check if this edge connects a connected node to an unconnected one
            if (i in connected and j not in connected) or (j in connected and i not in connected):
                spanning_edges.add(edge_info['edge'])
                connected.add(i)
                connected.add(j)
                break
    
    # Add some additional random edges for complexity
    # But prefer shorter edges to minimize crossings
    total_possible_edges = num_nodes * (num_nodes - 1) // 2
    target_edges = min(int(num_nodes * 1.5), total_possible_edges)
    
    additional_edges_needed = target_edges - len(spanning_edges)
    if additional_edges_needed > 0:
        # Get edges not in spanning tree, sorted by distance
        available_edges = [e for e in edge_distances if e['edge'] not in spanning_edges]
        # Take the shortest available edges to minimize crossings
        for i in range(min(additional_edges_needed, len(available_edges))):
            spanning_edges.add(available_edges[i]['edge'])
    
    # Assign random weights to all edges
    for edge_tuple in spanning_edges:
        edges.append({
            'from': edge_tuple[0],
            'to': edge_tuple[1],
            'weight': random.randint(1, 10)
        })
    
    return nodes, edges


@app.route('/')
def index():
    """Main page - generate graph and render"""
    # Generate graph with fixed 10 nodes
    nodes, edges = generate_graph()
    
    # Store in session for validation later
    session['nodes'] = nodes
    session['edges'] = edges
    
    return render_template('index.html', 
                         nodes=nodes, 
                         edges=edges)


@app.route('/api/check-network', methods=['POST'])
def check_network():
    """Validate player's network"""
    try:
        data = request.get_json()
        selected_edges = data.get('selected_edges', [])
        
        # Get graph from session
        nodes = session.get('nodes', [])
        edges = session.get('edges', [])
        
        if not nodes or not edges:
            return jsonify({'error': 'No graph data found'}), 400
        
        # Get node IDs
        node_ids = [node['id'] for node in nodes]
        
        # Validate
        result = validate_player_network(node_ids, edges, selected_edges)
        result['is_winner'] = result['is_optimal']
        
        return jsonify(result)
    
    except Exception as e:
        print(f"Error: {str(e)}")
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    print("=" * 60)
    print("MST Network Building Game - Server Starting")
    print("=" * 60)
    print()
    print("Server will run at: http://localhost:5000")
    print()
    print("How to play:")
    print("   1. Open http://localhost:5000 in your browser")
    print("   2. Change number of nodes if desired and click 'Generate'")
    print("   3. Click on roads to select/deselect them")
    print("   4. Build a network connecting all cities")
    print("   5. Click 'Check Network' to see if you found the MST!")
    print()
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    app.run(debug=True, host='localhost', port=5000)
