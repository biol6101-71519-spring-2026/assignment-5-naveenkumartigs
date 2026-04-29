#!/usr/bin/env python3

import matplotlib
matplotlib.use("Agg")  # IMPORTANT for HPC (no GUI backend)

import matplotlib.pyplot as plt
from ete3 import Tree

# -----------------------
# Load inputs (FIXED NAMES)
# -----------------------
species_tree = Tree(snakemake.input.coalescent, format=1)
concat_tree = Tree(snakemake.input.concat, format=1)

# -----------------------
# Extract leaf labels
# -----------------------
def get_leaves(tree):
    return ", ".join(sorted([leaf.name for leaf in tree.iter_leaves()]))

species_leaves = get_leaves(species_tree)
concat_leaves = get_leaves(concat_tree)

# -----------------------
# Create figure (NO Qt)
# -----------------------
fig, ax = plt.subplots(figsize=(12, 6))

ax.set_title("Tree Comparison: Coalescent vs Concatenated", fontsize=14)

ax.text(0.05, 0.75, "Coalescent (ASTRAL) Tree:", fontsize=12, weight="bold")
ax.text(0.05, 0.65, species_leaves, fontsize=9, wrap=True)

ax.text(0.05, 0.45, "Concatenated (IQ-TREE) Tree:", fontsize=12, weight="bold")
ax.text(0.05, 0.35, concat_leaves, fontsize=9, wrap=True)

# Optional RF distance display
with open(snakemake.input.rf) as f:
    rf_text = f.read().strip()

ax.text(0.05, 0.15, "RF Distance:", fontsize=12, weight="bold")
ax.text(0.05, 0.05, rf_text, fontsize=10)

ax.axis("off")

plt.tight_layout()
plt.savefig(snakemake.output[0])
plt.close()

print("Visualization completed successfully.")