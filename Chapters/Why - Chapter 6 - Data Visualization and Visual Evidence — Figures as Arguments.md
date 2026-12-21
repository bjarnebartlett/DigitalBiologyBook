# **\*\*\*** The chapter started by Claude on November 30th, 2026, with the following prompt seed:  I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:

# Chapter IF: Data Visualization and Visual Evidence: Figures as Arguments

1. # Heatmaps

2. # Volcano plots

3. # Genome browsers

4. # UMAP

5. # PCA

6. # Phylogenetic trees

7. # Network graphs

8. # Dimensionality reduction visualizations

# Please provide references.

Claude left this message when done:

I've written the chapter: [Chapter I F: Figures as Arguments](https://claude.ai/artifact/SkW7doadQnvGW1T7qHDbiY). You can edit it directly or leave comments, and it exports to Word or PDF.

It has an introduction, a section for each of your eight topics with a short checklist for readers, a summary table, six exercises and about 100 references in APA style. I put PCA before UMAP because most UMAP pipelines start from a PCA.

I wrote the references from memory and haven't looked any of them up, so check the volume and page numbers against the original papers before the book goes to print.

# \*\*\*

# **Chapter I F: Data Visualization and Visual Evidence — Figures as Arguments**

*Digital Biology* · Nov 30, 2026 · @Bart

## **Introduction: The Figure Is the Claim**

In modern biology, the figure often carries the argument and the text follows it. A reviewer looks at Figure 1 before reading the abstract. A colleague remembers the volcano plot after forgetting the methods. A clinician who will never open the supplementary tables remembers the heatmap with its red and blue blocks. When an experiment produces millions of measurements, few readers can check the numbers themselves. They have to trust a picture that someone else built from those numbers. So every figure in a data-intensive paper is an argument. It makes a claim about the world, it rests on evidence and assumptions, and it can mislead as easily as it can inform.

This chapter treats biological figures as arguments. We look at eight kinds of visualization that dominate genomics, transcriptomics, proteomics, evolutionary biology and systems biology: heatmaps, volcano plots, genome browsers, principal component analysis (PCA), UMAP, phylogenetic trees, network graphs, and the wider family of dimensionality-reduction plots. For each one we ask four questions:

1. **What does it encode?** Which data go to which visual channels (position, length, colour, area, connection)?  
2. **What claim does it support?** What can a careful reader honestly conclude from it?  
3. **What does it hide or invent?** Which decisions made before plotting change the picture, and what patterns can the method produce from noise?  
4. **How should it be built and read?** What practices make the figure a fair piece of evidence?

### **Visual evidence: a short theory**

Three ideas run through the whole chapter. The first is that **visual channels differ in accuracy**. Cleveland and McGill (1984) ranked the perceptual tasks people use to decode quantitative graphics. Position along a common scale is read most accurately. Length, angle, area and colour saturation follow, each less accurately than the last. Munzner (2014) extended this into a general rule: give the most important variable the most accurate channel. Many biological figures break this rule on purpose. A heatmap puts a quantitative value into colour, one of the weakest channels, because colour lets you show thousands of values at once. That trade can be worth making. But the author should make it knowingly, and the reader should know that exact values cannot be read off a heatmap.

The second idea is that **a summary can hide structure that the raw data would show**. Anscombe's quartet (Anscombe, 1973\) and its modern descendant, the Datasaurus Dozen (Matejka & Fitzmaurice, 2017), are sets of data with identical summary statistics but very different shapes. Weissgerber et al. (2015) made the same point for biology: bar graphs of means hide the distribution of the underlying points, so different datasets can look the same. Every figure in this chapter is a summary of some kind. Each has its own version of the quartet problem.

A third idea is specific to computational biology: **the pipeline is part of the figure**. A heatmap depends on normalization, scaling, distance metric and linkage method. A UMAP depends on feature selection, the number of principal components kept, the neighbourhood size and the random seed. A phylogenetic tree depends on the alignment, the substitution model and the rooting. Change any of these and the picture changes, sometimes a lot. An honest figure reports its pipeline. An honest reader asks whether the conclusion survives reasonable changes to it.

### **The figure as a falsifiable statement**

Treating a figure as an argument changes how we make and judge it. A good argument states its claim clearly, presents evidence in proportion to the claim, admits uncertainty, and survives checks against alternatives. A good figure does the same. It has a point that a reader can say in one sentence. It shows the data the point depends on, not only a summary chosen to flatter it. It marks uncertainty with confidence intervals, bootstrap support or replicate points. And it would look different if the claim were false. That last property matters most. If a method can produce the claimed pattern from random data, the figure is not evidence for the claim, however striking it looks.

This standard applies to computed figures as much as to image data. The misuse of image data is already a recognized integrity problem. Bik, Casadevall and Fang (2016) found inappropriately duplicated images in about 4% of more than 20,000 papers they screened. Computed figures are harder to audit than gel images, because the distortion sits in parameter choices rather than in pixels. The rest of this chapter shows where those choices are and how to handle them responsibly.

## **1\. Heatmaps: Colour as Quantity, Order as Hypothesis**

The clustered heatmap is probably the most recognizable image of postgenomic biology. Weinstein (2008) called it a "postgenomic visual icon." Its modern form became standard with Eisen et al. (1998). They paired hierarchical clustering of genes and samples with a red–green colour display of microarray expression ratios. Its roots go back further, to shaded similarity matrices and Sneath's numerical taxonomy (Wilkinson & Friendly, 2009). A heatmap is a matrix: rows are features (genes, proteins, CpG sites), columns are samples or conditions, and each cell's colour encodes a value.

### **What the heatmap argues**

A clustered heatmap makes two claims at once, and they should be judged separately. The first is about **values**: gene *X* is higher in sample *A* than in sample *B*. The second is about **structure**: these genes behave as a module, and these samples form groups. The dendrograms on the margins and the row and column order carry the structural claim. That order is not in the data. Clustering imposes it. Hierarchical clustering always returns a tree, even for random data. A dendrogram therefore shows that the algorithm ran, not that groups exist.

### **Decisions that change the picture**

At least five choices made before plotting shape a heatmap:

* **Normalization and transformation.** Raw RNA-seq counts, log-transformed counts and variance-stabilized values give very different heatmaps. Without a log or similar transform, a few highly expressed genes dominate the colour scale.  
* **Scaling.** Row z-scoring (centring each gene and dividing by its standard deviation) shows relative patterns across samples but removes absolute level. A gene that barely varies around a mean of 2 counts can look as dramatic as one that varies between 10 and 10,000. Readers need to know whether rows were scaled.  
* **Feature selection.** Most published heatmaps show a subset of genes, often the "top differentially expressed genes" between the groups shown. This creates circularity. If genes are chosen because they separate group A from group B, a heatmap of those genes will separate A from B by construction. Such a heatmap illustrates a result; it does not confirm it.  
* **Distance and linkage.** Euclidean distance groups features with similar magnitudes. Correlation distance groups features with similar shapes. Complete, average and Ward linkage produce different trees from the same distances.  
* **Colour mapping.** The choice of palette and the clipping of extreme values decide which differences the eye notices.

### **Colour is a weak channel, so use it carefully**

Colour is low on Cleveland and McGill's accuracy ranking, and colour scales add their own problems. Rainbow (jet) colour maps are not perceptually uniform. They create sharp bands where the data change smoothly and hide real gradients elsewhere (Borland & Taylor, 2007; Crameri, Shephard & Heron, 2020). The original red–green palette of Eisen et al. cannot be read by roughly 8% of men with red–green colour-vision deficiency (Wong, 2011). Good practice is now settled:

* Use a **sequential** palette (for example viridis) for data with a natural zero or a single direction, such as expression level or methylation fraction.  
* Use a **diverging** palette (for example blue–white–red) for data with a meaningful midpoint, such as log fold change or z-scores. Centre the palette exactly on that midpoint.  
* Show the colour key with units, and say whether extreme values were clipped (for example, z-scores capped at ±3). Clipping is often sensible, but undisclosed clipping hides outliers.  
* Check the figure in greyscale and with a colour-blindness simulator.

Gehlenborg and Wong (2012) give a short guide to mapping quantitative data to colour that suits biological figures well.

### **Making the structural claim testable**

If the heatmap's argument is that samples form groups, the figure should carry evidence for that. Options include bootstrap support for dendrogram branches, which the R package pvclust provides (Suzuki & Shimodaira, 2006). Another is silhouette widths (Rousseeuw, 1987), and another is consensus clustering across resamples (Monti et al., 2003). Annotation bars above the columns, showing batch, sex, sequencing date and condition, are one of the most useful additions. They let a reader see at once whether the main split follows biology or a technical variable. Batch effects are common in high-throughput data and can drive clustering (Leek et al., 2010). An unannotated heatmap leaves the reader unable to check for them.

Tools such as ComplexHeatmap (Gu, Eils & Schlesner, 2016\) make it easy to add annotation tracks, split rows by known groups, and combine several heatmaps aligned on shared rows. Splitting by a known variable rather than by clustering changes the claim from "the data find these groups" to "here is how these known groups differ." That claim is often more honest.

***Reading checklist: heatmaps** Was the data transformed or row-scaled? How were the rows chosen, and could that choice create the pattern? What distance and linkage were used? Is the palette perceptually uniform and centred correctly? Are batch and other technical variables shown? Is there any measure of cluster stability?*

## **2\. Volcano Plots: Effect Size Against Evidence**

A volcano plot is a scatter plot with one point per feature, usually a gene or protein, from a differential analysis. The x-axis shows effect size, usually log₂ fold change between two conditions. The y-axis shows statistical evidence, usually −log₁₀ of the p-value or adjusted p-value. Features with large changes and strong evidence rise into the upper-left and upper-right "plumes," which give the plot its name. The format became common in the microarray era (Cui & Churchill, 2003; Li, 2012\) and is now standard for RNA-seq, proteomics and metabolomics.

### **What the volcano plot argues**

The volcano plot is valuable because it puts two different questions on one picture. One question is *how big* a change is. The other is *how sure* we are that it is not zero. A tiny but very consistent change can have a very small p-value. A large change measured in noisy, few-replicate data can have a large one. Neither number alone ranks features well, and the volcano plot lets the reader see both. Its implicit argument is: *these highlighted features changed by a biologically meaningful amount, and the evidence for the change is strong.*

### **Decisions that change the picture**

* **Raw or adjusted p-values.** A study testing 20,000 genes at p \< 0.05 expects about 1,000 false positives under the global null. The y-axis or the significance threshold should use multiple-testing correction, usually the Benjamini–Hochberg false discovery rate (Benjamini & Hochberg, 1995). If the y-axis shows raw p-values but colouring uses adjusted values, say so. Otherwise readers will match the horizontal line to the wrong quantity.  
* **Fold-change thresholds.** The vertical lines at, say, \|log₂FC\| \= 1 are conventions, not biology. Filtering on a fold-change cut-off *after* testing against zero does not control error rates for the claim "the change exceeds this threshold." McCarthy and Smyth (2009) introduced TREAT to test against a threshold directly. DESeq2 supports the same through its lfcThreshold argument (Love, Huber & Anders, 2014).  
* **Fold-change estimates for low counts.** Genes with very few reads produce extreme, noisy fold changes. Shrinkage estimators such as apeglm (Zhu, Ibrahim & Love, 2019\) pull these toward zero. They give a more honest x-axis and remove the false "wings" of low-count genes.  
* **The unit of replication.** In single-cell data, treating each cell as an independent replicate inflates significance a great deal. Squair et al. (2021) showed that methods ignoring variation between biological replicates produce hundreds of false discoveries. Pseudobulk approaches, which aggregate cells within each sample, performed much better. A volcano plot from such an analysis can look striking while resting on pseudoreplication.  
* **Axis truncation and p-value floors.** Very small p-values are sometimes reported as zero and then plotted at an arbitrary ceiling. A wall of points at the top of the plot is often a numerical artefact.

### **Labelling and selective emphasis**

Authors usually label a few points by name. Those labels are the most persuasive part of the figure and the least constrained by method. Labelling only the genes that fit a favoured story, while leaving equally extreme genes unnamed, is a quiet form of cherry-picking. A fairer approach labels by a stated rule, such as the top *n* by adjusted p-value or all features passing both thresholds. Tools such as EnhancedVolcano (Blighe, Rana & Lewis, 2018\) help with this. Hypothesis-driven labels, such as genes in a pathway named in advance, are fine if the rule is stated.

### **Complements and alternatives**

The MA plot (log fold change against mean expression) shows whether fold changes depend on expression level, a common sign of normalization problems. A histogram of p-values is a quick diagnostic. Under a well-behaved analysis it is flat with a spike near zero; other shapes suggest a misspecified model (Breheny, Stromberg & Lambert, 2018). For a figure-as-argument, the volcano plot is a good overview, but it should not be the only evidence. Key genes deserve a plot of per-replicate values so readers can see the variation behind the p-value.

***Reading checklist: volcano plots** Are p-values adjusted, and is that clear? How were thresholds chosen, and were they tested directly? Were fold changes shrunk? What is the unit of replication? How were labelled points chosen?*

## **3\. Genome Browsers: Evidence in Coordinates**

Genome browsers show data where it sits on a reference sequence. Their design has hardly changed since the human genome draft. A horizontal axis of genomic coordinates runs across the screen, with stacked **tracks** beneath it: gene models, conservation scores, read alignments, coverage, ChIP-seq peaks, variants, chromatin contacts. The UCSC Genome Browser (Kent et al., 2002), Ensembl (Hubbard et al., 2002; Harrison et al., 2024\) and GBrowse (Stein et al., 2002\) set the pattern. Desktop and web tools then brought it to individual labs: the Integrative Genomics Viewer (IGV; Robinson et al., 2011; Thorvaldsdóttir, Robinson & Mesirov, 2013\) and JBrowse (Buels et al., 2016; Diesh et al., 2023).

### **Why the browser is different**

The other figures in this chapter summarize. The genome browser comes closest to showing raw evidence. A screenshot of reads piled over a variant, with the alternative allele in a quarter of them, is something a reader can inspect directly. They can see strand balance, base quality, mapping quality and whether the variant sits near the ends of reads. For this reason IGV screenshots became a standard way to review candidate variants, both in research and in clinical pipelines (Robinson et al., 2017). The browser lets a reader **go back from a summary to its evidence**. A good figure based on a browser view uses that strength.

### **What the browser can still hide**

A browser screenshot is still a set of choices:

* **Region and zoom.** Authors choose the window. A peak that looks sharp at 2 kb can be one of thousands of similar bumps at 200 kb. Showing a wider context, or a genome-wide summary such as a metaplot or aggregate profile, guards against the anecdotal example.  
* **Track scaling.** Coverage tracks are often autoscaled independently. Two samples can then look equally enriched when one has ten times the signal of the other. When tracks are compared, they should share a y-axis range, and the range should be printed on each track.  
* **Normalization.** Coverage depends on sequencing depth. Tracks should be normalized (for example, counts per million or reference-adjusted for spike-ins) before they are compared visually.  
* **Reference and mappability.** Reads in repetitive or poorly assembled regions may be missing or wrongly placed, which produces apparent gaps or pile-ups. Mappability and blacklist tracks help readers spot these artefacts (Amemiya, Kundaje & Boyle, 2019). The choice of reference assembly matters as well. The telomere-to-telomere assembly CHM13 (Nurk et al., 2022\) and the human pangenome reference (Liao et al., 2023\) show regions and variation that GRCh38 handles badly.  
* **Representative examples.** "A representative locus" is a claim of typicality. Readers should be told how the example was chosen, and ideally shown more than one.

### **Beyond the linear track**

Some data do not fit a single horizontal axis. Splicing is shown with Sashimi plots (Katz et al., 2015), which draw arcs between exons weighted by junction-spanning reads. Chromatin conformation (Hi-C) data are matrices of contacts between positions, shown as triangular heatmaps in tools such as Juicebox (Durand et al., 2016\) and HiGlass (Kerpedjiev et al., 2018). Whole-genome structural rearrangements are often shown as circular plots with Circos (Krzywinski et al., 2009). Circos plots look striking, but they use angle and arc length, which are hard to read precisely. Nusrat, Harbig and Gehlenborg (2019) survey the tasks genomic visualizations must support and the techniques that suit each one.

***Reading checklist: genome browsers** How was the locus chosen, and is it typical? Do compared tracks share a y-scale, and are they normalized? Which reference assembly was used? Are mappability problems visible? Is there a genome-wide summary to go with the anecdote?*

## **4\. PCA: The Honest Projection, and Its Limits**

We cover PCA before UMAP because most single-cell UMAP pipelines start from a PCA. Principal component analysis goes back to Pearson (1901) and Hotelling (1933). It finds orthogonal directions, the principal components, along which the data vary most. The first component captures the largest share of variance, the second the largest share of what remains, and so on. Projecting samples onto the first two components gives the familiar PCA scatter plot. Jolliffe and Cadima (2016) give a modern review, and Ringnér (2008) and Lever, Krzywinski and Altman (2017) give short introductions for biologists.

### **Why PCA is the honest default**

PCA has properties that make it a trustworthy piece of visual evidence. It is a **linear** projection, so distances in the plot are faithful, if partial, shadows of distances in the full data. It is **deterministic**: the same data give the same plot, apart from the sign of each axis. It reports **how much it shows**, because each component explains a known fraction of total variance. Those percentages belong on the axis labels. A PCA plot whose first two components explain 60% of variance is a fair summary of the data. One whose components explain 4% and 3% shows only a small slice of the variation, and its structure may not represent the whole. A **loadings** plot shows which features drive each component, so the axes can be interpreted.

These properties make PCA the right first plot for quality control. If samples split along PC1 by sequencing batch, processing date or RNA quality rather than by treatment, that is critical information. It often matters more than any downstream result (Leek et al., 2010).

### **What PCA can invent or hide**

* **Variance is not importance.** PCA finds the directions of greatest variance, which may be technical. A biologically decisive but subtle signal can sit in PC7.  
* **Scaling decides the answer.** PCA on unscaled data is dominated by high-variance features. PCA on standardized data gives every feature equal weight, including noisy ones. Neither is "correct." The choice should be reported.  
* **Linearity.** Curved structures, such as a differentiation trajectory or a cell cycle, are flattened and can overlap in a linear projection.  
* **Patterns from population structure.** In population genetics, PCA of genotype data is a central tool (Patterson, Price & Reich, 2006; Price et al., 2006). Novembre et al. (2008) showed that PCA of European genotypes closely mirrors the map of Europe. But PCA patterns also need care. Novembre and Stephens (2008) showed that spatially structured data with no real migration pulses can produce regular, wave-like patterns that look like signs of historical events. McVean (2009) showed that the projection reflects average coalescence times, so sample composition shapes the picture: oversampling one population moves the axes. Elhaik (2022) argued that PCA results in population genetics can be manipulated by choosing which populations and samples to include, and that many published conclusions are therefore fragile. Not everyone agrees with how far that critique goes. But it is a useful warning that the sampling design is part of the figure.

### **Making PCA plots fair**

Label axes with variance explained. Report scaling and feature selection. Colour points by both the biological variable and the main technical variables, in separate panels if needed. Look beyond PC1 and PC2, using a scree plot to show how variance falls across components. When claiming that groups separate, give a quantitative measure, such as a PERMANOVA test on the distance matrix (Anderson, 2001), rather than relying on the eye.

***Reading checklist: PCA** What fraction of variance do the shown components explain? Were data scaled? Which features were included? Do technical variables follow the main axes? How were samples chosen?*

## **5\. UMAP: The Persuasive Map**

Uniform Manifold Approximation and Projection (UMAP; McInnes, Healy & Melville, 2018\) is a nonlinear method for embedding high-dimensional data in two or three dimensions. Becht et al. (2019) showed its value for single-cell data, and within a few years it had largely replaced t-SNE as the standard picture of single-cell RNA-seq. A typical single-cell paper opens with a UMAP: tens of thousands of cells as coloured islands, each island labelled with a cell type. It may be the most persuasive figure in current biology. It is also one of the easiest to over-read.

### **How UMAP works, briefly**

UMAP builds a weighted graph of each point's *k* nearest neighbours in the high-dimensional space; in single-cell work this is usually the space of the top principal components. It then searches for a low-dimensional layout whose own neighbour graph matches the first, using attractive forces between neighbours and repulsive forces between non-neighbours. Its main parameters are n\_neighbors, which trades local against global structure, and min\_dist, which controls how tightly points pack. Choices made upstream, such as normalization, highly variable gene selection and the number of PCs, also shape the result.

### **What UMAP preserves, and what it does not**

UMAP is designed to preserve **local neighbourhoods**: cells that are close in the plot were usually close in the original space. It does **not** reliably preserve:

* **Distances between clusters.** Two islands far apart in a UMAP are not necessarily more different than two that sit nearby. Inter-cluster gaps are strongly affected by repulsion and initialization.  
* **Cluster sizes and densities.** UMAP tends to even out density. A tight, homogeneous population and a diffuse, heterogeneous one can look the same size. Narayan, Berger and Cho (2021) introduced densMAP and den-SNE, which add density preservation, to address this.  
* **Global structure.** Kobak and Linderman (2021) showed that much of UMAP's apparent advantage over t-SNE in global structure came from its default initialization (a spectral layout), not from the algorithm itself. With the same initialization, t-SNE preserved global structure about as well.

Chari and Pachter (2023) made the strongest critique. Measuring distortion across many datasets, they found that 2D embeddings from t-SNE and UMAP substantially distort high-dimensional neighbourhoods. Their sharpest demonstration was to make UMAP-like embeddings arrange data into an arbitrary shape (an elephant) while preserving local structure about as well as UMAP did. Their conclusion was that these maps support little quantitative interpretation. Other researchers have answered that the embeddings remain useful for exploration and communication when read only for what they preserve. That is where a consensus is forming: use UMAP as a **map for navigation**, not as a **measurement instrument**.

### **UMAP as a figure-as-argument**

The main risk with UMAP is that clustering and embedding confirm each other. Analysts often cluster cells (for example with Leiden on the same *k*\-NN graph), colour the UMAP by those clusters, and present the clean separation as evidence that the clusters are real. But the clusters and the embedding come from the same graph, so their agreement is close to built in. Evidence for a cell type must come from outside the picture: marker genes with known biology, reproducibility across samples and donors, validation by another method such as in situ hybridization or flow cytometry, or held-out data.

Similar care applies to trajectories. A continuous "bridge" of cells between two islands is often read as a differentiation path. Bridges can come from doublets, ambient RNA or a smooth technical gradient as well as from real transitions. Trajectory claims are stronger when they rest on dedicated methods such as PAGA (Wolf et al., 2019\) or RNA velocity (La Manno et al., 2018), and on experimental lineage evidence, than on the shape of the embedding.

### **Good practice**

* State all parameters, the random seed and the upstream pipeline.  
* Show that the main conclusions survive several seeds and reasonable n\_neighbors values.  
* Remove or de-emphasize axis tick values; UMAP coordinates have no units, and showing them suggests otherwise.  
* Colour by technical covariates (sample, batch, number of genes detected, mitochondrial fraction) as well as biology.  
* Plot gene expression on the embedding with a sequential palette, and draw high-expressing cells on top or in a random order so that plotting order does not create false patterns.  
* Back every quantitative claim with analysis in the original space, never with distances in the UMAP.

  ***Reading checklist: UMAP** Is the claim about local neighbourhoods (fair) or about distances, sizes or global layout (unreliable)? Were the clusters defined on the same graph as the embedding? Is there validation outside the embedding? Is the picture stable across seeds and parameters?*

## **6\. Dimensionality Reduction Visualizations: A Family of Compromises**

PCA and UMAP are two members of a larger family. Every method that draws high-dimensional data on a flat page must lose information. The **Johnson–Lindenstrauss** lemma shows why. Keeping all pairwise distances among *n* points within a small error generally needs on the order of log *n* dimensions, and for real datasets that is far more than two. On a flat page, something has to give. Each method chooses what to keep. Choosing a method is choosing which distortion you can live with, and a reader needs to know which choice was made.

### **The main methods and what they keep**

| Method | Type | Mainly preserves | Typical biological use | Main caution |
| :---- | :---- | :---- | :---- | :---- |
| PCA (Pearson, 1901; Hotelling, 1933\) | Linear | Global variance; large distances | QC, batch detection, population structure | Misses nonlinear structure; driven by high-variance features |
| MDS / PCoA (Torgerson, 1952; Gower, 1966\) | Linear on a chosen distance | Pairwise distances in the chosen metric | Microbiome beta diversity (e.g., UniFrac) | Result depends heavily on the distance metric |
| Isomap (Tenenbaum, de Silva & Langford, 2000\) | Nonlinear, geodesic | Distances along the manifold | Continuous processes | Sensitive to noise and short-circuit edges |
| LLE (Roweis & Saul, 2000\) | Nonlinear, local | Local linear reconstructions | Early manifold learning | Unstable on noisy data |
| t-SNE (van der Maaten & Hinton, 2008\) | Nonlinear, neighbour-based | Local neighbourhoods | Single-cell, cytometry | Gaps and sizes not meaningful; perplexity-dependent |
| UMAP (McInnes et al., 2018\) | Nonlinear, graph-based | Local neighbourhoods, some coarse structure | Single-cell atlases | As t-SNE; global layout depends on initialization |
| Diffusion maps (Coifman & Lafon, 2006; Haghverdi, Buettner & Theis, 2015\) | Nonlinear, diffusion | Continuous transitions | Developmental trajectories | Needs tuning; branches can be hard to read |
| PHATE (Moon et al., 2019\) | Nonlinear, diffusion potential | Local and global transitions | Trajectories, branching | Smooths away rare populations |
| Learned latent spaces (e.g., scVI; Lopez et al., 2018\) | Deep generative model | Model-defined structure, batch-corrected | Integration of many datasets | Model assumptions shape the space; usually then drawn with UMAP |

### **Parameters are part of the result**

Nonlinear methods have parameters that change the picture a lot. Wattenberg, Viégas and Johnson (2016) showed interactively that t-SNE can create clusters from uniform noise at low perplexity, and that cluster sizes and gaps change with perplexity. Kobak and Berens (2019) gave practical recipes for single-cell t-SNE: PCA initialization, perplexity scaled to the data size, and exaggeration to bring out coarse structure. Their recipes improve the reproducibility and global accuracy of these plots. The general lesson is that a single run with default parameters is one sample from a distribution of possible pictures. Robust conclusions are the ones that hold across that distribution.

### **Measuring distortion instead of guessing**

Because the eye cannot tell how faithful an embedding is, quantitative checks help. Common measures include **trustworthiness and continuity** (how far neighbours in the plot were neighbours in the original space, and the reverse), **k-NN preservation**, and correlation between original and embedded distances. Heiser and Lau (2020) built a framework for comparing methods on local and global structure preservation in single-cell data. They found clear trade-offs: no method did best on both. Nguyen and Holmes (2019) give ten practical tips. These include choosing the method to match the question, checking the stability of results, and showing uncertainty rather than drawing a single point estimate.

### **A rule for argument**

Use a dimensionality reduction plot to **show** a structure that has been **established** in the original space. Use it to **generate** hypotheses, then test them elsewhere. Do not use it to **prove** a structure by pointing at the picture. The figure caption should say which method was used, with what parameters, on which features, and what kind of structure the method can be trusted to show.

## **7\. Phylogenetic Trees: Diagrams of History**

A phylogenetic tree is a hypothesis about history: the pattern of descent connecting a set of sequences, genes or organisms. Darwin's only figure in *On the Origin of Species* (1859) was a branching diagram, and trees remain the main visual language of evolutionary biology. Today they are also used in epidemiology. Real-time pathogen phylogenies such as those on Nextstrain (Hadfield et al., 2018\) influenced public-health decisions during the COVID-19 pandemic. A tree is one of the few figures in biology that is read by both specialists and the public, so how it is drawn has unusual consequences.

### **What a tree encodes, and what it does not**

In a tree, the meaning lies in the **topology** (which tips share a more recent common ancestor) and, in a phylogram, in **branch lengths** (expected substitutions per site, or time in a dated tree). Several visual features carry **no** meaning, yet readers interpret them anyway:

* **Tip order.** Each internal node can be rotated without changing the tree. The left-to-right or top-to-bottom order of tips is arbitrary. Reading a tree as a ladder from "primitive" to "advanced" taxa, often with humans at the end, is a well-documented misconception (Baum, Smith & Donovan, 2005; Gregory, 2008; Omland, Cook & Crisp, 2008).  
* **Tip proximity.** Two tips drawn next to each other are not necessarily close relatives. Relatedness is read from the most recent common ancestor, not from distance on the page.  
* **Branch length in a cladogram.** Many trees are drawn with equal or arbitrary branch lengths. The caption should say whether lengths mean anything.

The **root** is another choice that changes the story. Most tree-building methods produce unrooted trees, which are rooted afterwards with an outgroup, a molecular clock or midpoint rooting. A different root changes which groups look like ancestors and which look derived.

### **Showing uncertainty**

A single tree drawn with clean lines suggests certainty that rarely exists. Felsenstein (1985) introduced bootstrap support for clades. Bayesian posterior probabilities and fast approximations such as ultrafast bootstrap (Minh, Nguyen & von Haeseler, 2013; Hoang et al., 2018\) are now standard. Support values should be shown at nodes, and the caption should give their meaning and thresholds, since bootstrap proportions and posterior probabilities are not on the same scale. Better still, uncertainty can be shown directly. DensiTree (Bouckaert, 2010\) overlays many trees from a posterior sample, so poorly resolved regions appear as blur. Dated trees can show confidence intervals on node ages.

### **When a tree is the wrong shape**

Branching trees assume vertical descent. Horizontal gene transfer in bacteria and archaea, hybridization, recombination and incomplete lineage sorting break that assumption (Doolittle, 1999). Phylogenetic networks, such as split networks from SplitsTree (Huson & Bryant, 2006), show conflicting signal as boxes rather than forcing it into one tree. When different genes give different trees, presenting one tree as *the* history is an overstatement. A figure of gene-tree discordance or a network may be the honest alternative.

### **Tools and annotation**

Tools such as iTOL (Letunic & Bork, 2021\) and ggtree (Yu et al., 2017\) attach metadata to trees: geographic origin, host, resistance genes, sampling dates. This turns the tree into a combined figure. As with heatmap annotation bars, the extra layer lets readers test whether the tree's groups follow biology or sampling. Circular layouts save space for large trees but make branch lengths harder to compare, because the eye compares radial lengths less accurately than parallel ones.

***Reading checklist: phylogenetic trees** What data and model produced the tree? How was it rooted? Do branch lengths mean anything, and in what units? Are support values shown and explained? Is the tip order being read as meaningful? Could a network represent the signal better?*

## **8\. Network Graphs: Hairballs and Hubs**

Networks represent biology as relationships: proteins that bind, genes that regulate one another, metabolites linked by reactions, species linked by co-occurrence. The node-link diagram, with circles for entities and lines for relationships, is the default picture. Tools such as Cytoscape (Shannon et al., 2003\) and databases such as STRING (Szklarczyk et al., 2023\) made network figures routine. Barabási and Oltvai (2004) popularized the idea that cellular networks have characteristic architectures, such as hubs and modules, that can be studied as systems.

### **The layout is not the data**

The most important fact about a node-link diagram is that **node positions are usually meaningless**. Force-directed layouts such as Fruchterman–Reingold (1991) place nodes by simulating attraction along edges and repulsion between all nodes. The result depends on the starting positions, the algorithm and the random seed. Two nodes drawn close together may be unconnected, and a node drawn in the centre is not necessarily central in a graph-theoretic sense. This is the network version of the UMAP problem: an attractive layout invites the reader to interpret spatial patterns that the method does not support.

As networks grow past a few hundred nodes, node-link diagrams become "hairballs": dense tangles in which no edge can be followed. Krzywinski et al. (2012) argued that hairballs give an impression of complexity without allowing any specific comparison. They proposed **hive plots**, which place nodes on axes by defined properties (such as degree or function), so that position means something and layouts can be reproduced and compared.

### **What the network argues**

Most network figures make one of three claims:

1. **A specific connection exists.** Protein *A* interacts with *B*. This claim is only as good as the evidence for each edge. Interaction databases combine experimental, predicted and text-mined links of very different reliability. Edge confidence should be shown, for example by line width, or filtered on a stated threshold.  
2. **A node is important.** Hubs and central nodes are often presented as key regulators. Jeong et al. (2001) reported that highly connected yeast proteins were more likely to be essential. But degree also reflects study bias. Well-studied proteins have more recorded interactions simply because more people have looked. A hub in a literature-curated network may be a popular protein rather than a central one.  
3. **The network has a structure.** Modules, scale-free degree distributions or motifs are claims about the whole graph. They need comparison with appropriate random graphs (null models that keep, for example, the degree sequence), not visual impressions. The scale-free claim in particular has been challenged as less common in real networks than once believed (Broido & Clauset, 2019).

### **Choosing a better picture**

For dense networks, an **adjacency matrix**, with rows and columns as nodes and filled cells as edges, is often clearer than a node-link diagram. With a good node order it shows modules as blocks, and it never tangles. Ghoniem, Fekete and Castagliola (2004) found that matrices beat node-link diagrams for many reading tasks once graphs become large or dense, while node-link diagrams remain better for following paths. Other options include showing only the neighbourhood of the nodes the argument concerns; using hierarchical edge bundling (Holten, 2006\) to reduce clutter; and fixing positions by meaning, for instance placing proteins by cellular compartment or pathway step. Gehlenborg et al. (2010) review visualization strategies for omics networks in systems biology.

***Reading checklist: network graphs** What does an edge mean, and how reliable is each one? Is node position meaningful or arbitrary? Is a "hub" just a well-studied gene? Were structural claims tested against a null model? Would a matrix or a focused subnetwork make the argument more clearly?*

## **Conclusion: Building Figures That Can Be Wrong**

The eight kinds of figure in this chapter share a pattern. Each turns data too large to inspect into a picture people can grasp quickly. Each pays for that with choices: of transformation, of features, of parameters, of layout, of colour. Each has a typical way of producing convincing structure from weak or no evidence. Clustering always produces a tree. Volcano plot labels reflect the author's interests. Browser windows are picked by hand. Principal components follow sampling. UMAP islands follow repulsion. Tree tip order invites ladder thinking. Network positions follow a force simulation.

The remedy is not to stop using these figures. They are among the most powerful tools in digital biology. The remedy is to treat each one as an argument that should be open to checking:

| Figure | Fair claim | Common overreach | Key safeguard |
| :---- | :---- | :---- | :---- |
| Heatmap | Relative values across a defined feature set | Clusters as proof of groups; circular feature selection | Annotation tracks; cluster-stability statistics |
| Volcano plot | Effect size and evidence for many features at once | Raw p-values; selective labels; pseudoreplication | FDR control; threshold tests; labels by stated rule |
| Genome browser | Direct evidence at a locus | Cherry-picked loci; mismatched track scales | Shared scales; genome-wide summaries |
| PCA | Main axes of variance; QC | Reading low-variance PCs as the whole story; sampling effects | Variance explained; technical covariates |
| UMAP | Local neighbourhoods | Distances, sizes and gaps as quantities | Validation in original space; parameter robustness |
| Other DR | Method-specific structure | Treating one run as the truth | Distortion metrics; multiple seeds and settings |
| Phylogenetic tree | Topology and branch lengths, with support | Ladder reading; ignoring root and uncertainty | Support values; posterior sets; networks if needed |
| Network graph | Specific, evidenced relationships | Layout as meaning; hubs from study bias | Edge confidence; null models; matrices |

Three habits apply to all of them. First, **write the claim before drawing the figure**, and check that the figure would look different if the claim were false. Second, **publish the pipeline**: code, parameters, seeds and software versions, so the figure can be rebuilt and varied, in line with the FAIR principles for research data (Wilkinson et al., 2016). Third, **show the data behind the summary** wherever space allows, as per-replicate points, raw reads or interactive versions. The best computed figure lets the reader disagree with its author using the same evidence.

In the chapters ahead, as models generate figures and interactive notebooks replace static panels, these habits matter more. The cost of making a beautiful picture has fallen to almost nothing. The cost of making a trustworthy one has not.

### **Exercises**

1. Generate a matrix of 200 × 20 normally distributed random values. Draw a clustered heatmap. Describe the "groups" you see, then explain why they mean nothing. Repeat with pvclust and report the support values.  
2. Take a public RNA-seq dataset with two conditions. Make volcano plots using (a) raw p-values, (b) Benjamini–Hochberg adjusted p-values and (c) shrunken fold changes. How many genes pass \|log₂FC\| \> 1 and the significance threshold in each? Which plot would you publish, and why?  
3. Run UMAP on a single-cell dataset with five random seeds and three n\_neighbors values. Which features of the picture are stable? Write a figure caption that claims only those features.  
4. Find a published phylogeny that places humans at the right-hand end. Rotate its nodes to put humans in the middle without changing the topology. What did the original layout suggest that the data did not?  
5. Download the STRING network for a well-studied protein and for a poorly studied one in the same pathway. Compare their degrees. How much of the difference might be study bias?  
6. Choose a figure from a recent paper in your field. Write its argument in one sentence, list the choices that shaped it, and propose one change that would make it a stronger piece of evidence.

## **References**

* Amemiya, H. M., Kundaje, A., & Boyle, A. P. (2019). The ENCODE Blacklist: Identification of problematic regions of the genome. *Scientific Reports, 9*, 9354\.  
* Anderson, M. J. (2001). A new method for non-parametric multivariate analysis of variance. *Austral Ecology, 26*(1), 32–46.  
* Anscombe, F. J. (1973). Graphs in statistical analysis. *The American Statistician, 27*(1), 17–21.  
* Barabási, A.-L., & Oltvai, Z. N. (2004). Network biology: Understanding the cell's functional organization. *Nature Reviews Genetics, 5*(2), 101–113.  
* Baum, D. A., Smith, S. D., & Donovan, S. S. S. (2005). The tree-thinking challenge. *Science, 310*(5750), 979–980.  
* Becht, E., McInnes, L., Healy, J., Dutertre, C.-A., Kwok, I. W. H., Ng, L. G., Ginhoux, F., & Newell, E. W. (2019). Dimensionality reduction for visualizing single-cell data using UMAP. *Nature Biotechnology, 37*(1), 38–44.  
* Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.  
* Bik, E. M., Casadevall, A., & Fang, F. C. (2016). The prevalence of inappropriate image duplication in biomedical research publications. *mBio, 7*(3), e00809-16.  
* Blighe, K., Rana, S., & Lewis, M. (2018). *EnhancedVolcano: Publication-ready volcano plots with enhanced colouring and labeling* \[R/Bioconductor package\].  
* Borland, D., & Taylor, R. M., II. (2007). Rainbow color map (still) considered harmful. *IEEE Computer Graphics and Applications, 27*(2), 14–17.  
* Bouckaert, R. R. (2010). DensiTree: Making sense of sets of phylogenetic trees. *Bioinformatics, 26*(10), 1372–1373.  
* Breheny, P., Stromberg, A., & Lambert, J. (2018). p-Value histograms: Inference and diagnostics. *High-Throughput, 7*(3), 23\.  
* Broido, A. D., & Clauset, A. (2019). Scale-free networks are rare. *Nature Communications, 10*, 1017\.  
* Buels, R., Yao, E., Diesh, C. M., et al. (2016). JBrowse: A dynamic web platform for genome visualization and analysis. *Genome Biology, 17*, 66\.  
* Chari, T., & Pachter, L. (2023). The specious art of single-cell genomics. *PLoS Computational Biology, 19*(8), e1011288.  
* Cleveland, W. S., & McGill, R. (1984). Graphical perception: Theory, experimentation, and application to the development of graphical methods. *Journal of the American Statistical Association, 79*(387), 531–554.  
* Coifman, R. R., & Lafon, S. (2006). Diffusion maps. *Applied and Computational Harmonic Analysis, 21*(1), 5–30.  
* Crameri, F., Shephard, G. E., & Heron, P. J. (2020). The misuse of colour in science communication. *Nature Communications, 11*, 5444\.  
* Cui, X., & Churchill, G. A. (2003). Statistical tests for differential expression in cDNA microarray experiments. *Genome Biology, 4*(4), 210\.  
* Darwin, C. (1859). *On the Origin of Species by Means of Natural Selection*. John Murray.  
* Diesh, C., Stevens, G. J., Xie, P., et al. (2023). JBrowse 2: A modular genome browser with views of synteny and structural variation. *Genome Biology, 24*, 74\.  
* Doolittle, W. F. (1999). Phylogenetic classification and the universal tree. *Science, 284*(5423), 2124–2128.  
* Durand, N. C., Robinson, J. T., Shamim, M. S., et al. (2016). Juicebox provides a visualization system for Hi-C contact maps with unlimited zoom. *Cell Systems, 3*(1), 99–101.  
* Eisen, M. B., Spellman, P. T., Brown, P. O., & Botstein, D. (1998). Cluster analysis and display of genome-wide expression patterns. *Proceedings of the National Academy of Sciences, 95*(25), 14863–14868.  
* Elhaik, E. (2022). Principal Component Analyses (PCA)-based findings in population genetic studies are highly biased and must be reevaluated. *Scientific Reports, 12*, 14683\.  
* Felsenstein, J. (1985). Confidence limits on phylogenies: An approach using the bootstrap. *Evolution, 39*(4), 783–791.  
* Fruchterman, T. M. J., & Reingold, E. M. (1991). Graph drawing by force-directed placement. *Software: Practice and Experience, 21*(11), 1129–1164.  
* Gehlenborg, N., O'Donoghue, S. I., Baliga, N. S., et al. (2010). Visualization of omics data for systems biology. *Nature Methods, 7*(3 Suppl), S56–S68.  
* Gehlenborg, N., & Wong, B. (2012). Points of view: Mapping quantitative data to color. *Nature Methods, 9*(8), 769\.  
* Ghoniem, M., Fekete, J.-D., & Castagliola, P. (2004). A comparison of the readability of graphs using node-link and matrix-based representations. In *IEEE Symposium on Information Visualization (InfoVis 2004\)* (pp. 17–24).  
* Gower, J. C. (1966). Some distance properties of latent root and vector methods used in multivariate analysis. *Biometrika, 53*(3–4), 325–338.  
* Gregory, T. R. (2008). Understanding evolutionary trees. *Evolution: Education and Outreach, 1*(2), 121–137.  
* Gu, Z., Eils, R., & Schlesner, M. (2016). Complex heatmaps reveal patterns and correlations in multidimensional genomic data. *Bioinformatics, 32*(18), 2847–2849.  
* Hadfield, J., Megill, C., Bell, S. M., et al. (2018). Nextstrain: Real-time tracking of pathogen evolution. *Bioinformatics, 34*(23), 4121–4123.  
* Haghverdi, L., Buettner, F., & Theis, F. J. (2015). Diffusion maps for high-dimensional single-cell analysis of differentiation data. *Bioinformatics, 31*(18), 2989–2998.  
* Harrison, P. W., Amode, M. R., Austine-Orimoloye, O., et al. (2024). Ensembl 2024\. *Nucleic Acids Research, 52*(D1), D891–D899.  
* Heiser, C. N., & Lau, K. S. (2020). A quantitative framework for evaluating single-cell data structure preservation by dimensionality reduction techniques. *Cell Reports, 31*(5), 107576\.  
* Hoang, D. T., Chernomor, O., von Haeseler, A., Minh, B. Q., & Vinh, L. S. (2018). UFBoot2: Improving the ultrafast bootstrap approximation. *Molecular Biology and Evolution, 35*(2), 518–522.  
* Holten, D. (2006). Hierarchical edge bundles: Visualization of adjacency relations in hierarchical data. *IEEE Transactions on Visualization and Computer Graphics, 12*(5), 741–748.  
* Hotelling, H. (1933). Analysis of a complex of statistical variables into principal components. *Journal of Educational Psychology, 24*(6), 417–441.  
* Hubbard, T., Barker, D., Birney, E., et al. (2002). The Ensembl genome database project. *Nucleic Acids Research, 30*(1), 38–41.  
* Huson, D. H., & Bryant, D. (2006). Application of phylogenetic networks in evolutionary studies. *Molecular Biology and Evolution, 23*(2), 254–267.  
* Jeong, H., Mason, S. P., Barabási, A.-L., & Oltvai, Z. N. (2001). Lethality and centrality in protein networks. *Nature, 411*(6833), 41–42.  
* Jolliffe, I. T., & Cadima, J. (2016). Principal component analysis: A review and recent developments. *Philosophical Transactions of the Royal Society A, 374*(2065), 20150202\.  
* Katz, Y., Wang, E. T., Silterra, J., et al. (2015). Quantitative visualization of alternative exon expression from RNA-seq data. *Bioinformatics, 31*(14), 2400–2402.  
* Kent, W. J., Sugnet, C. W., Furey, T. S., et al. (2002). The human genome browser at UCSC. *Genome Research, 12*(6), 996–1006.  
* Kerpedjiev, P., Abdennur, N., Lekschas, F., et al. (2018). HiGlass: Web-based visual exploration and analysis of genome interaction maps. *Genome Biology, 19*, 125\.  
* Kobak, D., & Berens, P. (2019). The art of using t-SNE for single-cell transcriptomics. *Nature Communications, 10*, 5416\.  
* Kobak, D., & Linderman, G. C. (2021). Initialization is critical for preserving global data structure in both t-SNE and UMAP. *Nature Biotechnology, 39*(2), 156–157.  
* Krzywinski, M., Schein, J., Birol, I., et al. (2009). Circos: An information aesthetic for comparative genomics. *Genome Research, 19*(9), 1639–1645.  
* Krzywinski, M., Birol, I., Jones, S. J. M., & Marra, M. A. (2012). Hive plots—rational approach to visualizing networks. *Briefings in Bioinformatics, 13*(5), 627–644.  
* La Manno, G., Soldatov, R., Zeisel, A., et al. (2018). RNA velocity of single cells. *Nature, 560*(7719), 494–498.  
* Leek, J. T., Scharpf, R. B., Bravo, H. C., et al. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature Reviews Genetics, 11*(10), 733–739.  
* Letunic, I., & Bork, P. (2021). Interactive Tree Of Life (iTOL) v5: An online tool for phylogenetic tree display and annotation. *Nucleic Acids Research, 49*(W1), W293–W296.  
* Lever, J., Krzywinski, M., & Altman, N. (2017). Points of significance: Principal component analysis. *Nature Methods, 14*(7), 641–642.  
* Li, W. (2012). Volcano plots in analyzing differential expressions with mRNA microarrays. *Journal of Bioinformatics and Computational Biology, 10*(6), 1231003\.  
* Liao, W.-W., Asri, M., Ebler, J., et al. (2023). A draft human pangenome reference. *Nature, 617*(7960), 312–324.  
* Lopez, R., Regier, J., Cole, M. B., Jordan, M. I., & Yosef, N. (2018). Deep generative modeling for single-cell transcriptomics. *Nature Methods, 15*(12), 1053–1058.  
* Love, M. I., Huber, W., & Anders, S. (2014). Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology, 15*, 550\.  
* Matejka, J., & Fitzmaurice, G. (2017). Same stats, different graphs: Generating datasets with varied appearance and identical statistics through simulated annealing. In *Proceedings of the 2017 CHI Conference on Human Factors in Computing Systems* (pp. 1290–1294).  
* McCarthy, D. J., & Smyth, G. K. (2009). Testing significance relative to a fold-change threshold is a TREAT. *Bioinformatics, 25*(6), 765–771.  
* McInnes, L., Healy, J., & Melville, J. (2018). UMAP: Uniform Manifold Approximation and Projection for dimension reduction. *arXiv*:1802.03426.  
* McVean, G. (2009). A genealogical interpretation of principal components analysis. *PLoS Genetics, 5*(10), e1000686.  
* Minh, B. Q., Nguyen, M. A. T., & von Haeseler, A. (2013). Ultrafast approximation for phylogenetic bootstrap. *Molecular Biology and Evolution, 30*(5), 1188–1195.  
* Monti, S., Tamayo, P., Mesirov, J., & Golub, T. (2003). Consensus clustering: A resampling-based method for class discovery and visualization of gene expression microarray data. *Machine Learning, 52*(1–2), 91–118.  
* Moon, K. R., van Dijk, D., Wang, Z., et al. (2019). Visualizing structure and transitions in high-dimensional biological data. *Nature Biotechnology, 37*(12), 1482–1492.  
* Munzner, T. (2014). *Visualization Analysis and Design*. CRC Press.  
* Narayan, A., Berger, B., & Cho, H. (2021). Assessing single-cell transcriptomic variability through density-preserving data visualization. *Nature Biotechnology, 39*(6), 765–774.  
* Nguyen, L. H., & Holmes, S. (2019). Ten quick tips for effective dimensionality reduction. *PLoS Computational Biology, 15*(6), e1006907.  
* Novembre, J., Johnson, T., Bryc, K., et al. (2008). Genes mirror geography within Europe. *Nature, 456*(7218), 98–101.  
* Novembre, J., & Stephens, M. (2008). Interpreting principal component analyses of spatial population genetic variation. *Nature Genetics, 40*(5), 646–649.  
* Nurk, S., Koren, S., Rhie, A., et al. (2022). The complete sequence of a human genome. *Science, 376*(6588), 44–53.  
* Nusrat, S., Harbig, T., & Gehlenborg, N. (2019). Tasks, techniques, and tools for genomic data visualization. *Computer Graphics Forum, 38*(3), 781–805.  
* Omland, K. E., Cook, L. G., & Crisp, M. D. (2008). Tree thinking for all biology: The problem with reading phylogenies as ladders of progress. *BioEssays, 30*(9), 854–867.  
* Patterson, N., Price, A. L., & Reich, D. (2006). Population structure and eigenanalysis. *PLoS Genetics, 2*(12), e190.  
* Pearson, K. (1901). On lines and planes of closest fit to systems of points in space. *The London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, 2*(11), 559–572.  
* Price, A. L., Patterson, N. J., Plenge, R. M., et al. (2006). Principal components analysis corrects for stratification in genome-wide association studies. *Nature Genetics, 38*(8), 904–909.  
* Ringnér, M. (2008). What is principal component analysis? *Nature Biotechnology, 26*(3), 303–304.  
* Robinson, J. T., Thorvaldsdóttir, H., Winckler, W., et al. (2011). Integrative genomics viewer. *Nature Biotechnology, 29*(1), 24–26.  
* Robinson, J. T., Thorvaldsdóttir, H., Wenger, A. M., Zehir, A., & Mesirov, J. P. (2017). Variant review with the Integrative Genomics Viewer. *Cancer Research, 77*(21), e31–e34.  
* Rousseeuw, P. J. (1987). Silhouettes: A graphical aid to the interpretation and validation of cluster analysis. *Journal of Computational and Applied Mathematics, 20*, 53–65.  
* Roweis, S. T., & Saul, L. K. (2000). Nonlinear dimensionality reduction by locally linear embedding. *Science, 290*(5500), 2323–2326.  
* Shannon, P., Markiel, A., Ozier, O., et al. (2003). Cytoscape: A software environment for integrated models of biomolecular interaction networks. *Genome Research, 13*(11), 2498–2504.  
* Squair, J. W., Gautier, M., Kathe, C., et al. (2021). Confronting false discoveries in single-cell differential expression. *Nature Communications, 12*, 5692\.  
* Stein, L. D., Mungall, C., Shu, S., et al. (2002). The generic genome browser: A building block for a model organism system database. *Genome Research, 12*(10), 1599–1610.  
* Suzuki, R., & Shimodaira, H. (2006). Pvclust: An R package for assessing the uncertainty in hierarchical clustering. *Bioinformatics, 22*(12), 1540–1542.  
* Szklarczyk, D., Kirsch, R., Koutrouli, M., et al. (2023). The STRING database in 2023: Protein–protein association networks and functional enrichment analyses for any sequenced genome of interest. *Nucleic Acids Research, 51*(D1), D638–D646.  
* Tenenbaum, J. B., de Silva, V., & Langford, J. C. (2000). A global geometric framework for nonlinear dimensionality reduction. *Science, 290*(5500), 2319–2323.  
* Thorvaldsdóttir, H., Robinson, J. T., & Mesirov, J. P. (2013). Integrative Genomics Viewer (IGV): High-performance genomics data visualization and exploration. *Briefings in Bioinformatics, 14*(2), 178–192.  
* Torgerson, W. S. (1952). Multidimensional scaling: I. Theory and method. *Psychometrika, 17*(4), 401–419.  
* van der Maaten, L., & Hinton, G. (2008). Visualizing data using t-SNE. *Journal of Machine Learning Research, 9*, 2579–2605.  
* Wattenberg, M., Viégas, F., & Johnson, I. (2016). How to use t-SNE effectively. *Distill*. [https\://distill.pub/2016/misread-tsne/](https://distill.pub/2016/misread-tsne/)  
* Weinstein, J. N. (2008). A postgenomic visual icon. *Science, 319*(5871), 1772–1773.  
* Weissgerber, T. L., Milic, N. M., Winham, S. J., & Garovic, V. D. (2015). Beyond bar and line graphs: Time for a new data presentation paradigm. *PLoS Biology, 13*(4), e1002128.  
* Wilkinson, L., & Friendly, M. (2009). The history of the cluster heat map. *The American Statistician, 63*(2), 179–184.  
* Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018\.  
* Wolf, F. A., Hamey, F. K., Plass, M., et al. (2019). PAGA: Graph abstraction reconciles clustering with trajectory inference through a topology preserving map of single cells. *Genome Biology, 20*, 59\.  
* Wong, B. (2011). Points of view: Color blindness. *Nature Methods, 8*(6), 441\.  
* Yu, G., Smith, D. K., Zhu, H., Guan, Y., & Lam, T. T.-Y. (2017). ggtree: An R package for visualization and annotation of phylogenetic trees with their covariates and other associated data. *Methods in Ecology and Evolution, 8*(1), 28–36.  
* Zhu, A., Ibrahim, J. G., & Love, M. I. (2019). Heavy-tailed prior distributions for sequence count data: Removing the noise and preserving large differences. *Bioinformatics, 35*(12), 2084–2092.