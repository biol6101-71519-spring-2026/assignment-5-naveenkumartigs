from ete3 import Tree
import glob

trees = glob.glob("results/trees/individual/*.treefile")

species_tree = Tree(snakemake.input[0])

matches = 0

for tfile in trees:
    t = Tree(tfile)
    rf, max_rf, *_ = t.robinson_foulds(species_tree, unrooted_trees=True)
    if rf < max_rf * 0.3:
        matches += 1

with open(snakemake.output[0], "w") as f:
    f.write(f"Concordant gene trees: {matches}/{len(trees)}\n")
