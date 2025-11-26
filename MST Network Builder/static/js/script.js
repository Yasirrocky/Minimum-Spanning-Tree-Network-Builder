/**
 * Minimal JavaScript - Only for UI interactions
 * All logic is in Python backend
 */

// Graph data is embedded in HTML by Python
// NODES and EDGES are defined in template

let selectedEdges = new Set();
let optimalEdges = new Set();
let showOptimalMST = false;

// DOM elements
const checkBtn = document.getElementById('check-btn');
const resetBtn = document.getElementById('reset-btn');
const selectedCountEl = document.getElementById('selected-count');
const totalCostEl = document.getElementById('total-cost');
const roadsNeededEl = document.getElementById('roads-needed');
const selectedEdgesList = document.getElementById('selected-edges-list');
const resultsContainer = document.getElementById('results-container');

// Initialize
document.addEventListener('DOMContentLoaded', function () {
    roadsNeededEl.textContent = NODES.length - 1;
    renderGraph();
    updateUI();

    checkBtn.addEventListener('click', checkNetwork);
    resetBtn.addEventListener('click', resetGame);
});

function renderGraph() {
    const edgesLayer = document.getElementById('edges-layer');
    const nodesLayer = document.getElementById('nodes-layer');

    // Render edges
    EDGES.forEach(edge => {
        const fromNode = NODES.find(n => n.id === edge.from);
        const toNode = NODES.find(n => n.id === edge.to);
        if (!fromNode || !toNode) return;

        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.classList.add('edge');
        g.dataset.edgeId = `${edge.from}-${edge.to}`;

        const line = document.createElementNS('http://www.w3.org/2000/svg', 'line');
        line.setAttribute('x1', fromNode.x);
        line.setAttribute('y1', fromNode.y);
        line.setAttribute('x2', toNode.x);
        line.setAttribute('y2', toNode.y);
        g.appendChild(line);

        const midX = (fromNode.x + toNode.x) / 2;
        const midY = (fromNode.y + toNode.y) / 2;

        const bgRect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
        bgRect.classList.add('edge-weight-bg');
        bgRect.setAttribute('x', midX - 15);
        bgRect.setAttribute('y', midY - 12);
        bgRect.setAttribute('width', 30);
        bgRect.setAttribute('height', 24);
        g.appendChild(bgRect);

        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.classList.add('edge-weight');
        text.setAttribute('x', midX);
        text.setAttribute('y', midY + 5);
        text.textContent = edge.weight;
        g.appendChild(text);

        g.addEventListener('click', () => toggleEdge(g.dataset.edgeId));
        edgesLayer.appendChild(g);
    });

    // Render nodes
    NODES.forEach(node => {
        const g = document.createElementNS('http://www.w3.org/2000/svg', 'g');
        g.classList.add('node');

        const circle = document.createElementNS('http://www.w3.org/2000/svg', 'circle');
        circle.setAttribute('cx', node.x);
        circle.setAttribute('cy', node.y);
        circle.setAttribute('r', 25);
        circle.setAttribute('fill', 'url(#towerGradient)');
        circle.setAttribute('stroke', '#06b6d4');
        circle.setAttribute('stroke-width', 3);
        g.appendChild(circle);

        const text = document.createElementNS('http://www.w3.org/2000/svg', 'text');
        text.classList.add('node-label');
        text.setAttribute('x', node.x);
        text.setAttribute('y', node.y + 5);
        text.textContent = node.label;
        g.appendChild(text);

        nodesLayer.appendChild(g);
    });
}

function toggleEdge(edgeId) {
    const [from, to] = edgeId.split('-');
    const reverseId = `${to}-${from}`;

    if (selectedEdges.has(edgeId) || selectedEdges.has(reverseId)) {
        selectedEdges.delete(edgeId);
        selectedEdges.delete(reverseId);
    } else {
        selectedEdges.add(edgeId);
    }

    updateUI();
}

function updateUI() {
    document.querySelectorAll('.edge').forEach(el => {
        const id = el.dataset.edgeId;
        const [from, to] = id.split('-');
        const reverseId = `${to}-${from}`;
        const isSelected = selectedEdges.has(id) || selectedEdges.has(reverseId);
        const isOptimal = showOptimalMST && (optimalEdges.has(id) || optimalEdges.has(reverseId));

        el.classList.toggle('selected', isSelected);
        el.classList.toggle('optimal', isOptimal);
    });

    selectedCountEl.textContent = selectedEdges.size;

    let totalCost = 0;
    selectedEdges.forEach(id => {
        const [from, to] = id.split('-');
        const edge = EDGES.find(e =>
            (e.from === from && e.to === to) || (e.from === to && e.to === from)
        );
        if (edge) totalCost += edge.weight;
    });
    totalCostEl.textContent = totalCost;

    updateSelectedList();
}

function updateSelectedList() {
    if (selectedEdges.size === 0) {
        selectedEdgesList.innerHTML = '<p class="empty-message">No roads selected yet</p>';
        return;
    }

    const uniqueEdges = [];
    const seen = new Set();

    selectedEdges.forEach(id => {
        const [from, to] = id.split('-');
        const key = [from, to].sort().join('-');
        if (!seen.has(key)) {
            seen.add(key);
            const edge = EDGES.find(e =>
                (e.from === from && e.to === to) || (e.from === to && e.to === from)
            );
            if (edge) uniqueEdges.push(edge);
        }
    });

    selectedEdgesList.innerHTML = uniqueEdges.map(edge => `
        <div class="edge-item">
            <span class="edge-label">${edge.from} ↔ ${edge.to}</span>
            <span class="edge-weight">${edge.weight}</span>
        </div>
    `).join('');
}

async function checkNetwork() {
    checkBtn.disabled = true;
    checkBtn.innerHTML = '<span class="btn-icon">⏳</span> Checking...';

    try {
        const response = await fetch('/api/check-network', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ selected_edges: Array.from(selectedEdges) })
        });

        const result = await response.json();

        optimalEdges = new Set(result.optimal_edges || []);
        showOptimalMST = !result.is_winner;

        displayResults(result);
        updateUI();
    } catch (error) {
        alert('Error checking network: ' + error.message);
    } finally {
        checkBtn.disabled = false;
        checkBtn.innerHTML = '<span class="btn-icon">✓</span> Check Network';
    }
}

function displayResults(result) {
    const cardClass = result.is_winner ? 'success' :
        (result.is_valid_tree && result.is_connected) ? 'warning' : 'error';

    resultsContainer.innerHTML = `
        <div class="result-card ${cardClass}">
            <div class="result-message">${result.message}</div>
            <div class="result-stats">
                <div class="result-stat">
                    <span class="result-stat-label">Your Cost:</span>
                    <span class="result-stat-value">${result.player_cost}</span>
                </div>
                <div class="result-stat">
                    <span class="result-stat-label">Optimal Cost:</span>
                    <span class="result-stat-value">${result.optimal_cost}</span>
                </div>
                ${!result.is_winner ? `
                    <div class="result-stat">
                        <span class="result-stat-label">Difference:</span>
                        <span class="result-stat-value">${result.player_cost - result.optimal_cost}</span>
                    </div>
                ` : ''}
            </div>
        </div>
    `;
}

function resetGame() {
    selectedEdges.clear();
    optimalEdges.clear();
    showOptimalMST = false;

    resultsContainer.innerHTML = `
        <div class="waiting-message">
            <p>Build your network and click "Check Network" to see results!</p>
        </div>
    `;

    updateUI();
}
