import json
import matplotlib.pyplot as plt


def plot_accuracy_comparison(results_path="benchmarks/results.json", output_path="plots/reasoning_improvement.png"):
    """Create a bar chart comparing accuracy of single-pass vs reflexive inference.
    
    Args:
        results_path: Path to the results JSON file
        output_path: Path to save the output image
    """
    # Load results
    with open(results_path, "r") as f:
        results = json.load(f)
    
    # Extract accuracy values
    basic_accuracy = results["basic_agent"]["accuracy"]
    reflexive_accuracy = results["reflexive_agent"]["accuracy"]
    
    # Create bar chart
    fig, ax = plt.subplots(figsize=(8, 6))
    
    agents = ["Single-Pass\n(Basic)", "Reflexive"]
    accuracies = [basic_accuracy, reflexive_accuracy]
    colors = ["#3498db", "#2ecc71"]
    
    bars = ax.bar(agents, accuracies, color=colors, alpha=0.8, edgecolor="black", linewidth=1.5)
    
    # Add value labels on bars
    for bar, acc in zip(bars, accuracies):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{acc:.1%}',
                ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    # Customize plot
    ax.set_ylabel("Accuracy", fontsize=12, fontweight='bold')
    ax.set_title("Reasoning Performance: Single-Pass vs Reflexive Inference", 
                 fontsize=14, fontweight='bold', pad=20)
    ax.set_ylim([0, max(accuracies) * 1.2])
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.set_axisbelow(True)
    
    # Add improvement annotation
    improvement = results["improvement"]["accuracy_improvement"]
    if improvement > 0:
        ax.text(0.5, max(accuracies) * 1.1, 
                f'Improvement: +{improvement:.1%}',
                ha='center', fontsize=11, style='italic',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    plt.tight_layout()
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print(f"Plot saved to {output_path}")


if __name__ == "__main__":
    plot_accuracy_comparison()

