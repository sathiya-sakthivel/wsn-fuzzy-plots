from flask import Flask, render_template, request, send_file
import matplotlib.pyplot as plt
import numpy as np
import io
import matplotlib
matplotlib.use('Agg')  # Must be set before importing pyplot
import matplotlib.pyplot as plt


app = Flask(__name__)

# Fixed nodes
fixed_nodes = [
    {'name': 'A', 'x': 2, 'y': 6},
    {'name': 'B', 'x': 2, 'y': 2},
    {'name': 'C', 'x': 12, 'y': 6},
    {'name': 'D', 'x': 12, 'y': 4},
    {'name': 'E', 'x': 12, 'y': 2},
    {'name': 'F', 'x': 6.4, 'y': 4},
    {'name': 'G', 'x': 10, 'y': 4},
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    fig, ax = plt.subplots(figsize=(6, 6))

    # --- Background blue nodes like your reference image ---
    np.random.seed(42)  # for reproducibility
    rand_x = np.random.uniform(0, 14, 150)
    rand_y = np.random.uniform(0, 7, 150)
    ax.scatter(rand_x, rand_y, c='blue', s=15)

    # --- Draw grid lines ---
    ax.set_facecolor("#cfd8dc")  # light gray-blue
    for x in np.linspace(0, 14, 4):
        ax.axvline(x, color='k', linewidth=0.5)
    for y in np.linspace(0, 7, 4):
        ax.axhline(y, color='k', linewidth=0.5)

    # --- Plot fixed nodes with labels ---
    for node in fixed_nodes:
        ax.scatter(node['x'], node['y'], c='black', s=40, zorder=3)
        ax.text(node['x'] + 0.2, node['y'],
                f"{node['name']}({node['x']}, {node['y']})",
                fontsize=9,
                bbox=dict(facecolor='white', alpha=0.6, edgecolor='none'))

    # --- Vicinity circles for A and B ---
    for node_name in ['A', 'B']:
        n = next(item for item in fixed_nodes if item['name'] == node_name)
        ax.add_patch(plt.Circle((n['x'], n['y']), 2, color='black', fill=False,
                                linestyle='--', label=f"{node_name}'s first vicinity"))
        ax.add_patch(plt.Circle((n['x'], n['y']), 4, color='black', fill=False,
                                linestyle=':', label=f"{node_name}'s second vicinity"))

    # --- Arrow and labels like your reference image ---
    arrow_start = (0.5, 6.8)
    arrow_end = (2, 5.8)
    ax.annotate('', xy=arrow_end, xytext=arrow_start,
                arrowprops=dict(facecolor='black', shrink=0.05, width=1, headwidth=8))
    ax.text(0.3, 7.0, 'a', fontsize=10, fontweight='bold')
    ax.text(2.1, 5.9, 'b', fontsize=10, fontweight='bold')

    ax.set_xlabel("distance (m)")
    ax.set_ylabel("distance (m)")
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7)
    ax.legend()
    ax.set_title("Node Positions with Vicinity Ranges + Grid + Arrow")

    img_io = io.BytesIO()
    plt.savefig(img_io, format='png', bbox_inches='tight')
    img_io.seek(0)
    plt.close()

    return send_file(img_io, mimetype='image/png')

if __name__ == '__main__':
    app.run(debug=True)
