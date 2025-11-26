"""
Kruskal's Algorithm Implementation with Union-Find (Disjoint Set)
This module provides MST calculation and player network validation.
"""

class DisjointSet:
    """
    Union-Find data structure for cycle detection and set merging.
    Uses path compression and union by rank for optimal performance.
    """
    
    def __init__(self, n):
        """
        Initialize disjoint set with n elements.
        
        Args:
            n: Number of elements (nodes)
        """
        self.parent = list(range(n))  # Each node is its own parent initially
        self.rank = [0] * n  # Rank for union by rank optimization
    
    def find(self, x):
        """
        Find the root parent of element x with path compression.
        
        Args:
            x: Element to find parent for
            
        Returns:
            Root parent of x
        """
        if self.parent[x] != x:
            # Path compression: make x point directly to root
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        """
        Merge sets containing x and y using union by rank.
        
        Args:
            x: First element
            y: Second element
            
        Returns:
            True if union was performed, False if already in same set
        """
        root_x = self.find(x)
        root_y = self.find(y)
        
        if root_x == root_y:
            # Already in same set - would create cycle
            return False
        
        # Union by rank: attach smaller tree under larger tree
        if self.rank[root_x] < self.rank[root_y]:
            self.parent[root_x] = root_y
        elif self.rank[root_x] > self.rank[root_y]:
            self.parent[root_y] = root_x
        else:
            self.parent[root_y] = root_x
            self.rank[root_x] += 1
        
        return True


def kruskal_mst(nodes, edges):
    """
    Calculate Minimum Spanning Tree using Kruskal's Algorithm.
    
    Algorithm:
    1. Sort all edges by weight (ascending)
    2. Initialize disjoint set for all nodes
    3. For each edge in sorted order:
       - If edge connects two different sets, add to MST
       - Union the two sets
    4. Stop when MST has (n-1) edges
    
    Args:
        nodes: List of node identifiers
        edges: List of edge dictionaries with keys: from, to, weight
        
    Returns:
        tuple: (mst_edges, total_cost)
            - mst_edges: List of edges in the MST
            - total_cost: Sum of weights in MST
    """
    # Create mapping from node names to indices
    node_to_index = {node: i for i, node in enumerate(nodes)}
    n = len(nodes)
    
    # Sort edges by weight
    sorted_edges = sorted(edges, key=lambda e: e['weight'])
    
    # Initialize disjoint set
    ds = DisjointSet(n)
    
    mst_edges = []
    total_cost = 0
    
    # Process each edge in sorted order
    for edge in sorted_edges:
        u = node_to_index[edge['from']]
        v = node_to_index[edge['to']]
        
        # If nodes are in different sets, add edge to MST
        if ds.union(u, v):
            mst_edges.append(edge)
            total_cost += edge['weight']
            
            # Stop when we have n-1 edges (complete spanning tree)
            if len(mst_edges) == n - 1:
                break
    
    return mst_edges, total_cost


def validate_player_network(nodes, all_edges, selected_edge_ids):
    """
    Validate player's network and compare with optimal MST.
    
    Checks:
    1. No cycles (valid tree structure)
    2. Fully connected (all nodes reachable)
    3. Cost comparison with optimal MST
    
    Args:
        nodes: List of node identifiers
        all_edges: List of all available edges
        selected_edge_ids: List of edge IDs selected by player
        
    Returns:
        dict with keys:
            - optimal_cost: Cost of optimal MST
            - player_cost: Cost of player's network
            - is_valid_tree: Boolean, whether player network has no cycles
            - is_connected: Boolean, whether player network is fully connected
            - is_optimal: Boolean, whether player found optimal MST
            - message: Feedback message for player
            - optimal_edges: List of edge IDs in optimal MST
    """
    # Calculate optimal MST
    optimal_edges, optimal_cost = kruskal_mst(nodes, all_edges)
    optimal_edge_ids = set()
    for edge in optimal_edges:
        # Create edge ID in both directions
        id1 = f"{edge['from']}-{edge['to']}"
        id2 = f"{edge['to']}-{edge['from']}"
        optimal_edge_ids.add(id1)
        optimal_edge_ids.add(id2)
    
    # Get player's selected edges
    selected_edges = []
    for edge in all_edges:
        id1 = f"{edge['from']}-{edge['to']}"
        id2 = f"{edge['to']}-{edge['from']}"
        if id1 in selected_edge_ids or id2 in selected_edge_ids:
            selected_edges.append(edge)
    
    # Calculate player's cost
    player_cost = sum(edge['weight'] for edge in selected_edges)
    
    # Check if player network is a valid tree (no cycles)
    node_to_index = {node: i for i, node in enumerate(nodes)}
    n = len(nodes)
    ds = DisjointSet(n)
    
    is_valid_tree = True
    for edge in selected_edges:
        u = node_to_index[edge['from']]
        v = node_to_index[edge['to']]
        if not ds.union(u, v):
            # Edge creates a cycle
            is_valid_tree = False
            break
    
    # Check if network is fully connected
    # All nodes should have same root parent if connected
    is_connected = True
    if is_valid_tree and len(selected_edges) > 0:
        root = ds.find(0)
        for i in range(1, n):
            if ds.find(i) != root:
                is_connected = False
                break
    elif len(selected_edges) == 0:
        is_connected = False
    
    # Determine if player found optimal MST
    is_optimal = (is_valid_tree and 
                  is_connected and 
                  player_cost == optimal_cost and
                  len(selected_edges) == n - 1)
    
    # Generate feedback message
    if not is_valid_tree:
        message = "❌ Your network contains a cycle! A spanning tree cannot have cycles."
    elif not is_connected:
        message = "❌ Your network is not fully connected! All cities must be reachable."
    elif len(selected_edges) < n - 1:
        message = f"❌ Your network needs more roads! A spanning tree needs exactly {n-1} edges."
    elif len(selected_edges) > n - 1:
        message = f"❌ Your network has too many roads! A spanning tree needs exactly {n-1} edges."
    elif is_optimal:
        message = "🎉 Perfect! You found the Minimum Spanning Tree!"
    else:
        message = f"✅ Valid spanning tree, but not optimal. Try to reduce the total cost from {player_cost} to {optimal_cost}."
    
    return {
        'optimal_cost': optimal_cost,
        'player_cost': player_cost,
        'is_valid_tree': is_valid_tree,
        'is_connected': is_connected,
        'is_optimal': is_optimal,
        'message': message,
        'optimal_edges': list(optimal_edge_ids)
    }
