# \*\*\*This chapter was started by Claude on November 30, 2026, the prompt seed was as follows:

I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:

IE: Interpreting Biological Data:

1. Themes  
   1. Data ≠ evidence  
   2. Evidence ≠ conclusion  
   3. Conclusion ≠ truth  
2. Interpreting Biological Data  
3. Distinguishing Between Data, Interpretation, and Claims  
4. Assumptions and Limitations  
5. Provenance and Trust

Please provide references.

Claude finished with this message:

I've written the chapter, [Chapter I E: Interpreting Biological Data](https://claude.ai/artifact/R1TMpXLZi8KPC5HqBC85s3), as a doc you can edit inline or comment on. It follows your outline: an introduction, the three themes, the four main sections, a summary with discussion questions, and 56 references in APA style.

I wrote the references from memory and didn't check them online. Before typesetting, check each DOI and page range against the publisher's record.

\*\*\*

# **Chapter I E: Interpreting Biological Data**

*Digital Biology* · Draft Nov 30, 2026 · @Bart

## **Introduction**

Biology now produces data faster than anyone can think about it. A single sequencing run can yield terabytes. A public repository can hold millions of protein structures, most of them predicted, not measured. A machine-learning model can rank every gene in the genome by its likely link to a disease before lunch. The bottleneck in digital biology is no longer measurement or computation. It is interpretation.

This chapter is about the gap between what a dataset contains and what we are entitled to say because of it. That gap is where most errors in modern biology live. They are rarely errors of arithmetic. They are errors of reading: treating a correlation as a mechanism, a p-value as a probability of truth, a database entry as a fact, or a model output as an observation.

We organise the chapter around three short statements that act as guard rails:

1. **Data ≠ evidence.** Data become evidence only in relation to a question.  
2. **Evidence ≠ conclusion.** Getting from evidence to a conclusion takes inference, and inference rests on assumptions.  
3. **Conclusion ≠ truth.** Even a well-supported conclusion is provisional, open to revision by better data or a better model.

The rest of the chapter applies these ideas. We look at how biological data are interpreted in practice, how to separate data from interpretation from claim, how to surface the assumptions and limitations hidden in an analysis, and how provenance determines whether any of it can be trusted. The goal is not scepticism for its own sake. It is calibrated confidence: believing things exactly as much as the evidence warrants.

## **1\. Themes**

The three statements below are not slogans. Each names a distinct step in reasoning, and each step can fail on its own. Keeping them apart is the single most useful habit a computational biologist can build.

### **1.1 Data ≠ evidence**

Data are recorded observations: read counts, fluorescence intensities, mass-to-charge ratios, pixel values, variant calls. On their own they are inert. They become evidence only when they bear on a specific question, under a specific model of how they were generated. The philosopher of science Sabina Leonelli calls this the *relational* view of data: the same dataset can be evidence for one claim, irrelevant to another, and misleading for a third (Leonelli, 2016).

A famous illustration comes from neuroimaging. Bennett and colleagues placed a dead Atlantic salmon in an fMRI scanner, showed it photographs of people in social situations, and analysed the scan with a standard pipeline. Without correction for multiple comparisons, several voxels in the fish's brain appeared to "respond" (Bennett et al., 2010). The data were real. The pixels were really brighter. But those data were not evidence of salmon cognition, because the analysis had not ruled out the alternative that thousands of tests will throw up some extreme values by chance.

The lesson generalises to every high-throughput method. A list of 500 differentially expressed genes is data. Whether it is evidence that a drug alters a pathway depends on the experimental design, the controls, the statistical model, and what else could have produced the same list. Statisticians make the same point formally. The evidential weight of an observation lies in how much more probable it is under one hypothesis than under a rival, not in the observation alone (Royall, 1997).

**Practical test:** before calling a result evidence, state the question it answers and at least one alternative explanation it rules out.

### **1.2 Evidence ≠ conclusion**

Even genuine evidence does not tell you what to conclude. Moving from evidence to conclusion is an act of inference, and inference fills gaps with assumptions about causality, representativeness, and mechanism.

The 2012 ENCODE papers are a well-known case. The consortium reported that about 80% of the human genome showed reproducible biochemical activity, such as transcription or protein binding, and described this as "functional" (ENCODE Project Consortium, 2012). The evidence was extensive and carefully gathered. The conclusion was fiercely contested. Critics argued that biochemical activity is not the same as biological function, and that the claim ignored evolutionary evidence that most of the genome is not under selective constraint (Graur et al., 2013; Doolittle, 2013). The disagreement was not about the data. It was about which inference those data licensed.

The same gap appears whenever we jump from association to cause. A genome-wide association study links a variant to a trait. A conclusion that the variant *causes* the trait requires further assumptions: that confounding by ancestry has been controlled, that the variant is not just in linkage with the true causal one, and that the effect is not an artefact of who was sampled. Bradford Hill's criteria (Hill, 1965\) and modern causal inference frameworks (Pearl, 2009\) exist precisely to make these extra steps explicit.

Flexibility in analysis widens the gap further. When researchers can choose among many reasonable pipelines, filters, and tests, they can reach very different conclusions from the same evidence, often without noticing (Simmons et al., 2011; Gelman & Loken, 2014). Platt's method of *strong inference*, which sets out several competing hypotheses and designs experiments to eliminate them, remains one of the best defences (Chamberlin, 1890; Platt, 1964).

**Practical test:** write down the inferential step between your evidence and your conclusion, and the assumption it depends on. If you cannot name the assumption, you have not found it yet.

### **1.3 Conclusion ≠ truth**

A well-supported conclusion is still a statement about the world made by fallible people, with imperfect tools, at a particular moment. Science works not because its conclusions are certain, but because they stay open to correction (Popper, 1959).

Biology has many examples of confident conclusions that were later overturned. Peptic ulcers were long attributed to stress and acid, until Marshall and Warren showed the role of *Helicobacter pylori* (Marshall & Warren, 1984). At a larger scale, systematic replication attempts have shown how often published conclusions fail to hold. Industry scientists at Amgen could confirm the key findings of only 6 of 53 landmark preclinical cancer papers (Begley & Ellis, 2012). A Bayer team reported similar problems with in-house validation of published targets (Prinz et al., 2011). The Reproducibility Project: Cancer Biology found that replication effect sizes were, on average, much smaller than the originals (Errington et al., 2021). Ioannidis (2005) argued on statistical grounds that, under common conditions of small samples, small effects and flexible analysis, most published positive findings are likely to be false.

None of this means biology is unreliable. It means truth is the limit that conclusions approach through repetition, independent confirmation, and convergence of different methods, not a property any single study confers. George Box's warning that models are always simplifications applies to conclusions too (Box, 1976). The right stance is to hold each conclusion with a confidence that matches its support, and to say what would change your mind.

**Practical test:** for any conclusion you report, state how confident you are and what new evidence would overturn it.

## **2\. Interpreting Biological Data**

Interpreting biological data means asking what process produced the numbers in front of you, and how much of the pattern reflects biology rather than the act of measuring it. Five features of biological data make this harder than it looks.

### **2.1 Variation has many sources**

Every measurement mixes several kinds of variation: true biological differences between conditions, biological variation between individuals, technical variation from the instrument and protocol, and random noise. Good interpretation starts by asking which of these a comparison actually captures.

The distinction between biological and technical replicates is central here. Running the same RNA sample through a sequencer three times tells you about the sequencer, not the biology. Three independent animals tell you about variation between animals. Treating technical replicates, or cells from the same animal, as independent samples is called *pseudoreplication*. It inflates apparent precision and produces false positives (Lazic, 2010; Blainey, Krzywinski & Altman, 2014).

**Batch effects** are a particularly stubborn form of technical variation. Samples processed on different days, by different people, or with different reagent lots can differ systematically. When batch is confounded with the biological variable of interest, for example when all cases were sequenced in March and all controls in June, no statistical method can fully separate the two (Leek et al., 2010). Some of the most striking published "signatures" have turned out to be batch artefacts.

### **2.2 Scale changes the statistics**

High-throughput biology tests thousands or millions of hypotheses at once. At a significance threshold of 0.05, a study of 20,000 genes with no real effects will still report about 1,000 "significant" genes. This is the dead-salmon problem again. Controlling the false discovery rate (Benjamini & Hochberg, 1995\) or the family-wise error rate is not optional.

Scale also changes the meaning of significance. With a very large sample, trivially small effects become statistically significant. With a small one, large and important effects can be missed. A p-value is not the probability that a hypothesis is true, and it is not a measure of effect size or importance (Wasserstein & Lazar, 2016; Nuzzo, 2014). Report effect sizes with confidence intervals, and ask whether the size of the effect matters biologically.

### **2.3 Measurements are often relative, not absolute**

Many biological assays measure proportions rather than amounts. Sequencing returns a fixed number of reads per sample, so the count for any one gene or microbe depends on the counts for all the others. If one bacterial species blooms, every other species appears to decline, even if their absolute numbers are unchanged. Data of this kind are *compositional*, and standard correlation and differential-abundance methods can mislead when applied to them naively (Gloor et al., 2017). Normalisation choices in RNA-seq and proteomics carry similar hidden assumptions about what stays constant between samples.

### **2.4 Context determines meaning**

A gene's expression level means different things in different cell types, developmental stages, tissues, and species. A protein interaction observed in yeast two-hybrid screens may never occur in a human cell. Bulk tissue measurements average over many cell types, so an apparent change in expression may simply reflect a change in cell-type composition. Aggregation can even reverse a relationship, a pattern known as Simpson's paradox, in which a trend present in every subgroup disappears or flips when the groups are pooled.

The cell line or organism used is also context. Many widely used cell lines have been misidentified or contaminated, so results attributed to one tissue type may come from another (Capes-Davis et al., 2010; Horbach & Halffman, 2017).

### **2.5 Computed outputs are not observations**

Digital biology increasingly interprets the outputs of other computations: predicted structures, imputed genotypes, inferred gene regulatory networks, functional annotations transferred by sequence similarity, and machine-learning scores. These are models of data, not data. AlphaFold transformed structural biology, and its developers built per-residue confidence scores (pLDDT) and predicted alignment errors into its output for good reason: some regions are predicted with high accuracy and others are close to guesswork (Jumper et al., 2021; Varadi et al., 2022). An interpretation that ignores those confidence measures treats a hypothesis as a measurement.

The same caution applies to clusters in single-cell data, which depend on parameter choices, and to dimensionality-reduction plots such as t-SNE and UMAP, whose distances and cluster sizes can be distorted (Chari & Pachter, 2023). A picture that looks like structure is a prompt for a hypothesis, not a finding.

### **2.6 A working checklist**

When you meet a new biological dataset, work through these questions before drawing conclusions:

1. What was measured, in what, and how? Record the organism, tissue, cell type, assay, and platform.  
2. What are the units of replication, and are they independent?  
3. Could batch, time, operator, or reagent explain the pattern?  
4. How many comparisons were made, and how was that corrected for?  
5. Are values absolute or relative, and what did normalisation assume?  
6. How big is the effect, and how uncertain is it?  
7. Is any part of the data itself a model output, and what is its confidence?  
8. What is the simplest non-biological explanation, and has it been ruled out?

## **3\. Distinguishing Between Data, Interpretation, and Claims**

Every scientific statement sits at one of three levels: what was observed, what the observation is taken to mean, and what is asserted about the world as a result. Problems start when statements move up a level without anyone noticing.

### **3.1 Three levels**

* **Data** are what the instrument or procedure recorded, together with any transformations applied. *"Mean read count for gene X was 4.2-fold higher in treated samples (n \= 4 per group, adjusted p \= 0.003)."*  
* **Interpretation** is the meaning assigned to data, given a model and assumptions. *"Treatment increases transcription of gene X."* This adds assumptions: that read counts reflect transcription rather than mRNA stability, and that the difference is not due to changes in cell composition.  
* **Claims** are statements about biology offered for others to accept, often with wider scope. *"Gene X mediates the drug's therapeutic effect."* This adds further assumptions about causality, mechanism, and generalisation beyond the samples studied.

The philosopher Stephen Toulmin offered a useful anatomy of any argument. A *claim* is supported by *data* through a *warrant*, the often unstated principle that links the two, and is limited by *qualifiers* and possible *rebuttals* (Toulmin, 1958). In scientific writing the warrant is usually the part left out, and it is usually where the weakness lies.

### **3.2 Worked examples**

| Data (what was observed) | Interpretation (what it is taken to mean) | Claim (what is asserted) | Hidden warrant or gap |
| :---- | :---- | :---- | :---- |
| Variant rs123 is associated with type 2 diabetes in a GWAS (OR 1.12) | The locus contains a risk factor for type 2 diabetes | Gene nearest rs123 causes diabetes | Nearest gene is causal; association is not confounded by ancestry |
| Knockdown of gene Y reduces tumour cell growth in vitro | Gene Y supports proliferation in this cell line | Gene Y is a therapeutic target in cancer | Cell line is correctly identified; in-vitro effect transfers to tumours in patients |
| A cluster of cells in scRNA-seq expresses markers A, B and C | These cells may be a distinct cell state | A new cell type has been discovered | Cluster is not an artefact of parameters, doublets, or batch |
| AlphaFold predicts a binding pocket (pLDDT \> 90\) | The protein likely adopts this fold | Drug Z binds the protein here | Predicted static structure reflects the binding conformation; no experimental confirmation |
| Microbe M is more abundant in patients than controls | M is associated with disease | M causes disease | Compositional effects excluded; direction of causality established |

In each row, the move from left to right adds assumptions. None of these moves is illegitimate. Science needs interpretations and claims. The fault lies in making them silently.

### **3.3 How claims inflate**

Claims tend to grow as they travel. Results sections become abstracts, abstracts become press releases, and press releases become headlines. At each step, hedges drop away and scope widens. Studies of biomedical press releases have found that exaggerated causal claims and inappropriate extrapolation from animals to humans often start in the release, not in the news story (Sumner et al., 2014). Within papers themselves, "spin" such as emphasising secondary outcomes or overstating significance is common (Boutron & Ravaud, 2018).

Computation adds its own kind of inflation. Model scores are reported as probabilities without calibration. Benchmark accuracy on one dataset is presented as general performance. A predicted interaction appears in a database and is later cited as a known interaction.

### **3.4 Habits that keep the levels distinct**

1. **Write results and interpretation separately.** Results report what was observed, with uncertainty. Discussion says what it might mean.  
2. **Match verbs to evidence.** "Is associated with", "is consistent with", "suggests", "demonstrates" and "causes" are not interchangeable. Choose the weakest one that is true.  
3. **State the warrant.** After a claim, write "this assumes that..." and finish the sentence.  
4. **Mark scope.** Say which organism, tissue, population, and conditions a claim covers.  
5. **Label computed outputs.** Distinguish "measured", "predicted", "imputed" and "inferred" in text, figures, and data files.  
6. **Read others' work bottom-up.** Start from the figures and methods, form your own interpretation, then compare it with the authors' claims.

## **4\. Assumptions and Limitations**

Every analysis rests on assumptions, and the most dangerous ones are those nobody wrote down. Assumptions are not flaws. They are the price of saying anything at all. The aim is to make them visible, test the ones that can be tested, and state the limits they place on conclusions.

### **4.1 Where assumptions hide**

**In sampling.** Results describe the population that was sampled, not necessarily anyone else. In 2016, about 80% of individuals in genome-wide association studies were of European ancestry (Popejoy & Fullerton, 2016). Polygenic scores built from such data predict less accurately in other populations (Martin et al., 2019). Model organisms, cell lines, and convenient tissues raise the same question in another form: does this system stand in for the one we care about?

**In measurement.** Every assay assumes that its signal tracks the quantity of interest. Antibodies are assumed to be specific, read counts to be proportional to abundance, and fluorescence to be linear in concentration. Low-biomass microbiome studies showed how badly this can fail. DNA from contaminated extraction kits can dominate the sequenced community and create apparent microbial signatures in samples that contain almost none (Salter et al., 2014).

**In reference resources.** Reads are aligned to a reference genome that represents a small number of individuals, so variation absent from the reference is harder to see. Functional annotations are often transferred from one gene to another by sequence similarity, and errors propagate. A study of 37 enzyme families found high misannotation rates in automatically annotated databases, while the manually curated Swiss-Prot had very few (Schnoes et al., 2009).

**In software.** Tools encode assumptions in default parameters, filters, and file handling. Spreadsheet software that silently converted gene symbols such as *SEPT2* and *MARCH1* into dates corrupted gene lists in about a fifth of papers with supplementary Excel files (Ziemann, Eren & El-Osta, 2016). A follow-up found the problem had grown, not shrunk (Abeysooriya et al., 2021). The HGNC eventually renamed the affected genes, for example *SEPT2* to *SEPTIN2* (Bruford et al., 2020).

**In statistical models.** Tests assume independence, a distributional form, equal variances, or a linear relationship. Machine-learning models assume that future data resemble training data. When those assumptions fail, p-values and accuracy figures lose their meaning.

**In the analyst.** Choices about outliers, thresholds, covariates and subgroups are often made after seeing the data. When many teams analyse the same dataset independently, they frequently reach different conclusions (Silberzahn et al., 2018; Botvinik-Nezer et al., 2020).

### **4.2 Testing assumptions**

Some assumptions can be checked directly. Others can be stress-tested.

1. **Diagnostic checks.** Plot residuals, check distributions, look at principal components coloured by batch, date, and operator.  
2. **Positive and negative controls.** Include samples where the answer is known, such as spike-ins, mock communities, blank extractions, and scrambled labels.  
3. **Sensitivity analysis.** Re-run the analysis with different reasonable choices of normalisation, threshold, or model. A "multiverse analysis" makes this systematic by reporting results across all defensible pipelines (Steegen et al., 2016).  
4. **Orthogonal validation.** Confirm key results with a different method that has different assumptions, for instance qPCR for RNA-seq, or an experimental structure for a prediction.  
5. **Independent replication.** Test the finding in a new cohort, lab, or system.

A result that survives all reasonable choices is robust. One that appears under only one pipeline is fragile, and should be reported that way.

### **4.3 Writing honest limitations**

A good limitations section is specific, not ritual. "This study has a small sample size" says little. "With four animals per group, the study had about 50% power to detect a twofold change, so negative results for individual genes should not be read as evidence of no effect" tells the reader exactly how to adjust their confidence.

Useful limitations statements cover:

* the population, system and conditions the results apply to;  
* assumptions that could not be tested, and what would happen if they were wrong;  
* known sources of bias and their likely direction;  
* the difference between absence of evidence and evidence of absence;  
* which results are exploratory and need confirmation.

Stating limitations clearly does not weaken a paper. It tells readers how far they can carry its conclusions, and it protects the authors from being cited for claims they never made.

## **5\. Provenance and Trust**

Provenance is the record of where a piece of data came from and everything that happened to it on the way to you. Without provenance, you cannot judge evidence, because you cannot tell what assumptions it carries. In digital biology, where most analyses start from someone else's data and end in someone else's database, provenance is what makes trust possible.

### **5.1 What provenance records**

A complete provenance record answers three questions, which the W3C PROV standard formalises as *entities*, *activities* and *agents* (Moreau & Missier, 2013):

* **What** is this data, and what was it derived from? Samples, raw files, reference genomes, database releases, and intermediate files.  
* **How** was it produced? Protocols, instruments, software, versions, parameters, and random seeds.  
* **Who** produced it, and when? People, labs, consortia, and automated agents, including machine-learning models.

Biology developed community standards for this long before the general principle had a name. The MIAME guidelines set out the minimum information needed to interpret a microarray experiment (Brazma et al., 2001), and many "minimum information" standards followed for other assays. The FAIR principles extend the idea: data should be Findable, Accessible, Interoperable and Reusable, which requires rich metadata and clear provenance (Wilkinson et al., 2016).

### **5.2 Why provenance breaks**

Provenance is usually lost through ordinary practice, not misconduct: a file renamed by hand, a parameter changed in an interactive session, a figure made from an intermediate table nobody saved, or a database entry whose original evidence was never linked.

The consequences can be serious. In the Duke University cancer genomics case, statisticians Keith Baggerly and Kevin Coombes tried to reproduce published gene-expression signatures that were being used to assign patients to chemotherapy in clinical trials. They found mislabelled samples, off-by-one errors between gene lists, and reversed sensitivity labels. They called their work "forensic bioinformatics" (Baggerly & Coombes, 2009). The trials were eventually halted and multiple papers retracted. Better provenance would have exposed the errors years earlier.

Provenance also breaks inside shared resources. When an annotation is inferred from another annotation, which was itself inferred, the original evidence can disappear. The Gene Ontology addresses this with *evidence codes*, which record whether an annotation came from an experiment, from a curator's judgement, or from an automated electronic inference (Gene Ontology Consortium, 2021). UniProt separates manually reviewed Swiss-Prot entries from automatically annotated TrEMBL entries for the same reason (UniProt Consortium, 2023). These labels matter, and they are easy to ignore.

### **5.3 Building provenance into practice**

Computational biologists can capture provenance by design rather than reconstructing it afterwards:

1. **Keep raw data immutable.** Never edit original files. Every change should be a scripted step that writes a new file.  
2. **Script everything.** Analyses run from code can be re-run. Analyses done by pointing and clicking usually cannot (Sandve et al., 2013).  
3. **Use workflow managers.** Tools such as Snakemake and Nextflow record each step, its inputs, and its outputs (Köster & Rahmann, 2012; Di Tommaso et al., 2017).  
4. **Pin the environment.** Record software versions, and use environment files or containers so others can run the same code.  
5. **Version data and code.** Use version control for code and persistent identifiers, such as DOIs and accession numbers, for datasets and database releases.  
6. **Package results with their context.** Formats such as RO-Crate bundle data, code, and provenance metadata into one citable object (Soiland-Reyes et al., 2022).  
7. **Record model provenance.** For any model output, record the model name, version, training data, and confidence scores alongside the prediction.

### **5.4 Calibrating trust**

Trust in a dataset or result should be earned by checks, not granted by reputation. Prestige of a journal, size of a consortium, or polish of a web portal says little about whether a specific number is right. Systematic screens have found inappropriately duplicated images in about 4% of biomedical papers examined (Bik, Casadevall & Fang, 2016), and errors appear in the most cited resources.

A practical way to calibrate trust is to ask:

* **Can I trace it?** Is there a path from this value back to raw data and the method that produced it?  
* **Can I reproduce it?** Could I, in principle, re-run the analysis and get the same result?  
* **Has it been checked independently?** By orthogonal methods, other labs, or curators?  
* **Is the evidence type labelled?** Is this measured, curated, inferred, or predicted?  
* **Is it current?** Has the entry been updated, corrected, or retracted since it was used?

These questions apply with growing force as AI systems generate more of the content in biological databases and the literature. A prediction cited as a fact, then used to train the next model, can launder uncertainty into apparent certainty. Provenance is the defence. It keeps the chain of reasoning visible, so that each link from data to evidence to conclusion can still be inspected.

## **Chapter Summary**

Interpreting biological data is a chain of distinct steps, and each one can fail. Data become evidence only in relation to a question and its alternatives. Evidence supports a conclusion only through inference, which rests on assumptions. Conclusions approach truth only through replication, independent confirmation, and openness to revision.

In practice, that means attending to the sources of variation in a dataset, the statistics of scale, the relative nature of many measurements, the context of every observation, and the difference between measurements and model outputs. It means keeping data, interpretation, and claims at their proper levels, and naming the warrant that connects them. It means finding the assumptions behind an analysis, testing them where possible, and writing limitations that tell readers how far to trust the results. Above all, it means keeping provenance, so that every number can be traced to its origin and every claim can be checked.

### **Key points**

* Data become evidence only relative to a question and a rival hypothesis.  
* Inference from evidence to conclusion always adds assumptions; state them.  
* Conclusions are provisional; report confidence and what would change it.  
* Batch effects, pseudoreplication, multiple testing, and compositional data are the most common technical traps.  
* Predictions, imputations, and annotations are models, not measurements; label them.  
* Robust results survive reasonable changes to the analysis.  
* Provenance makes trust possible; reputation does not replace it.

### **Discussion questions**

1. Choose a recent high-profile paper in your field. Separate three of its statements into data, interpretation, and claim. What warrant links each level?  
2. A colleague reports 1,200 differentially expressed genes from three treated and three control mice, processed on different days. What would you ask before accepting the result?  
3. The ENCODE "80% functional" debate turned on the definition of function. Which definition would you use, and what evidence would it require?  
4. An AlphaFold model shows a confident binding pocket. What would you need before claiming that a drug binds there?  
5. Design a provenance record for one figure in your own work. Could someone else regenerate it from raw data using only that record?  
6. How should databases handle entries derived from machine-learning predictions so that downstream users do not mistake them for measurements?

## **References**

APA style. Check page ranges and DOIs against the publisher records before typesetting.

* Abeysooriya, M., Soria, M., Kasu, M. S., & Ziemann, M. (2021). Gene name errors: Lessons not learned. *PLOS Computational Biology, 17*(7), e1008984. [https\://doi.org/10.1371/journal.pcbi.1008984](https://doi.org/10.1371/journal.pcbi.1008984)  
* Baggerly, K. A., & Coombes, K. R. (2009). Deriving chemosensitivity from cell lines: Forensic bioinformatics and reproducible research in high-throughput biology. *Annals of Applied Statistics, 3*(4), 1309–1334. [https\://doi.org/10.1214/09-AOAS291](https://doi.org/10.1214/09-AOAS291)  
* Begley, C. G., & Ellis, L. M. (2012). Raise standards for preclinical cancer research. *Nature, 483*, 531–533. [https\://doi.org/10.1038/483531a](https://doi.org/10.1038/483531a)  
* Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300. [https\://doi.org/10.1111/j.2517-6161.1995.tb02031.x](https://doi.org/10.1111/j.2517-6161.1995.tb02031.x)  
* Bennett, C. M., Baird, A. A., Miller, M. B., & Wolford, G. L. (2010). Neural correlates of interspecies perspective taking in the post-mortem Atlantic salmon: An argument for proper multiple comparisons correction. *Journal of Serendipitous and Unexpected Results, 1*(1), 1–5.  
* Bik, E. M., Casadevall, A., & Fang, F. C. (2016). The prevalence of inappropriate image duplication in biomedical research publications. *mBio, 7*(3), e00809-16. [https\://doi.org/10.1128/mBio.00809-16](https://doi.org/10.1128/mBio.00809-16)  
* Blainey, P., Krzywinski, M., & Altman, N. (2014). Points of significance: Replication. *Nature Methods, 11*(9), 879–880. [https\://doi.org/10.1038/nmeth.3091](https://doi.org/10.1038/nmeth.3091)  
* Botvinik-Nezer, R., et al. (2020). Variability in the analysis of a single neuroimaging dataset by many teams. *Nature, 582*, 84–88. [https\://doi.org/10.1038/s41586-020-2314-9](https://doi.org/10.1038/s41586-020-2314-9)  
* Boutron, I., & Ravaud, P. (2018). Misrepresentation and distortion of research in biomedical literature. *Proceedings of the National Academy of Sciences, 115*(11), 2613–2619. [https\://doi.org/10.1073/pnas.1710755115](https://doi.org/10.1073/pnas.1710755115)  
* Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association, 71*(356), 791–799. [https\://doi.org/10.1080/01621459.1976.10480949](https://doi.org/10.1080/01621459.1976.10480949)  
* Brazma, A., et al. (2001). Minimum information about a microarray experiment (MIAME): Toward standards for microarray data. *Nature Genetics, 29*(4), 365–371. [https\://doi.org/10.1038/ng1201-365](https://doi.org/10.1038/ng1201-365)  
* Bruford, E. A., et al. (2020). Guidelines for human gene nomenclature. *Nature Genetics, 52*, 754–758. [https\://doi.org/10.1038/s41588-020-0669-3](https://doi.org/10.1038/s41588-020-0669-3)  
* Capes-Davis, A., et al. (2010). Check your cultures\! A list of cross-contaminated or misidentified cell lines. *International Journal of Cancer, 127*(1), 1–8. [https\://doi.org/10.1002/ijc.25242](https://doi.org/10.1002/ijc.25242)  
* Chamberlin, T. C. (1890). The method of multiple working hypotheses. *Science, 15*(366), 92–96.  
* Chari, T., & Pachter, L. (2023). The specious art of single-cell genomics. *PLOS Computational Biology, 19*(8), e1011288. [https\://doi.org/10.1371/journal.pcbi.1011288](https://doi.org/10.1371/journal.pcbi.1011288)  
* Di Tommaso, P., Chatzou, M., Floden, E. W., Barja, P. P., Palumbo, E., & Notredame, C. (2017). Nextflow enables reproducible computational workflows. *Nature Biotechnology, 35*, 316–319. [https\://doi.org/10.1038/nbt.3820](https://doi.org/10.1038/nbt.3820)  
* Doolittle, W. F. (2013). Is junk DNA bunk? A critique of ENCODE. *Proceedings of the National Academy of Sciences, 110*(14), 5294–5300. [https\://doi.org/10.1073/pnas.1221376110](https://doi.org/10.1073/pnas.1221376110)  
* ENCODE Project Consortium. (2012). An integrated encyclopedia of DNA elements in the human genome. *Nature, 489*, 57–74. [https\://doi.org/10.1038/nature11247](https://doi.org/10.1038/nature11247)  
* Errington, T. M., Mathur, M., Soderberg, C. K., Denis, A., Perfito, N., Iorns, E., & Nosek, B. A. (2021). Investigating the replicability of preclinical cancer biology. *eLife, 10*, e71601. [https\://doi.org/10.7554/eLife.71601](https://doi.org/10.7554/eLife.71601)  
* Gelman, A., & Loken, E. (2014). The statistical crisis in science. *American Scientist, 102*(6), 460–465.  
* Gene Ontology Consortium. (2021). The Gene Ontology resource: Enriching a GOld mine. *Nucleic Acids Research, 49*(D1), D325–D334. [https\://doi.org/10.1093/nar/gkaa1113](https://doi.org/10.1093/nar/gkaa1113)  
* Gloor, G. B., Macklaim, J. M., Pawlowsky-Glahn, V., & Egozcue, J. J. (2017). Microbiome datasets are compositional: And this is not optional. *Frontiers in Microbiology, 8*, 2224\. [https\://doi.org/10.3389/fmicb.2017.02224](https://doi.org/10.3389/fmicb.2017.02224)  
* Graur, D., Zheng, Y., Price, N., Azevedo, R. B. R., Zufall, R. A., & Elhaik, E. (2013). On the immortality of television sets: "Function" in the human genome according to the evolution-free gospel of ENCODE. *Genome Biology and Evolution, 5*(3), 578–590. [https\://doi.org/10.1093/gbe/evt028](https://doi.org/10.1093/gbe/evt028)  
* Hill, A. B. (1965). The environment and disease: Association or causation? *Proceedings of the Royal Society of Medicine, 58*(5), 295–300.  
* Horbach, S. P. J. M., & Halffman, W. (2017). The ghosts of HeLa: How cell line misidentification contaminates the scientific literature. *PLOS ONE, 12*(10), e0186281. [https\://doi.org/10.1371/journal.pone.0186281](https://doi.org/10.1371/journal.pone.0186281)  
* Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLOS Medicine, 2*(8), e124. [https\://doi.org/10.1371/journal.pmed.0020124](https://doi.org/10.1371/journal.pmed.0020124)  
* Jumper, J., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature, 596*, 583–589. [https\://doi.org/10.1038/s41586-021-03819-2](https://doi.org/10.1038/s41586-021-03819-2)  
* Köster, J., & Rahmann, S. (2012). Snakemake: A scalable bioinformatics workflow engine. *Bioinformatics, 28*(19), 2520–2522. [https\://doi.org/10.1093/bioinformatics/bts480](https://doi.org/10.1093/bioinformatics/bts480)  
* Lazic, S. E. (2010). The problem of pseudoreplication in neuroscientific studies: Is it affecting your analysis? *BMC Neuroscience, 11*, 5\. [https\://doi.org/10.1186/1471-2202-11-5](https://doi.org/10.1186/1471-2202-11-5)  
* Leek, J. T., Scharpf, R. B., Bravo, H. C., Simcha, D., Langmead, B., Johnson, W. E., Geman, D., Baggerly, K., & Irizarry, R. A. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature Reviews Genetics, 11*(10), 733–739. [https\://doi.org/10.1038/nrg2825](https://doi.org/10.1038/nrg2825)  
* Leonelli, S. (2016). *Data-centric biology: A philosophical study*. University of Chicago Press.  
* Marshall, B. J., & Warren, J. R. (1984). Unidentified curved bacilli in the stomach of patients with gastritis and peptic ulceration. *The Lancet, 323*(8390), 1311–1315. [https\://doi.org/10.1016/S0140-6736(84)91816-6](https://doi.org/10.1016/S0140-6736\(84\)91816-6)  
* Martin, A. R., Kanai, M., Kamatani, Y., Okada, Y., Neale, B. M., & Daly, M. J. (2019). Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics, 51*(4), 584–591. [https\://doi.org/10.1038/s41588-019-0379-x](https://doi.org/10.1038/s41588-019-0379-x)  
* Moreau, L., & Missier, P. (Eds.). (2013). *PROV-DM: The PROV data model*. W3C Recommendation. [https\://www\.w3.org/TR/prov-dm/](https://www.w3.org/TR/prov-dm/)  
* Nuzzo, R. (2014). Scientific method: Statistical errors. *Nature, 506*, 150–152. [https\://doi.org/10.1038/506150a](https://doi.org/10.1038/506150a)  
* Pearl, J. (2009). *Causality: Models, reasoning, and inference* (2nd ed.). Cambridge University Press.  
* Platt, J. R. (1964). Strong inference. *Science, 146*(3642), 347–353. [https\://doi.org/10.1126/science.146.3642.347](https://doi.org/10.1126/science.146.3642.347)  
* Popejoy, A. B., & Fullerton, S. M. (2016). Genomics is failing on diversity. *Nature, 538*, 161–164. [https\://doi.org/10.1038/538161a](https://doi.org/10.1038/538161a)  
* Popper, K. R. (1959). *The logic of scientific discovery*. Hutchinson.  
* Prinz, F., Schlange, T., & Asadullah, K. (2011). Believe it or not: How much can we rely on published data on potential drug targets? *Nature Reviews Drug Discovery, 10*, 712\. [https\://doi.org/10.1038/nrd3439-c1](https://doi.org/10.1038/nrd3439-c1)  
* Royall, R. (1997). *Statistical evidence: A likelihood paradigm*. Chapman & Hall.  
* Salter, S. J., Cox, M. J., Turek, E. M., Calus, S. T., Cookson, W. O., Moffatt, M. F., Turner, P., Parkhill, J., Loman, N. J., & Walker, A. W. (2014). Reagent and laboratory contamination can critically impact sequence-based microbiome analyses. *BMC Biology, 12*, 87\. [https\://doi.org/10.1186/s12915-014-0087-z](https://doi.org/10.1186/s12915-014-0087-z)  
* Sandve, G. K., Nekrutenko, A., Taylor, J., & Hovig, E. (2013). Ten simple rules for reproducible computational research. *PLOS Computational Biology, 9*(10), e1003285. [https\://doi.org/10.1371/journal.pcbi.1003285](https://doi.org/10.1371/journal.pcbi.1003285)  
* Schnoes, A. M., Brown, S. D., Dodevski, I., & Babbitt, P. C. (2009). Annotation error in public databases: Misannotation of molecular function in enzyme superfamilies. *PLOS Computational Biology, 5*(12), e1000605. [https\://doi.org/10.1371/journal.pcbi.1000605](https://doi.org/10.1371/journal.pcbi.1000605)  
* Silberzahn, R., et al. (2018). Many analysts, one data set: Making transparent how variations in analytic choices affect results. *Advances in Methods and Practices in Psychological Science, 1*(3), 337–356. [https\://doi.org/10.1177/2515245917747646](https://doi.org/10.1177/2515245917747646)  
* Simmons, J. P., Nelson, L. D., & Simonsohn, U. (2011). False-positive psychology: Undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science, 22*(11), 1359–1366. [https\://doi.org/10.1177/0956797611417632](https://doi.org/10.1177/0956797611417632)  
* Soiland-Reyes, S., et al. (2022). Packaging research artefacts with RO-Crate. *Data Science, 5*(2), 97–138. [https\://doi.org/10.3233/DS-210053](https://doi.org/10.3233/DS-210053)  
* Steegen, S., Tuerlinckx, F., Gelman, A., & Vanpaemel, W. (2016). Increasing transparency through a multiverse analysis. *Perspectives on Psychological Science, 11*(5), 702–712. [https\://doi.org/10.1177/1745691616658637](https://doi.org/10.1177/1745691616658637)  
* Sumner, P., et al. (2014). The association between exaggeration in health related science news and academic press releases: Retrospective observational study. *BMJ, 349*, g7015. [https\://doi.org/10.1136/bmj.g7015](https://doi.org/10.1136/bmj.g7015)  
* Toulmin, S. E. (1958). *The uses of argument*. Cambridge University Press.  
* UniProt Consortium. (2023). UniProt: The Universal Protein Knowledgebase in 2023\. *Nucleic Acids Research, 51*(D1), D523–D531. [https\://doi.org/10.1093/nar/gkac1052](https://doi.org/10.1093/nar/gkac1052)  
* Varadi, M., et al. (2022). AlphaFold Protein Structure Database: Massively expanding the structural coverage of protein-sequence space with high-accuracy models. *Nucleic Acids Research, 50*(D1), D439–D444. [https\://doi.org/10.1093/nar/gkab1061](https://doi.org/10.1093/nar/gkab1061)  
* Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133. [https\://doi.org/10.1080/00031305.2016.1154108](https://doi.org/10.1080/00031305.2016.1154108)  
* Wilkinson, M. D., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018\. [https\://doi.org/10.1038/sdata.2016.18](https://doi.org/10.1038/sdata.2016.18)  
* Ziemann, M., Eren, Y., & El-Osta, A. (2016). Gene name errors are widespread in the scientific literature. *Genome Biology, 17*, 177\. [https\://doi.org/10.1186/s13059-016-1044-7](https://doi.org/10.1186/s13059-016-1044-7)