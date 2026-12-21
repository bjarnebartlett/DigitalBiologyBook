# **\*\*\*** This chapter was started by Claude on November 30th, 2026 with the following seed prompt:  I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:

# Chapter ID: Quantitative Inference in Biology

1. # Biological Variation (Why biological systems vary)

   1. # technical variation

      2. # measurement variation

      3. # biological variation

   2. # Sampling

      1. # Populations

      2. # Samples

      3. # Bias

   3. # Probability

      1. # conditional probability

      2. # Bayes theorem

      3. # Likelihood

   4. # Statistical Inference

      1. # hypothesis testing

      2. # confidence intervals

      3. # P-values

   5. # Effect Sizes

      1. # Don't ask Is this significant?

         1. # Scientists ask: Is it important?

   6. # Multiple Testing

      1. # false discovery rate

      2. # Benjamini-Hochberg

      3. # thousands of genes simultaneously

   7. # Reproducibility

      1. # Replication

      2. # Validation

      3. # robustness

# Please provide references.

# Claude finished with this message:  I've written the chapter as a doc, [Chapter I D: Quantitative Inference in Biology](https://claude.ai/artifact/2KfHgqjPYrbchphorPYdZ8). It follows all seven parts of your outline and ends with 53 references in author–year style. You can edit it directly or leave comments and I'll revise.

# I wrote the references from memory and didn't look them up online, so please check the volume and page numbers before it goes to print.

# \*\*\*

# 

# **Chapter I D: Quantitative Inference in Biology**

Nov 30, 2026 · @Bart

Every biological measurement is a single draw from a noisy, variable world, and the job of quantitative inference is to say what that draw tells us about the world it came from. A sequencer reports 1,412 reads for a gene; a plate reader reports an optical density of 0.63; a mouse loses 2.1 grams. None of these numbers is *the* answer. Each is the sum of a true signal, the quirks of the instrument, the hands of the experimenter, and the individuality of the organism.

Computing has changed the scale of this problem rather than its nature. A 1950s geneticist might test one hypothesis per experiment. A modern single-cell study tests tens of thousands of genes across hundreds of thousands of cells in an afternoon. The logic of inference that served the geneticist still applies, but its failure modes are now amplified by automation: a flawed assumption is no longer wrong once, it is wrong twenty thousand times.

This chapter builds the reasoning tools a digital biologist needs to turn data into defensible claims. We move in seven steps:

1. **Variation** — where the noise in biological data comes from, and why some of it is the signal.  
2. **Sampling** — how the cells, patients or organisms we measure relate to the populations we care about.  
3. **Probability** — the language for reasoning under uncertainty, including Bayes' theorem and likelihood.  
4. **Statistical inference** — hypothesis tests, confidence intervals and p-values, and what each does and does not mean.  
5. **Effect sizes** — moving from "Is it significant?" to "Is it important?"  
6. **Multiple testing** — controlling false discoveries when thousands of tests run at once.  
7. **Reproducibility** — replication, validation and robustness as the final arbiters of truth.

Throughout, the emphasis is on intuition and judgement rather than formula. Excellent textbook treatments exist for the mathematics (Whitlock & Schluter 2020; Holmes & Huber 2019); our aim is to show why these ideas matter when biology becomes data.

## **1\. Biological Variation: Why Biological Systems Vary**

No two measurements of a living system agree exactly, and the first task of inference is to ask *why*. Variation is not one thing. It has at least three sources, each with a different cause, a different remedy, and a different meaning for the conclusions we draw.

| Source | What causes it | Example | How to handle it |
| :---- | :---- | :---- | :---- |
| Technical | The experimental procedure | Two library preps from the same RNA give different counts | Standardise protocols; randomise; model batch |
| Measurement | The instrument and readout | Pipetting error; detector noise; sequencing depth | Calibrate; take technical replicates; report precision |
| Biological | Real differences between organisms, cells or time points | Two genetically identical mice differ in tumour size | Take biological replicates; sample broadly; model it |

### **1.1 Technical variation**

Technical variation arises from how an experiment is carried out: which day it ran, which reagent lot was used, who did the extraction, which lane of the flow cell a sample landed on. It is the variation you would see if you processed the *same* biological material twice through the whole workflow.

Its most dangerous form is the **batch effect**, a systematic shift shared by all samples processed together. Leek and colleagues (2010) showed that batch effects are pervasive in high-throughput genomics and can masquerade as biology. If all treated samples were sequenced on Monday and all controls on Tuesday, no statistical method can separate "treatment" from "Tuesday". The defence is design, not analysis: randomise samples across batches, balance groups within each batch, and record every processing variable so it can be modelled later.

### **1.2 Measurement variation**

Measurement variation is the noise added by the act of reading out a quantity. A balance is accurate to ±0.1 mg; a qPCR cycle threshold wobbles by a fraction of a cycle; a sequencer samples molecules at random, so a transcript present at low abundance may yield 3 reads in one run and 7 in the next. That last example is not a flaw in the machine. Counting a finite number of molecules is inherently a sampling process, which is why read counts are modelled with Poisson or negative binomial distributions (Love, Huber & Anders 2014).

Two properties matter. **Precision** is how closely repeated measurements agree. **Accuracy** (or bias) is how close they are, on average, to the true value. A miscalibrated instrument can be precise and wrong. Methods for assessing agreement between instruments, such as the Bland–Altman approach, make this distinction explicit (Bland & Altman 1986).

### **1.3 Biological variation**

Biological variation is the genuine difference between living units: between people, between mice, between cells in the same dish, and within one cell over time. Unlike technical and measurement noise, it is not an error to be eliminated. It is part of the phenomenon under study.

Even genetically identical cells in identical environments differ. Elowitz and colleagues (2002) placed two copies of the same promoter driving different fluorescent proteins in single *E. coli* cells and showed that expression fluctuates both between cells and between the two copies in one cell. This stochastic gene expression has consequences for cell fate, drug resistance and development (Raj & van Oudenaarden 2008). At the organism level, sex, age, microbiome, circadian time and genetic background all shape the response to a treatment, which is why funders now require sex to be considered as a biological variable (Clayton & Collins 2014).

The practical lesson is the distinction between **technical replicates** (the same biological sample measured repeatedly) and **biological replicates** (independent biological units). Only biological replicates tell you whether a result generalises. Treating ten wells from one culture, or a thousand cells from one mouse, as ten or a thousand independent observations is **pseudoreplication** (Hurlbert 1984; Lazic 2010). It produces confidence that the data cannot support.

*A useful habit: before any analysis, write down the experimental unit — the smallest unit that was independently assigned to a treatment. That unit, not the number of rows in your data file, sets your sample size.*

## **2\. Sampling**

We almost never measure the thing we want to know about. We measure a sample and reason outward to a population, and every inference in biology is only as good as that bridge.

### **2.1 Populations**

A **population** is the complete set of units about which we want to draw conclusions. In biology it is rarely as obvious as it sounds. "Patients with type 2 diabetes" might mean all current patients worldwide, patients at one hospital, or every patient who will ever have the disease. "Hepatocytes" might mean all liver cells in one mouse, in the C57BL/6 strain, or in mammals.

Populations are described by **parameters**: the true mean expression of a gene, the true proportion of carriers of an allele, the true difference in survival between two treatments. Parameters are fixed but unknown. Conventionally they are written with Greek letters (μ for a mean, σ for a standard deviation, π for a proportion).

Defining the target population explicitly, before data collection, is the single most effective guard against overreaching conclusions. A drug tested only in young male mice of one inbred strain has told us about young male mice of one inbred strain.

### **2.2 Samples**

A **sample** is the subset of the population that we actually observe. Summaries of a sample — the sample mean x̄, the sample standard deviation *s* — are **statistics**, and they are our estimates of the population parameters.

The central fact of sampling is that statistics vary from sample to sample. Draw ten mice and the mean weight is 24.3 g; draw ten more and it is 25.1 g. The spread of a statistic across hypothetical repeated samples is its **sampling distribution**, and its standard deviation is the **standard error**. For a mean:

\\mathrm{SE}(\\bar{x}) \= \\frac{s}{\\sqrt{n}}  
Two consequences follow. First, uncertainty shrinks only with the square root of sample size: to halve the standard error you need four times as many samples. Second, the **central limit theorem** says that the sampling distribution of a mean tends towards a normal distribution as *n* grows, even when the underlying data are skewed. This is why so many methods work reasonably well on messy biological data, and also why they can fail when *n* is very small.

It is important not to confuse the standard deviation (how variable individuals are) with the standard error (how precisely we know the mean). Error bars in figures must say which they show (Cumming, Fidler & Vaux 2007).

Small samples carry another cost: low **statistical power**, the probability of detecting an effect that really exists. Button and colleagues (2013) estimated that the median power of neuroscience studies was around 20%. Underpowered studies not only miss real effects; the effects they do report tend to be exaggerated, because only the luckiest overestimates cross the significance threshold. Sample size should therefore be planned in advance with a power calculation (Cohen 1988).

### **2.3 Bias**

Random sampling error averages out as *n* grows. **Bias** does not. Bias is a systematic difference between what the sample tells us and the truth about the population, and no amount of extra data removes it.

Common forms in biology include:

* **Selection bias** — the sample is not representative. Hospital patients are sicker than the general population; cells that survive dissociation for single-cell sequencing are not a random subset of the tissue.  
* **Ascertainment bias** — how units come to be studied depends on the outcome. Genetic variants discovered in families with severe disease will appear more penetrant than they are in the population.  
* **Survivorship bias** — only units that survive a process are observed, such as long-lived cell lines that have adapted to culture.  
* **Population representation bias** — in 2016 about 81% of participants in genome-wide association studies were of European ancestry (Popejoy & Fullerton 2016), limiting how well findings and polygenic scores transfer to other populations.  
* **Confounding** — a third variable drives both exposure and outcome, as when batch and treatment are aligned (Section 1.1).  
* **Observer and analysis bias** — knowing which group a sample belongs to influences measurement or the choice of analysis.

The classic remedies are design choices: **random sampling** to make the sample representative, **random assignment** of treatments to break links with confounders, **blinding** of experimenters and analysts, and **pre-registration** of analyses. Computation cannot rescue a biased sample, but it can help diagnose one — for example by checking whether principal components of the data align with batch rather than biology.

## **3\. Probability**

Probability is the language we use to reason about uncertain events, and it is the foundation on which every statistical method in this chapter rests. A probability is a number between 0 and 1\. It can be read as a long-run frequency (in 1,000 crosses, about 250 offspring will be homozygous recessive) or as a degree of belief (I am 90% confident this variant is pathogenic). The two readings underpin the frequentist and Bayesian schools of statistics, and a working biologist benefits from fluency in both.

### **3.1 Conditional probability**

Most biological questions are conditional. We rarely ask "What is the probability of disease?" but rather "What is the probability of disease *given* this genotype?" or "*given* a positive test?". The conditional probability of A given B is written P(A \| B):

P(A \\mid B) \= \\frac{P(A \\cap B)}{P(B)}  
Read it as: restrict attention to the cases where B happened, and ask what fraction of those also had A. Two events are **independent** when knowing one tells you nothing about the other, so P(A \| B) \= P(A). Independence is a strong assumption. Alleles at nearby loci are not independent (linkage disequilibrium); cells from the same animal are not independent (Section 1.3); expression levels of genes in the same pathway are not independent. Many analytical errors trace back to an unexamined assumption of independence.

The most common mistake with conditional probabilities is to swap them. P(positive test \| disease) is not P(disease \| positive test). The first is a property of the test; the second is what a patient wants to know. Confusing them is sometimes called the **prosecutor's fallacy**.

### **3.2 Bayes' theorem**

Bayes' theorem is the rule for turning one conditional probability into the other. It follows directly from the definition above and was published posthumously from the work of Thomas Bayes (Bayes 1763):

P(H \\mid D) \= \\frac{P(D \\mid H)\\, P(H)}{P(D)}  
Here H is a hypothesis and D the data. P(H) is the **prior**, our belief before seeing the data. P(D \| H) is the **likelihood** of the data under the hypothesis. P(H \| D) is the **posterior**, our updated belief. P(D) is a normalising constant: the overall probability of the data across all hypotheses.

**Worked example: a screening test.** A disease affects 1% of a population. A test detects 99% of true cases (sensitivity) and correctly clears 95% of healthy people (specificity). A person tests positive. What is the probability they have the disease?

| Group (per 10,000 people) | Test positive | Test negative | Total |
| :---- | :---- | :---- | :---- |
| Have disease | 99 | 1 | 100 |
| Do not have disease | 495 | 9,405 | 9,900 |
| Total | 594 | 9,406 | 10,000 |

Of 594 positives, only 99 have the disease: P(disease \| positive) \= 99 / 594 ≈ 17%. A test that is "99% accurate" yields mostly false alarms because the prior is low. The same arithmetic governs variant calling, protein function prediction and every genome-wide screen: when true positives are rare, even a good classifier produces many false positives. This insight returns in Section 6\.

Bayesian methods are now everywhere in computational biology, from phylogenetic inference (Huelsenbeck & Ronquist 2001\) to the shrinkage of noisy fold-change estimates in RNA-seq (Love, Huber & Anders 2014). Their strength is that they combine prior knowledge with data explicitly; their weakness is that the answer depends on the prior, which must be justified.

### **3.3 Likelihood**

The **likelihood** turns probability around. Probability asks: given a model with fixed parameters, how probable are various data? Likelihood asks: given the data we actually observed, how well does each possible parameter value explain them? Formally, the likelihood of a parameter θ is the probability of the observed data treated as a function of θ:

L(\\theta \\mid x) \= P(x \\mid \\theta)  
The idea is due to R. A. Fisher (1922). Note that a likelihood is not a probability of θ: likelihoods across all values of θ need not sum to 1\.

**Worked example: a Mendelian cross.** In a monohybrid cross, 7 of 10 offspring show the dominant phenotype. Under a binomial model with probability *p* of the dominant phenotype:

L(p) \= \\binom{10}{7} p^{7} (1-p)^{3}  
The value of *p* that makes the data most probable — the **maximum likelihood estimate** — is 7/10 \= 0.7. We can also compare hypotheses directly. Mendel's 3:1 ratio predicts *p* \= 0.75; a null of no dominance predicts *p* \= 0.5. The **likelihood ratio** L(0.75) / L(0.5) ≈ 2.1, so the data favour the Mendelian hypothesis about twofold — weak evidence, as you would expect from only ten offspring.

Likelihood is the engine inside a large share of computational biology: maximum-likelihood phylogenetics (Felsenstein 1981), generalised linear models for count data, hidden Markov models for gene finding and sequence alignment, and the likelihood ratio tests used to compare nested models. It is also the bridge between the two schools: frequentists maximise it, Bayesians multiply it by a prior (Edwards 1972; Royall 1997).

## **4\. Statistical Inference**

Statistical inference is the formal process of drawing conclusions about population parameters from sample statistics, with an honest account of the uncertainty. Three tools dominate the biological literature: hypothesis tests, confidence intervals and p-values. They are closely related, frequently misused, and most useful when reported together.

### **4.1 Hypothesis testing**

A hypothesis test is a decision procedure. Its modern form blends two historical traditions: Fisher's significance testing (Fisher 1925\) and the decision framework of Neyman and Pearson (1933).

The procedure runs as follows:

1. State a **null hypothesis** H₀, usually of no effect (the knockout does not change expression; the drug does not change survival), and an **alternative** H₁.  
2. Choose a **test statistic** that measures how far the data depart from H₀ — for example the t statistic, the difference in means divided by its standard error.  
3. Work out the distribution of that statistic if H₀ were true. This can come from theory (the t, χ² or F distributions; Student 1908; Pearson 1900\) or by simulation (permutation tests, the bootstrap).  
4. Compare the observed statistic with that distribution and decide whether to reject H₀ at a pre-chosen **significance level** α, conventionally 0.05.

Two kinds of error are possible:

|  | H₀ true (no effect) | H₀ false (real effect) |
| :---- | :---- | :---- |
| Reject H₀ | **Type I error** (false positive), rate α | Correct detection, rate 1 − β (power) |
| Do not reject H₀ | Correct | **Type II error** (false negative), rate β |

The choice of test must match the data. Counts call for Poisson or negative binomial models, proportions for binomial or χ² tests, skewed continuous data for transformations or rank-based tests, and paired or repeated measurements for paired or mixed-effects models that respect the dependency between observations. A test applied to data that violate its assumptions answers a question nobody asked.

Two cautions apply. "Not significant" does not mean "no effect"; it may simply mean the study was too small (Altman & Bland 1995). And a binary significant / not-significant verdict throws away most of the information in the data, which is why the American Statistical Association has urged researchers to move beyond bright-line thresholds (Wasserstein, Schirm & Lazar 2019).

### **4.2 Confidence intervals**

A **confidence interval** (CI) gives a range of plausible values for a parameter rather than a yes/no verdict. A 95% CI for a mean, using the t distribution, is:

\\bar{x} \\pm t\_{0.975,\\, n-1} \\cdot \\frac{s}{\\sqrt{n}}  
Its interpretation is subtle. The parameter is fixed; the interval is what varies. If we repeated the experiment many times, 95% of intervals constructed this way would contain the true value. It is *not* strictly correct to say there is a 95% probability that the true value lies in this particular interval — that is the interpretation of a Bayesian **credible interval**.

Confidence intervals carry more information than a test. Their location shows the size of the estimated effect; their width shows its precision. An interval for a fold change of 1.8 to 2.4 tells a very different story from one of 1.01 to 9.5, even though both exclude 1 and both would be "significant". An interval that is wide and includes zero tells us the study could not tell the difference between no effect and a large one. For these reasons, many journals and methodologists recommend reporting estimates with CIs as the primary result (Cumming 2014; Krzywinski & Altman 2013).

### **4.3 P-values**

The **p-value** is the probability, *assuming the null hypothesis is true*, of obtaining a test statistic at least as extreme as the one observed. A small p-value means the data would be surprising if there were no effect.

It is easiest to state what a p-value is *not*. The American Statistical Association's statement on p-values (Wasserstein & Lazar 2016\) set out six principles; in summary:

* A p-value is **not** the probability that the null hypothesis is true. That requires Bayes' theorem and a prior (Section 3.2).  
* A p-value is **not** the probability that the result occurred by chance.  
* A p-value does **not** measure the size or importance of an effect. A trivial effect can have a tiny p-value with enough data.  
* p \= 0.049 and p \= 0.051 are not meaningfully different, and conclusions should not flip between them.  
* A p-value cannot be interpreted without knowing how many analyses were run and how the reported one was chosen.

P-values are also highly variable from one replicate experiment to the next. Halsey and colleagues (2015) showed that a study with typical power can return p \= 0.001 or p \= 0.3 on exact repetition, simply from sampling variation. A single p-value is therefore weak evidence about whether a result will replicate.

Finally, analytical flexibility inflates false positives. Choosing among outlier rules, normalisations, covariates or subgroups after seeing the data — what Simmons, Nelson and Simonsohn (2011) called researcher degrees of freedom, and Gelman and Loken (2014) the "garden of forking paths" — can make a nominal 5% error rate much larger. Computational pipelines, with their many tunable parameters, are especially exposed. Pre-specifying the analysis, and recording every choice in version-controlled code, is the remedy.

## **5\. Effect Sizes**

### **Don't ask "Is this significant?" Ask "Is it important?"**

Statistical significance tells us whether an effect is distinguishable from zero; it says nothing about whether the effect matters. That question is answered by the **effect size**: a quantitative measure of how large a difference or association is, ideally in units a biologist or clinician can interpret (Sullivan & Feinn 2012; Nakagawa & Cuthill 2007).

The distinction becomes critical at the scale of modern data. Because the standard error shrinks with √n, *any* non-zero effect becomes significant with enough samples. In a biobank of 500,000 people, a genetic variant that raises height by a millimetre can reach p \< 10⁻²⁰. In a single-cell dataset of 200,000 cells, a gene whose expression differs by 3% between clusters can return a p-value indistinguishable from zero. The p-value in these cases measures the size of the dataset as much as the size of the effect. Conversely, a small pilot study may find a large and biologically important effect that fails to reach p \< 0.05.

The scientist's question is therefore not "Is it significant?" but **"Is it important?"** — and importance is a biological, clinical or ecological judgement, informed by the effect size and its confidence interval.

### **Common effect size measures**

| Measure | Used for | Interpretation |
| :---- | :---- | :---- |
| Raw difference in means | Any continuous outcome in natural units | "Treated mice weighed 2.1 g less (95% CI 1.2 to 3.0 g)" |
| Log₂ fold change | Gene and protein expression | 1 \= doubling; −1 \= halving |
| Cohen's *d* (standardised mean difference) | Comparing effects across studies or scales | Difference in SD units; 0.2, 0.5 and 0.8 are often called small, medium and large (Cohen 1988\) |
| Odds ratio, risk ratio | Binary outcomes; case–control and GWAS | 1 \= no association; GWAS odds ratios are typically 1.05–1.3 |
| Hazard ratio | Survival and time-to-event | Relative instantaneous risk over time |
| Correlation *r*, variance explained *R*² | Associations between continuous variables | Share of variation accounted for |

Cohen's *d* for two groups is:

d \= \\frac{\\bar{x}\_1 \- \\bar{x}\_2}{s\_{\\text{pooled}}}  
Cohen's small/medium/large labels were meant as a rough guide for the behavioural sciences, not as universal thresholds. In biology, what counts as large depends entirely on context. A 10% change in the expression of a dosage-sensitive transcription factor may be devastating; a 4-fold change in a stress-response gene may be routine.

### **Putting effect sizes to work**

* **Report the estimate and its interval first**, the p-value second. "Expression rose 2.3-fold (95% CI 1.7–3.1; p \= 0.0004)" is more informative than "p \< 0.001".  
* **Define importance before looking.** Clinical research uses the *minimal clinically important difference*; laboratory biology can likewise state in advance what effect size would matter, and power the study to detect it.  
* **Test against a threshold, not zero.** Instead of asking whether a gene's fold change differs from 1, ask whether it exceeds a biologically meaningful threshold, such as 1.5-fold. Tools such as DESeq2 support this directly (Love, Huber & Anders 2014).  
* **Use visualisations that show both.** The volcano plot, which places effect size (log₂ fold change) on the x-axis and statistical evidence (−log₁₀ p) on the y-axis, makes it obvious when a gene is significant but tiny, or large but uncertain.  
* **Beware the winner's curse.** Effects selected because they crossed a significance threshold are, on average, overestimates — especially in underpowered studies (Button et al. 2013). Independent replication gives a less biased estimate.

## **6\. Multiple Testing**

When many hypotheses are tested at once, some will look significant by chance alone, and the number of such false positives grows with the number of tests. This is the defining statistical problem of genomics, and handling it correctly is a core skill of digital biology.

### **6.1 Thousands of genes simultaneously**

A differential expression analysis of an RNA-seq experiment tests around 20,000 genes. Suppose the treatment has no effect on any of them. With α \= 0.05 per test, we expect about 20,000 × 0.05 \= **1,000 genes** to be called significant — every one a false positive. The p-values of truly null tests are uniformly distributed between 0 and 1, so 5% of them will always fall below 0.05.

The problem is not unique to transcriptomics. It arises in genome-wide association studies (millions of variants), proteomics, methylation arrays, CRISPR screens, single-cell marker discovery, and brain imaging. In a famous demonstration, Bennett and colleagues (2010) found apparently "active" voxels in an fMRI scan of a dead salmon shown photographs of people — an artefact that vanished once multiple comparisons were corrected. The same trap awaits any pipeline that loops a statistical test over features.

There are two broad strategies for controlling error across many tests.

**Family-wise error rate (FWER)** is the probability of making *even one* false positive across the whole family of tests. Without correction it rises quickly: for 20 independent tests at α \= 0.05, P(at least one false positive) \= 1 − 0.95²⁰ ≈ 64%. The **Bonferroni correction** controls FWER by testing each hypothesis at α/m, where m is the number of tests (Dunn 1961). For 20,000 genes that means p \< 2.5 × 10⁻⁶. The conventional GWAS threshold of p \< 5 × 10⁻⁸ is essentially a Bonferroni correction for about a million independent common variants (Pe'er et al. 2008). FWER control is appropriate when a single false positive is costly, but it is very conservative and sacrifices much power when m is large.

### **6.2 False discovery rate**

In discovery science we usually accept that a list of candidate genes will contain *some* false positives, as long as the proportion is controlled. The **false discovery rate** (FDR) is the expected proportion of false positives among all the tests we call significant:

\\mathrm{FDR} \= E\\\!\\left\[\\frac{V}{\\max(R, 1)}\\right\]  
where V is the number of false discoveries and R the total number of discoveries. Controlling FDR at 5% means that, on average, about 5% of the genes on your significant list are false leads. That is a statement about the list, not about any single gene.

The link to Bayes' theorem (Section 3.2) is direct. A p-value of 0.01 means something very different in a screen where 30% of genes respond than in one where 0.1% do. FDR methods implicitly account for this prior proportion of true effects.

### **6.3 The Benjamini–Hochberg procedure**

Benjamini and Hochberg (1995) gave a simple procedure that controls FDR at level q for independent (and many positively dependent) tests. It is one of the most cited papers in all of statistics.

1. Sort the m p-values from smallest to largest: p₍₁₎ ≤ p₍₂₎ ≤ … ≤ p₍m₎.  
2. For each rank i, compute the threshold (i / m) × q.  
3. Find the largest rank k for which p₍k₎ ≤ (k / m) × q.  
4. Reject the null hypotheses for all tests ranked 1 to k.

Equivalently, each test gets a **BH-adjusted p-value** (often loosely called a q-value): p₍i₎ × m / i, made monotone by taking the running minimum from the largest rank downwards. Tests with adjusted p ≤ q are significant.

**Worked example.** Ten genes are tested, with FDR controlled at q \= 0.05.

| Rank i | Raw p | BH threshold (i/10 × 0.05) | p ≤ threshold? | BH-adjusted p |
| :---- | :---- | :---- | :---- | :---- |
| 1 | 0.0005 | 0.005 | Yes | 0.005 |
| 2 | 0.002 | 0.010 | Yes | 0.010 |
| 3 | 0.004 | 0.015 | Yes | 0.013 |
| 4 | 0.012 | 0.020 | Yes | 0.030 |
| 5 | 0.019 | 0.025 | Yes | 0.038 |
| 6 | 0.031 | 0.030 | No | 0.052 |
| 7 | 0.048 | 0.035 | No | 0.069 |
| 8 | 0.21 | 0.040 | No | 0.263 |
| 9 | 0.47 | 0.045 | No | 0.522 |
| 10 | 0.82 | 0.050 | No | 0.820 |

The largest rank meeting its threshold is 5, so BH declares five genes significant. For comparison, using unadjusted p \< 0.05 would call seven, and Bonferroni (p \< 0.005) would call three. BH sits between the two: stricter than no correction, far more powerful than FWER control when m is large.

In R the whole procedure is one line, p.adjust(p, method \= "BH"); in Python, statsmodels.stats.multitest.multipletests(p, method="fdr\_bh").

### **Refinements and practical advice**

* **Storey's q-value** estimates the proportion of true nulls, π₀, from the p-value distribution and gains power when many hypotheses are truly non-null (Storey & Tibshirani 2003).  
* **Benjamini–Yekutieli** controls FDR under arbitrary dependence between tests, at some cost in power (Benjamini & Yekutieli 2001). Gene expression levels are correlated, though BH is generally robust in practice.  
* **Independent filtering** — removing genes with very low counts *before* correction, using a criterion independent of the test statistic — reduces m and increases power (Bourgon, Gentleman & Huber 2010). DESeq2 does this automatically.  
* **Local FDR and empirical Bayes** methods estimate the probability that each individual feature is null, building on the large-scale inference framework of Efron (2010).  
* **Always plot the p-value histogram.** A healthy result is flat with a spike near zero. A U-shape, a hump in the middle or a spike near 1 signals a misspecified model, a batch effect or a bug, and no correction will fix it.  
* **Count every test you ran**, not just the ones you report. Testing 20 subgroups and reporting the one that "worked" is multiple testing, even if only one p-value appears in the paper.

## **7\. Reproducibility**

A single study, however well analysed, is one sample from the space of possible experiments; a finding becomes knowledge only when it holds up again. The past fifteen years have shown how often it does not.

When scientists at Amgen tried to confirm 53 "landmark" preclinical cancer studies, they succeeded in only 6 (Begley & Ellis 2012); a similar internal review at Bayer found its in-house data matched published findings in roughly a quarter of projects (Prinz, Schlange & Asadullah 2011). In a *Nature* survey of 1,576 researchers, more than 70% reported having failed to reproduce another scientist's experiment (Baker 2016). The Reproducibility Project: Cancer Biology repeated 50 experiments from 23 high-impact papers and found replication effect sizes were, on median, 85% smaller than the originals (Errington et al. 2021). Ioannidis (2005) had predicted this pattern from first principles: small studies, small effects, flexible analyses and many tested hypotheses together mean that a large share of published positive findings will be false.

The ideas in this chapter explain why. Low power (Section 2.2) and the winner's curse (Section 5\) inflate published effects. Uncorrected multiple testing (Section 6\) and analytical flexibility (Section 4.3) generate false positives. Batch effects and biased samples (Sections 1 and 2\) produce real but non-biological signals. Reproducibility is the safeguard that catches all of them.

Terminology varies between fields. Here we follow the usage of the US National Academies (2019) and separate three ideas.

### **7.1 Replication**

**Replication** means obtaining consistent results when a study is repeated with *new data*: new samples, new animals, often a new lab. It tests whether a finding is a property of nature or of one particular experiment.

Replication happens at several levels, and it matters which one a claim rests on (Blainey, Krzywinski & Altman 2014):

* **Technical replication** — re-measuring the same material. Assesses measurement precision only.  
* **Biological replication** — independent organisms or cultures in the same study. Assesses whether the effect holds across biological variation.  
* **Independent replication** — a separate study, ideally by a different team. Assesses whether the effect holds across labs, reagents, and unrecorded local conditions.

A related but distinct goal is **computational reproducibility**: obtaining the same numbers from the *same data* using the original code. It is the minimum standard for a digital biologist, and it is achievable. Practices include version-controlling all analysis code, recording software versions and random seeds, using containers or environment files, automating pipelines with workflow managers such as Snakemake or Nextflow, and depositing raw data in public repositories under the FAIR principles (Sandve et al. 2013; Wilkinson et al. 2016).

### **7.2 Validation**

**Validation** means confirming a result by an *independent route*. Replication repeats the same kind of experiment; validation asks whether a different kind of evidence agrees.

* **Orthogonal experimental validation.** A gene flagged by RNA-seq is confirmed by qPCR or in situ hybridisation; a protein change by western blot; a CRISPR screen hit by individual knockouts with independent guides. Each method has different failure modes, so agreement is strong evidence.  
* **Independent cohort validation.** A biomarker or genetic association discovered in one population is tested in another, ideally with different ancestry, recruitment and technology.  
* **Held-out data in predictive models.** A classifier trained to predict disease from expression profiles must be evaluated on samples it never saw during training or tuning. **Data leakage** — letting information from the test set influence feature selection, normalisation or hyperparameter choice — produces impressive accuracy that collapses on new data. Leakage is easy to introduce in computational pipelines and is a recurring cause of failed machine-learning results in biomedicine.  
* **Functional validation.** Showing that perturbing the candidate produces the predicted phenotype moves a finding from association towards mechanism.

### **7.3 Robustness**

**Robustness** means that a conclusion survives reasonable changes to how the data are analysed. Every analysis involves choices: normalisation method, outlier rule, filtering threshold, covariates, model family, clustering resolution. If the conclusion holds only under one particular combination, it is fragile.

The scale of this problem was shown when 70 independent teams analysed the same fMRI dataset to test the same nine hypotheses: no two teams chose identical workflows, and their conclusions varied substantially (Botvinik-Nezer et al. 2020). Similar exercises in other fields give the same message.

Practical tools for assessing robustness include:

* **Sensitivity analysis** — rerunning the analysis under alternative reasonable choices and reporting whether conclusions change.  
* **Multiverse analysis** — systematically running every defensible combination of choices and reporting the distribution of results, not just one (Steegen et al. 2016).  
* **Resampling** — using the bootstrap or cross-validation to check whether results, such as cell clusters or selected features, are stable across subsets of the data.  
* **Pre-registration and registered reports** — fixing the primary analysis before the data are seen, so that exploratory analyses are clearly labelled as such.  
* **Triangulation** — seeking agreement across different methods, models and datasets, each with different weaknesses.

Replication, validation and robustness answer three different questions: Does it happen again? Does independent evidence agree? Does it depend on how I looked? A claim that passes all three is one worth building on.

## **Chapter Summary**

Quantitative inference is a chain, and a conclusion is only as strong as its weakest link.

1. **Variation** has technical, measurement and biological sources. Only biological replicates support general claims; batch effects must be designed out, not analysed away.  
2. **Sampling** links what we measure to what we want to know. Standard errors shrink with √n, but bias does not shrink at all.  
3. **Probability** gives the rules for uncertainty. Bayes' theorem shows why rare true effects make positive results unreliable; likelihood measures how well parameters explain data.  
4. **Inference** tools — tests, intervals, p-values — answer narrow questions. A p-value is not the probability that the null is true, and "not significant" is not "no effect".  
5. **Effect sizes** with confidence intervals answer the question that matters: is the effect large enough to be important?  
6. **Multiple testing** is unavoidable when thousands of features are tested. The Benjamini–Hochberg procedure controls the false discovery rate and is the default for genomics.  
7. **Reproducibility** — replication, validation and robustness — is the final test that every claim must pass.

The next generation of biological discovery will be computational at its core. Its credibility will depend less on how much data we generate than on how carefully we reason from it.

## **References**

* Altman, D. G. & Bland, J. M. (1995). Absence of evidence is not evidence of absence. *BMJ*, 311, 485\.  
* Baker, M. (2016). 1,500 scientists lift the lid on reproducibility. *Nature*, 533, 452–454.  
* Bayes, T. (1763). An essay towards solving a problem in the doctrine of chances. *Philosophical Transactions of the Royal Society of London*, 53, 370–418.  
* Begley, C. G. & Ellis, L. M. (2012). Raise standards for preclinical cancer research. *Nature*, 483, 531–533.  
* Benjamini, Y. & Hochberg, Y. (1995). Controlling the false discovery rate: a practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B*, 57(1), 289–300.  
* Benjamini, Y. & Yekutieli, D. (2001). The control of the false discovery rate in multiple testing under dependency. *Annals of Statistics*, 29(4), 1165–1188.  
* Bennett, C. M., Baird, A. A., Miller, M. B. & Wolford, G. L. (2010). Neural correlates of interspecies perspective taking in the post-mortem Atlantic salmon: an argument for proper multiple comparisons correction. *Journal of Serendipitous and Unexpected Results*, 1(1), 1–5.  
* Blainey, P., Krzywinski, M. & Altman, N. (2014). Points of significance: Replication. *Nature Methods*, 11, 879–880.  
* Bland, J. M. & Altman, D. G. (1986). Statistical methods for assessing agreement between two methods of clinical measurement. *The Lancet*, 327(8476), 307–310.  
* Botvinik-Nezer, R. et al. (2020). Variability in the analysis of a single neuroimaging dataset by many teams. *Nature*, 582, 84–88.  
* Bourgon, R., Gentleman, R. & Huber, W. (2010). Independent filtering increases detection power for high-throughput experiments. *PNAS*, 107(21), 9546–9551.  
* Button, K. S. et al. (2013). Power failure: why small sample size undermines the reliability of neuroscience. *Nature Reviews Neuroscience*, 14, 365–376.  
* Clayton, J. A. & Collins, F. S. (2014). NIH to balance sex in cell and animal studies. *Nature*, 509, 282–283.  
* Cohen, J. (1988). *Statistical Power Analysis for the Behavioral Sciences* (2nd ed.). Lawrence Erlbaum.  
* Cumming, G. (2014). The new statistics: why and how. *Psychological Science*, 25(1), 7–29.  
* Cumming, G., Fidler, F. & Vaux, D. L. (2007). Error bars in experimental biology. *Journal of Cell Biology*, 177(1), 7–11.  
* Dunn, O. J. (1961). Multiple comparisons among means. *Journal of the American Statistical Association*, 56(293), 52–64.  
* Edwards, A. W. F. (1972). *Likelihood*. Cambridge University Press.  
* Efron, B. (2010). *Large-Scale Inference: Empirical Bayes Methods for Estimation, Testing, and Prediction*. Cambridge University Press.  
* Elowitz, M. B., Levine, A. J., Siggia, E. D. & Swain, P. S. (2002). Stochastic gene expression in a single cell. *Science*, 297, 1183–1186.  
* Errington, T. M. et al. (2021). Investigating the replicability of preclinical cancer biology. *eLife*, 10, e71601.  
* Felsenstein, J. (1981). Evolutionary trees from DNA sequences: a maximum likelihood approach. *Journal of Molecular Evolution*, 17, 368–376.  
* Fisher, R. A. (1922). On the mathematical foundations of theoretical statistics. *Philosophical Transactions of the Royal Society A*, 222, 309–368.  
* Fisher, R. A. (1925). *Statistical Methods for Research Workers*. Oliver & Boyd.  
* Gelman, A. & Loken, E. (2014). The statistical crisis in science. *American Scientist*, 102(6), 460–465.  
* Halsey, L. G., Curran-Everett, D., Vowler, S. L. & Drummond, G. B. (2015). The fickle P value generates irreproducible results. *Nature Methods*, 12, 179–185.  
* Holmes, S. & Huber, W. (2019). *Modern Statistics for Modern Biology*. Cambridge University Press.  
* Huelsenbeck, J. P. & Ronquist, F. (2001). MRBAYES: Bayesian inference of phylogenetic trees. *Bioinformatics*, 17(8), 754–755.  
* Hurlbert, S. H. (1984). Pseudoreplication and the design of ecological field experiments. *Ecological Monographs*, 54(2), 187–211.  
* Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLoS Medicine*, 2(8), e124.  
* Krzywinski, M. & Altman, N. (2013). Points of significance: Importance of being uncertain. *Nature Methods*, 10, 809–810.  
* Lazic, S. E. (2010). The problem of pseudoreplication in neuroscientific studies: is it affecting your analysis? *BMC Neuroscience*, 11, 5\.  
* Leek, J. T. et al. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature Reviews Genetics*, 11, 733–739.  
* Love, M. I., Huber, W. & Anders, S. (2014). Moderated estimation of fold change and dispersion for RNA-seq data with DESeq2. *Genome Biology*, 15, 550\.  
* Nakagawa, S. & Cuthill, I. C. (2007). Effect size, confidence interval and statistical significance: a practical guide for biologists. *Biological Reviews*, 82(4), 591–605.  
* National Academies of Sciences, Engineering, and Medicine (2019). *Reproducibility and Replicability in Science*. The National Academies Press.  
* Neyman, J. & Pearson, E. S. (1933). On the problem of the most efficient tests of statistical hypotheses. *Philosophical Transactions of the Royal Society A*, 231, 289–337.  
* Pearson, K. (1900). On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling. *Philosophical Magazine*, 50(302), 157–175.  
* Pe'er, I., Yelensky, R., Altshuler, D. & Daly, M. J. (2008). Estimation of the multiple testing burden for genomewide association studies of nearly all common variants. *Genetic Epidemiology*, 32(4), 381–385.  
* Popejoy, A. B. & Fullerton, S. M. (2016). Genomics is failing on diversity. *Nature*, 538, 161–164.  
* Prinz, F., Schlange, T. & Asadullah, K. (2011). Believe it or not: how much can we rely on published data on potential drug targets? *Nature Reviews Drug Discovery*, 10, 712\.  
* Raj, A. & van Oudenaarden, A. (2008). Nature, nurture, or chance: stochastic gene expression and its consequences. *Cell*, 135(2), 216–226.  
* Royall, R. (1997). *Statistical Evidence: A Likelihood Paradigm*. Chapman & Hall.  
* Sandve, G. K., Nekrutenko, A., Taylor, J. & Hovig, E. (2013). Ten simple rules for reproducible computational research. *PLoS Computational Biology*, 9(10), e1003285.  
* Simmons, J. P., Nelson, L. D. & Simonsohn, U. (2011). False-positive psychology: undisclosed flexibility in data collection and analysis allows presenting anything as significant. *Psychological Science*, 22(11), 1359–1366.  
* Steegen, S., Tuerlinckx, F., Gelman, A. & Vanpaemel, W. (2016). Increasing transparency through a multiverse analysis. *Perspectives on Psychological Science*, 11(5), 702–712.  
* Storey, J. D. & Tibshirani, R. (2003). Statistical significance for genomewide studies. *PNAS*, 100(16), 9440–9445.  
* Student \[Gosset, W. S.\] (1908). The probable error of a mean. *Biometrika*, 6(1), 1–25.  
* Sullivan, G. M. & Feinn, R. (2012). Using effect size — or why the P value is not enough. *Journal of Graduate Medical Education*, 4(3), 279–282.  
* Wasserstein, R. L. & Lazar, N. A. (2016). The ASA statement on p-values: context, process, and purpose. *The American Statistician*, 70(2), 129–133.  
* Wasserstein, R. L., Schirm, A. L. & Lazar, N. A. (2019). Moving to a world beyond "p \< 0.05". *The American Statistician*, 73(sup1), 1–19.  
* Whitlock, M. C. & Schluter, D. (2020). *The Analysis of Biological Data* (3rd ed.). Macmillan Learning.  
* Wilkinson, M. D. et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data*, 3, 160018\.