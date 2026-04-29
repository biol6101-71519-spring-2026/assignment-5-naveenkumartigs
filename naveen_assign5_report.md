Phylogenetic Analysis Report

Naveen kumar : 04282026

1. Dataset Description

This study analyzed three protein-coding genes (cyp450, hsp70, and wsp) from multiple taxa to infer evolutionary relationships. The dataset was processed using a Snakemake workflow and included sequence alignment, trimming, and phylogenetic inference under different models.

one small outlayer i kept: wsp gene its a wolbachia endosymbiont surface gene. 

2. Methods Overview

Sequences were aligned using MAFFT and trimmed with TrimAl to improve alignment quality. Gene trees were inferred using IQ-TREE with ModelFinder and 1000 ultrafast bootstrap replicates.

Two phylogenetic strategies were applied:

Concatenation (Supermatrix approach): A combined alignment was used to infer a single maximum-likelihood tree in IQ-TREE.
Coalescent approach: Individual gene trees were used to infer a species tree using ASTRAL, which accounts for gene tree discordance.

Tree similarity was quantified using the Robinson–Foulds (RF) distance.

3. Key Results

The comparison between the two phylogenetic methods showed:

RF distance = 32 / 72

This indicates moderate topological disagreement between the concatenation and coalescent trees.

Both methods recovered broadly similar higher-level relationships, but differences were observed in internal branching patterns, suggesting conflict among gene trees.

4. Concordance and Discordance

Gene trees showed variation in topology across loci, indicating gene tree discordance. This likely reflects evolutionary processes such as incomplete lineage sorting or locus-specific evolutionary histories.

As a result:

The concatenation method may overestimate support by assuming a single shared evolutionary history.
The coalescent method better accommodates gene tree heterogeneity.
5. Method Evaluation

The concatenation approach provides strong resolution but assumes all genes share the same evolutionary history, which may not hold in this dataset.

In contrast, the coalescent-based ASTRAL method is more appropriate, as it explicitly models gene tree discordance and produces a more realistic species-level phylogeny under conditions of incomplete lineage sorting.

6. Challenges and Solutions
Software issues (IQ-TREE, ete3, matplotlib): resolved using proper conda environments.
Qt display errors on HPC: fixed by using Matplotlib Agg backend.
Snakemake file/path mismatches: corrected by standardizing input/output definitions.
ASTRAL input formatting issues: resolved by ensuring valid concatenation of gene trees.
7. Conclusion

Both phylogenetic approaches produced broadly similar but not identical trees. The RF distance of 32/72 indicates moderate discordance between methods.

Overall, the coalescent-based ASTRAL method provides a more biologically realistic reconstruction for this dataset due to its ability to account for gene tree heterogeneity.
