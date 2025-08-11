
import random, math, io, base64, os
import matplotlib.pyplot as plt
from fuzzy_logic import compute_suitability

SINK = (50, 120)  # place base station above field to match sample

def euclid(a,b):
    return math.hypot(a[0]-b[0], a[1]-b[1])

def generate_nodes(n, field_size=100):
    nodes = []
    for i in range(n):
        x = random.uniform(0, field_size)
        y = random.uniform(0, field_size)
        energy = random.uniform(0.2, 1.0)
        nodes.append({'id': i, 'x': x, 'y': y, 'energy': energy})
    return nodes

def compute_density(nodes, radius=15):
    for nd in nodes:
        cnt = 0
        for other in nodes:
            if nd['id'] == other['id']:
                continue
            if euclid((nd['x'], nd['y']), (other['x'], other['y'])) <= radius:
                cnt += 1
        nd['density'] = cnt
    return nodes

def evaluate(nodes):
    for nd in nodes:
        nd['distance'] = euclid((nd['x'], nd['y']), SINK)
        nd['suitability'] = compute_suitability(nd['energy'], nd['distance'], nd['density'])
    return nodes

def select_ch(nodes, k=None):
    n = len(nodes)
    if k is None:
        k = max(1, round(math.sqrt(n)))
    sorted_nodes = sorted(nodes, key=lambda x: x['suitability'], reverse=True)
    ch = sorted_nodes[:k]
    return [c['id'] for c in ch]

def plot(nodes, ch_ids, node_count):
    plt.figure(figsize=(8,6))
    # plot nodes
    xs = [nd['x'] for nd in nodes]
    ys = [nd['y'] for nd in nodes]
    # normal nodes
    normal_ids = [nd['id'] for nd in nodes if nd['id'] not in ch_ids]
    nx_coords = [(nd['x'], nd['y']) for nd in nodes if nd['id'] not in ch_ids]
    plt.scatter([c[0] for c in nx_coords], [c[1] for c in nx_coords], c='tab:blue', s=40, label='Node')
    # cluster heads
    ch_coords = [(nd['x'], nd['y']) for nd in nodes if nd['id'] in ch_ids]
    plt.scatter([c[0] for c in ch_coords], [c[1] for c in ch_coords], c='red', s=80, marker='*', label='Cluster Head')
    # base station
    plt.scatter([SINK[0]], [SINK[1]], c='green', s=140, marker='s', label='Base Station')
    # labels
    for nd in nodes:
        plt.text(nd['x']+1.0, nd['y']+1.0, str(nd['id']), fontsize=9)
    plt.title('WSN Topology with Cluster Heads')
    plt.xlim(-5, 105)
    plt.ylim(-5, 125)
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.legend(loc='upper right')
    plt.xlabel('')
    plt.ylabel('')
    plt.tight_layout()
    # save image
    if not os.path.exists('static'):
        os.makedirs('static')
    filename = f"static/wsn_{node_count}.png"
    plt.savefig(filename, dpi=150)
    plt.close()
    return filename

def run_simulation_and_plot(node_count=50):
    nodes = generate_nodes(node_count, field_size=100)
    nodes = compute_density(nodes, radius=15)
    nodes = evaluate(nodes)
    ch_ids = select_ch(nodes, k=None)
    img = plot(nodes, ch_ids, node_count)
    avg_energy = round(sum(nd['energy'] for nd in nodes)/len(nodes),3)
    avg_suit = round(sum(nd['suitability'] for nd in nodes)/len(nodes),3)
    stats = {
        'node_count': node_count,
        'cluster_heads': ch_ids,
        'num_ch': len(ch_ids),
        'avg_energy': avg_energy,
        'avg_suitability': avg_suit
    }
    return img, stats
