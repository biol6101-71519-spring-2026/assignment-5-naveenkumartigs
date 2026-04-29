from ete3 import Tree

# Load trees
species_tree = Tree(snakemake.input.coalescent, format=1)
concat_tree = Tree(snakemake.input.concat, format=1)

# Compute RF distance (unrooted safe)
rf, max_rf, *_ = species_tree.robinson_foulds(
    concat_tree,
    unrooted_trees=True
)

# Write output
with open(snakemake.output[0], "w") as f:
    f.write(f"RF distance: {rf}\n")
    f.write(f"Max RF: {max_rf}\n")
    f.write(f"Normalized RF: {rf/max_rf if max_rf else 0}\n")
