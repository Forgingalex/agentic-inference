import json
import matplotlib.pyplot as plt
import os

def plot_research_comparison(results_path="benchmarks/results.json", output_path="plots/research_graph.png"):
    """
    generates a publication-quality visualization comparing accuracy and computational cost.
    style: minimalist, high-contrast, formatted for academic review.
    """
    if not os.path.exists(results_path):
        print(f"Error: {results_path} not found.")
        return

    with open(results_path, "r") as f:
        data = json.load(f)

    # data extraction
    labels = ['Baseline', 'Reflexive']
    accuracies = [data["baseline_accuracy"] * 100, data["reflexive_accuracy"] * 100]
    steps = [data["baseline_avg_steps"], data["reflexive_avg_steps"]]
    model_name = data["model"]

    # settings for look
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.labelsize": 10,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        "figure.dpi": 300
    })

    # create figure with two subplots (accuracy and inference Steps)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))

    # plot 1: Accuracy (%)
    colors = ['#555555', '#222222'] # grayscale/dark-scale for printing
    ax1.bar(labels, accuracies, color=colors, width=0.5, edgecolor='black', linewidth=1)
    ax1.set_title("Task Accuracy", fontweight='bold')
    ax1.set_ylabel("Success Rate (%)")
    ax1.set_ylim(0, 100)
    ax1.yaxis.grid(True, linestyle='--', alpha=0.5)
    
    # Annotate accuracy percentages
    for i, v in enumerate(accuracies):
        ax1.text(i, v + 2, f"{v:.1f}%", ha='center', fontweight='bold')

    # plot 2: Computational Overhead (Avg Steps)
    ax2.bar(labels, steps, color=colors, width=0.5, edgecolor='black', linewidth=1)
    ax2.set_title("Inference Latency", fontweight='bold')
    ax2.set_ylabel("Avg. Inference Steps")
    ax2.set_ylim(0, max(steps) * 1.5)
    ax2.yaxis.grid(True, linestyle='--', alpha=0.5)

    # annotate step counts
    for i, v in enumerate(steps):
        ax2.text(i, v + 0.05, f"{v:.2f}x", ha='center', fontweight='bold')

    # general styling for both subplots
    for ax in [ax1, ax2]:
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.set_xlabel("Agent Configuration")

    plt.suptitle(f"Agentic Reasoning Benchmark: {model_name.upper()}", 
                 fontsize=14, fontweight='bold', y=1.05)
    
    plt.tight_layout()
    
    # save the file
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path, bbox_inches='tight')
    print(f"Publication-ready graph persisted to: {output_path}")

if __name__ == "__main__":
    plot_research_comparison()