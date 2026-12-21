# \*\*\* This chapter started using Claude on November 30th, 2026, using the following seed prompt:

I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:

Chapter I B: The Importance of Biological Data as Evidence

1. Case Studies:  
   1. Why do cancers recur?  
   2. How do variants cause disease?  
   3. Why do antibiotics fail?  
   4. How do pandemics emerge?

Please provide references.

Claude returned this message:

**Two things worth flagging: I checked the TRACERx, Ding, Claussnitzer and Findlay citations against publisher records, but the rest are from standard bibliographic knowledge and need verification before publication — there's a note at the end of the references saying so. And on the pandemic origins case, I framed the unresolved part as a surveillance-and-data-access problem rather than taking a side, which fits the chapter's argument; tell me if you'd rather it be more or less committal.** 

\*\*\*

# **Chapter I B: The Importance of Biological Data as Evidence**

*Digital Biology* · draft Nov 30, 2026 · @Bart

## **Introduction: Evidence, Not Illustration**

Biology's hardest questions are not answered by theory. They are answered by data that was collected carefully enough to rule something out.

The previous section argued that biology has become a data science. That claim is easy to make and easy to trivialize. Plenty of fields now generate large files. What distinguishes modern biology is narrower and more consequential: biological measurement has become good enough, cheap enough, and repeatable enough that it can serve as *evidence* — the thing that settles a dispute about cause.

This matters because biology is a historical science. A tumour, an infection, an outbreak, and a genome are each the product of a particular contingent past. You cannot rerun a patient's cancer under different conditions. You cannot replay the first weeks of a pandemic. In physics, a controlled experiment substitutes for history; in much of biology, data must substitute for the experiment you cannot do. The sequence, the time series, the population frequency: these are the traces that history leaves behind, and reading them is how causal claims get made.

Four clinical and public-health questions make the point better than any abstract argument. Each was long answered with a plausible story, and in each case data overturned or sharply refined the story.

1. **Why do cancers recur?** The story was that treatment killed most cells and the rest grew back. The data showed that recurrence is the outcome of an evolutionary process with a measurable structure — one visible in sequence, before it is visible on a scan.  
2. **How do variants cause disease?** The story was that a mutation breaks a protein. The data showed that most disease-associated variation is non-coding, probabilistic, and only interpretable against a reference population.  
3. **Why do antibiotics fail?** The story was resistance by mutation. The data showed a mixture of acquired genes, mobile elements, population structure, and non-genetic survival, each requiring a different measurement to detect.  
4. **How do pandemics emerge?** The story was a single spillover event. The data showed emergence as a layered process of ecology, exposure, and onward transmission, reconstructable only from genomes read against time and place.

Read together, these cases are a short course in what makes biological data evidential: provenance, scale, a comparison group, repeated measurement over time, and an honest account of what the data cannot say.

## **Case Study 1: Why Do Cancers Recur?**

A cancer recurs because treatment applies a selective filter to a genetically diverse cell population, and the survivors of that filter are not a random sample. Sequencing data, not clinical reasoning, is what established this.

### **The story before the data**

The mid-twentieth-century model of recurrence was quantitative but not evolutionary. Treatment was assumed to kill a fixed fraction of tumour cells; if enough cells remained, the tumour regrew. Relapse was failure of dose or duration. The clinical response followed logically: more drug, for longer.

This model is not absurd, and it is not entirely wrong. But it predicts that a relapse should resemble the original tumour, because the surviving cells are a random residue of it. That prediction is testable the moment you can sequence both.

### **What the data showed**

The decisive experiments were paired-sample studies: sequence the tumour at diagnosis, sequence it again at relapse in the same patient, and compare.

Ding and colleagues did this with whole-genome sequencing of eight acute myeloid leukaemia patients, with matched normal skin as a baseline. The relapse genomes were not copies of the diagnostic ones. They found two recurring patterns — either the founding clone acquired additional mutations and became the relapse clone, or a *subclone* of the founding population survived therapy, gained mutations, and expanded. In every case, chemotherapy failed to eliminate the founding clone. Relapse-specific mutations were enriched for transversions, a signature consistent with damage inflicted by the cytotoxic therapy itself.

That last point deserves emphasis, because it inverts the simple model. Treatment is not only a filter; it is also a mutagen. The therapy that fails is, in part, shaping the disease that returns.

The same logic was then applied prospectively and at scale in solid tumours. TRACERx enrolled non-small-cell lung cancer patients at surgery and followed them to cure or recurrence, sampling multiple regions of each tumour rather than one biopsy. Multi-region sampling was the methodological key: a single biopsy of a heterogeneous tumour gives a confident but unrepresentative answer. Across 1,644 tumour regions from the first 421 patients, Frankell and colleagues found that many classical driver genes — including *TP53* and *KRAS* — were under ongoing subclonal selection, meaning the tumour was still evolving at the moment of resection. Patients whose tumours carried recent subclonal expansions had significantly shorter disease-free survival. Subclonal whole-genome doubling appeared in roughly a fifth of tumours.

A companion analysis of patients who went on to develop metastases distinguished monoclonal from polyclonal seeding and related it to where recurrence appeared, and noted the limits of radiological assessment in detecting what the genomes revealed.

### **Measuring what imaging cannot see**

If recurrence originates in a small surviving population, the practical question becomes whether that population can be detected before it is large enough to image. Circulating tumour DNA — fragments shed into blood — provides the measurement. Within TRACERx, Abbosh and colleagues tracked patient-specific mutations in plasma and detected molecular residual disease ahead of radiological relapse, with lead times that varied by tumour biology and site.

This is the clearest illustration of the chapter's theme. "Minimal residual disease" was a concept long before it was a measurement. As a concept it explained relapse after the fact. As a measurement, with a defined assay, a limit of detection, and a lead time, it becomes evidence capable of changing a decision — which is why trials now randomize on ctDNA status rather than treating every patient as though they harboured residual disease.

### **What the computing contributes**

None of these conclusions are visible in raw sequence. Getting from reads to an evolutionary claim requires an explicit computational chain:

* **Variant calling against a matched normal**, to separate somatic from inherited variation — the comparison group is what makes a mutation call meaningful.  
* **Clustering by variant allele frequency**, corrected for local copy number and tumour purity, to infer how many cell populations are present and their relative sizes.  
* **Phylogenetic reconstruction**, placing those populations on a tree so that "trunk" (early, shared) and "branch" (late, subclonal) events can be distinguished.  
* **Mutational signature decomposition**, attributing mutations to processes such as tobacco exposure, APOBEC activity, or chemotherapy.

Each step is an inference with error bars, and each depends on sampling design. The recurring methodological lesson of this case is that a single biopsy systematically understates heterogeneity: the data structure you can recover is bounded by the data structure you chose to collect.

### **What remains unresolved**

Genomics explains a great deal about recurrence and not all of it. Dormancy — why disseminated cells persist quietly for years — is poorly captured by DNA sequence, since it is largely a matter of cell state and microenvironment. Non-genetic drug tolerance, discussed again in the antibiotics case, produces survivors without mutations. And ctDNA assays have a floor: absence of detection is not absence of disease. These limits are not footnotes; they define where the next generation of measurement has to go.

## **Case Study 2: How Do Variants Cause Disease?**

A variant's effect is not a property you can read off the variant. It is an inference that requires a reference population, a functional measurement, or both — and for most variants in most genomes, we still cannot make it.

### **The story before the data**

The textbook model came from sickle-cell disease: one base change, one amino acid substitution, one altered protein, one disease. It is a beautiful result and a misleading template. It suggested that interpreting a genome was a decoding problem — find the broken letter, name the disease.

Two decades of population-scale data dismantled that expectation in three distinct ways.

### **First: most disease-associated variation is not in genes**

Genome-wide association studies compared allele frequencies between cases and controls across hundreds of thousands of people. They worked — tens of thousands of robust trait associations have been catalogued — but what they found was not what the coding-variant model predicted. The great majority of trait-associated variants fall in non-coding regions, with small individual effects, and are best understood as altering gene *regulation* rather than protein sequence.

The *FTO* locus is the canonical cautionary tale. Variants in the first intron of *FTO* gave one of the earliest and strongest common-variant associations with body mass index, and for years the gene was described as an obesity gene. Functional dissection told a different story: the causal variants act through a long-range enhancer that regulates *IRX3* and *IRX5*, genes located hundreds of kilobases away. The associated gene was not the mediating gene. Statistical proximity is not mechanism — a lesson that applies to every association study ever run.

### **Second: interpretation requires knowing what is normal**

A clinically more disruptive finding came from simply cataloguing variation in people without the disease in question. Aggregating exomes and genomes across diverse populations — the ExAC and then gnomAD resources — revealed that many variants previously reported as pathogenic were present in the general population at frequencies far too high to cause a rare severe disease.

Some of these misclassifications had a specific and uncomfortable cause: early reference panels were overwhelmingly of European ancestry, so variants common in African or South Asian populations but absent from the panel looked rare, and rare looked pathogenic. Patients were given wrong diagnoses because the control group was the wrong control group. There is no cleaner demonstration that **who is in your dataset is part of your method, not a detail of recruitment**.

### **Third: classification had to become explicit**

The field's response was to formalize the inference. The 2015 ACMG/AMP guidelines (Richards et al.) specified evidence categories — population frequency, computational prediction, functional data, segregation, de novo occurrence, allelic data — each with a strength, and rules for combining them into five tiers: pathogenic, likely pathogenic, uncertain significance, likely benign, benign.

The guidelines' most honest contribution is the middle tier. A **variant of uncertain significance** is not a hedge; it is an accurate statement that the available evidence does not support a call. Its prevalence is the real measure of the field's state: a large fraction of ClinVar submissions sit there, and the fraction is highest for ancestries least represented in reference data. Later refinements moved the framework toward explicit Bayesian calibration, making the implicit odds behind each evidence category quantitative.

### **Closing the gap: measure every variant before you see it**

If variants of uncertain significance accumulate because evidence arrives only after a patient does, the fix is to generate the evidence in advance. Two strategies now do this.

**Deep mutational scanning** builds a library containing every possible single-amino-acid change in a protein, subjects the library to a selective assay, and sequences the survivors — producing a function score for thousands of variants at once. Findlay and colleagues applied saturation genome editing to *BRCA1* in a haploid human cell line, functionally classifying nearly 4,000 variants in the critical domains and showing strong concordance with known clinical classifications. For the regulatory genome, **massively parallel reporter assays** test thousands of candidate sequences for enhancer activity in a single experiment.

Computational prediction has advanced alongside this. AlphaMissense used structural and evolutionary context to assign pathogenicity probabilities to essentially all possible human missense substitutions. The important framing point for this book: such predictions are powerful *priors* and, in the ACMG framework, supporting evidence — not substitutes for measurement. Their value depends on being calibrated against experimental and clinical ground truth, which keeps the burden of evidence squarely on data.

### **What the computing contributes**

* **Scale and joint calling.** Population frequency is only meaningful if tens of thousands of samples are processed through a uniform pipeline; otherwise batch effects masquerade as biology.  
* **Statistical control.** GWAS requires correction for population structure and relatedness, and multiple-testing thresholds strict enough to survive millions of tests.  
* **Fine-mapping and colocalization.** Linkage disequilibrium means an association implicates a region, not a base; separating the causal variant from its correlated neighbours is a computational problem.  
* **Curation infrastructure.** ClinVar's value lies in versioned, attributed, revisable assertions, including recorded disagreement between submitters. Provenance is the product.

### **What remains unresolved**

Penetrance — the probability that a carrier actually develops the condition — is poorly estimated for most variants, because it was historically measured in families ascertained *because* they were affected. Unbiased biobank data has repeatedly revised penetrance downward. Add gene–gene interaction, environmental modifiers, and the near-total absence of functional data for most non-coding variation, and the honest summary is that we can now sequence a genome far faster than we can interpret one.

## **Case Study 3: Why Do Antibiotics Fail?**

Antibiotic failure has at least four distinct causes, each requiring a different measurement to detect, and a clinical laboratory that measures only one of them will systematically mistake the others for bad luck.

### **The story before the data**

The inherited account of resistance was Darwinian and essentially correct as far as it went: bacteria mutate, drug exposure selects mutants, resistant populations expand. Resistance was treated as a property of a species, measured by growing an isolate against a dilution series and reporting a minimum inhibitory concentration.

This framework supports a useful clinical workflow and conceals most of the mechanism. It cannot distinguish a chromosomal mutation from an acquired gene on a plasmid. It cannot tell you whether the resistant strain in front of you arose in this patient or arrived from another ward. And it cannot see survival that is not inherited at all.

### **Failure mode one: resistance that is acquired, not evolved**

The single largest revision came from recognizing that most clinically important resistance is not generated *de novo* in the patient. It is transferred — carried on plasmids, integrons, and transposons that move between lineages and between species.

This is why resistance can appear to spread faster than any bacterial lineage could. The resistance determinant and the bacterial genome have separate histories. The spread of carbapenemase genes and of mobilized colistin resistance (*mcr-1*, identified in *Enterobacteriaceae* from food-animal and human sources in China and then found worldwide within months) both follow mobile elements rather than clonal expansions.

The measurement consequence is sharp: a short-read assembly can tell you a resistance gene is present but often cannot tell you whether it sits on the chromosome or on a plasmid, or which plasmid. Long-read sequencing, which resolves repetitive regions and closes plasmid structures, changed what questions could be asked. The accessible mechanism changed because the sequencing technology changed.

### **Failure mode two: transmission misread as treatment failure**

If a patient's infection recurs after therapy, the clinically crucial question is whether the original strain survived or a new one arrived. Phenotypic testing cannot answer it. Genomic epidemiology can.

Hospital outbreak investigations using whole-genome sequencing routinely find that clusters assumed to be a single transmission chain are several unrelated introductions, and that apparent reinfections are relapses — or the reverse. In tuberculosis, where treatment runs for months and relapse and reinfection have opposite clinical implications, this distinction is the difference between two correct courses of action. Early work by Köser and colleagues on an extensively drug-resistant outbreak isolate, and subsequent large-scale efforts, established sequencing as a faster and more informative substitute for slow culture-based susceptibility testing in *Mycobacterium tuberculosis*.

The CRyPTIC consortium made this quantitative, pairing genome sequences with standardized drug-susceptibility measurements across tens of thousands of clinical isolates to derive catalogues of resistance-conferring mutations with measured sensitivity and specificity per drug. That coupling — genotype and calibrated phenotype on the same isolate — is what turns a mutation list into a diagnostic. The WHO now maintains such a catalogue as a reference standard.

### **Failure mode three: survival without resistance**

Some bacteria survive lethal antibiotic concentrations with no genetic change whatsoever. A small subpopulation enters a transiently non-growing, metabolically altered state in which drugs targeting active processes cannot act; when the drug is removed, these **persisters** resume growth and regenerate a population with the original, fully susceptible profile.

Persistence is invisible to every assay built around inherited resistance, because there is nothing inherited to detect. It was characterized by time-kill curves showing biphasic killing and by single-cell imaging in microfluidic devices, where individual lineages can be watched through drug exposure and recovery. Balaban and colleagues provided the quantitative single-cell framework; later work connected persistence to the evolution of genuine resistance by showing that tolerant populations provide the survival window in which resistance mutations can arise.

The lesson is methodological and general: **population-average measurements cannot detect a rare subpopulation with a different phenotype.** This is exactly the problem that multi-region tumour sampling solved in the cancer case. Two fields, two decades apart, the same statistical blind spot.

### **Failure mode four: the drug never reaches the target**

Biofilms, intracellular niches, abscesses with poor perfusion, and efflux-mediated reduction of intracellular concentration all cause failure while the organism remains susceptible by laboratory testing. The standard assay measures the organism's susceptibility in broth, not the concentration achieved at the site of infection. The discrepancy is a property of the measurement design, not of the bacterium.

### **What the computing contributes**

* **Assembly and typing**, including hybrid short- and long-read assembly to place genes on replicons.  
* **Resistance-gene databases** — CARD, ResFinder — with the version control needed for results to be reproducible over time.  
* **Phylogenetics with dated tips**, converting genome collections into transmission hypotheses with explicit uncertainty.  
* **Burden modelling.** The GRAM study estimated that bacterial antimicrobial resistance was associated with roughly 4.95 million deaths in 2019, including about 1.27 million attributable to it — a figure derived from statistical modelling across heterogeneous surveillance inputs, and an important example of how data quality and coverage propagate directly into a headline number.

### **What remains unresolved**

Genotype predicts phenotype well for some drug–organism pairs and poorly for others, especially where resistance is polygenic or expression-dependent. Within-host diversity is routinely collapsed by sequencing a single colony. And the economics of surveillance mean the places with the greatest resistance burden generate the least data — a bias in the evidence base that no algorithm can correct.

## **Case Study 4: How Do Pandemics Emerge?**

Emergence is not an event but a sequence of conditional steps, and the evidence for each step comes from a different kind of data. Genomic surveillance is what made the sequence legible — and what exposed how much of it we still cannot see.

### **The story before the data**

The intuitive model is a single moment: a pathogen jumps from an animal to a person, and a pandemic follows. This compresses several independent requirements into one. A pathogen must exist in a reservoir population; humans must be exposed; the pathogen must be capable of infecting human cells; the infection must transmit onward efficiently enough to sustain chains; and those chains must go undetected long enough to seed widely.

Each requirement fails independently and most spillovers fail at one of them. The majority of zoonotic infections in people are dead ends. Treating emergence as one event makes it look like chance; treating it as a chain makes it measurable — and makes clear which link surveillance is actually watching.

### **Reading history out of genomes**

RNA viruses accumulate mutations fast enough that the genome records its own transmission history. Sample enough genomes with dates and places attached, and you can estimate when lineages diverged, how fast a lineage grew, and how it moved.

The infrastructure built for SARS-CoV-2 made this operational at a scale without precedent. Sequences were deposited through GISAID and other repositories; Nextstrain provided continuously updated phylogenetic analysis with a shared, public visualization; ARTIC supplied standardized amplicon protocols so that laboratories worldwide produced comparable data. The analytical substrate — BEAST and related Bayesian phylodynamic frameworks — had been developed over the preceding fifteen years on influenza, HIV, and Ebola.

Two results illustrate what this bought.

**Detecting a shift early.** The Omicron variant was identified and reported by genomic surveillance in Botswana and South Africa in November 2021, and flagged as sharply divergent before its epidemiological impact was measurable anywhere. Viana and colleagues documented the rapid epidemiological and genomic characterization. Detection came from a region with strong sequencing capacity and the willingness to report an unwelcome finding — a reminder that surveillance is a sociotechnical system, not just an assay.

**Reconstructing early spread.** Phylogenetic analyses of early genomes, combined with travel and incidence data, showed that many national epidemics began with multiple independent introductions rather than one, and that community transmission was often established weeks before the first confirmed case. du Plessis and colleagues quantified this for the UK, identifying over a thousand distinct importation lineages. This is an inference available from no other source: case counts cannot distinguish one seeded chain from fifty.

### **Weighing evidence about origins**

The origin of SARS-CoV-2 is the most scrutinized question of this kind in history, and it is instructive precisely because the evidence is incomplete and contested.

What the data supports with reasonable confidence: the virus belongs to a group of sarbecoviruses circulating in bats, with related viruses sampled in Southeast Asia; the earliest known cases cluster spatially around the Huanan Seafood Wholesale Market in Wuhan; and early genomic diversity has been argued to reflect more than one early introduction into humans. Worobey and colleagues set out the spatial and epidemiological case for the market as an early epicentre; Pekar and colleagues analysed early lineage diversity. Reviews such as Holmes and colleagues laid out the comparative evidence from previous emergences, where market and farmed-animal interfaces have repeatedly been implicated.

What the data does not settle: the immediate route from reservoir to the first human infections. No intermediate host has been identified with sampled virus closely matching the earliest human sequences. A genuine assessment of this question includes the possibility of a research-associated origin, which some national intelligence assessments have favoured and others have not, and which remains under investigation. The critical point for a book about evidence is structural rather than political: **the decisive samples — systematic early animal sampling at the relevant sites, and complete early case and laboratory records — were either never collected or not made available.** Analysis cannot recover information that was never measured. Absence of evidence here is a fact about surveillance capacity and data access, not a verdict on either hypothesis.

This is the most important epistemic lesson in the chapter, and it generalizes well beyond COVID-19: the quality of the conclusions a field can reach is bounded by decisions about what to measure, taken before anyone knows which question will matter.

### **Measuring the population rather than the patient**

Individual testing measures people who present for care, which makes it sensitive to healthcare access and behaviour. Wastewater surveillance measures viral shedding across a catchment regardless of whether anyone sought care, and captures asymptomatic infection. During COVID-19 it was repeatedly shown to track incidence with a lead time of several days, and has since been extended to influenza, RSV, mpox, and polio.

The trade-off is a clean illustration of a general principle in data design: wastewater gives unbiased population coverage and loses all individual-level resolution. Which bias you prefer depends on the decision you are trying to inform.

### **What the computing contributes**

* **Standardized pipelines** for consensus genome assembly from amplicon data, with explicit quality thresholds — without them, sequences from thousands of labs are not comparable.  
* **Phylodynamic inference** to estimate divergence times, growth rates, and introduction counts, with credible intervals.  
* **Lineage nomenclature** (Pango) — an unglamorous but essential coordination layer; shared names are what allow findings to be combined.  
* **Open data infrastructure**, including the versioning and access terms that determine whether others can reproduce an analysis.

### **What remains unresolved**

Sampling is deeply uneven: sequencing capacity correlates with national income, so the phylogenies that describe global spread are built from a geographically skewed sample. Predicting which variants will matter remains largely beyond current capability — Omicron's divergence was detected, not forecast. And sustained reservoir surveillance, the measurement that would most improve warning time, remains the least funded.

## **Synthesis: What Makes Biological Data Evidential**

Four questions, four literatures, one set of methodological lessons. The lessons are worth stating plainly, because they are the operating principles of the rest of this book.

**1\. A measurement without a comparison group is not evidence.** Somatic mutation calls require a matched normal. Variant interpretation requires an ancestry-matched population reference. Outbreak attribution requires background diversity from the same setting. TRACERx required a non-metastatic control cohort. In every case the comparison, not the measurement, is what carries the inference — and in every case, the wrong comparison group produced confident errors.

**2\. Population averages hide the subpopulation that matters.** The resistant subclone, the persister cell, the undetected transmission chain: each is rare, each determines the outcome, and each is invisible to a measurement that averages. This single statistical fact connects oncology, microbiology, and epidemiology, and it is why single-cell and multi-region methods reshaped all three.

**3\. One timepoint cannot establish a process.** Clonal evolution required paired diagnosis–relapse samples. ctDNA monitoring required serial plasma. Phylodynamics requires dated genomes. Resistance emergence requires longitudinal isolates. Cross-sectional data describes a state; causal claims about change require repeated measurement.

**4\. Sampling design sets a ceiling on what can be concluded.** Single-biopsy sequencing understates heterogeneity. European-ancestry reference panels misclassify non-European variants. Income-correlated sequencing capacity skews global phylogenies. Uncollected early animal samples make an origin question unresolvable. None of these are analysis failures, and no method fixes them after the fact.

**5\. Provenance and versioning are part of the result.** A ClinVar classification is meaningful because it carries a submitter, a date, an evidence basis, and a revision history. A resistance-gene call depends on which database version was queried. A reproducible claim requires knowing what was known when.

**6\. Negative and uncertain results must be reportable.** The variant of uncertain significance, the ctDNA assay's limit of detection, the unidentified intermediate host: a field that cannot say "the evidence does not support a conclusion" will fill the gap with its priors. The willingness to leave a question open is a sign of methodological health, not weakness.

**7\. Computation is not post-processing.** In none of these cases does the conclusion exist in the raw data. Phylogenetic reconstruction, allele-frequency clustering, signature decomposition, fine-mapping, and phylodynamic inference are each where the claim is actually made. The computational step is where the biology becomes an argument — which is also where it becomes contestable, and must be documented well enough to be contested.

### **A note on the chapter's shape**

These four cases were chosen because each has a clean before-and-after: a plausible pre-data story, a specific body of measurement that revised it, and residual uncertainty that honest practitioners still acknowledge. That third element is the one most often omitted from accounts of data-driven biology, and it is the most important. The point of taking data seriously as evidence is not that it delivers certainty. It is that it makes the boundaries of our certainty explicit.

### **Discussion questions**

1. The *FTO* locus was for years described as an obesity gene before functional work implicated *IRX3* and *IRX5*. What properties should an association study report so that readers do not over-interpret the nearest gene?  
2. Multi-region tumour sampling and single-cell microfluidics both solved a version of the same statistical problem in different fields. Identify a third domain where population-average measurement is likely hiding a decision-relevant subpopulation.  
3. A variant of uncertain significance is more common in patients of under-represented ancestry. Is this a scientific problem, an equity problem, or both — and what would resolving it require?  
4. Wastewater surveillance trades individual resolution for unbiased population coverage. Construct a public-health decision for which this trade is clearly correct, and one for which it is clearly wrong.  
5. Several conclusions in this chapter became possible only when a technology changed — long reads for plasmid structure, cheap sequencing for population references. Name a question in biology that is currently limited by measurement rather than by ideas.

## **References**

### **Cancer recurrence and clonal evolution**

1. Nowell, P. C. (1976). The clonal evolution of tumor cell populations. *Science*, 194(4260), 23–28. — the founding statement of the evolutionary model.  
2. Ding, L., Ley, T. J., Larson, D. E., et al. (2012). [Clonal evolution in relapsed acute myeloid leukaemia revealed by whole-genome sequencing](https://doi.org/10.1038/nature10738). *Nature*, 481(7382), 506–510.  
3. Gerlinger, M., Rowan, A. J., Horswell, S., et al. (2012). Intratumor heterogeneity and branched evolution revealed by multiregion sequencing. *New England Journal of Medicine*, 366(10), 883–892. — established the multi-region sampling argument.  
4. Jamal-Hanjani, M., Wilson, G. A., McGranahan, N., et al. (2017). Tracking the evolution of non-small-cell lung cancer. *New England Journal of Medicine*, 376(22), 2109–2121. — the first TRACERx cohort report.  
5. Frankell, A. M., Dietzen, M., Al Bakir, M., et al. (2023). [The evolution of lung cancer and impact of subclonal selection in TRACERx](https://doi.org/10.1038/s41586-023-05783-5). *Nature*, 616(7957), 525–533.  
6. Al Bakir, M., Huebner, A., Martínez-Ruiz, C., et al. (2023). [The evolution of non-small cell lung cancer metastases in TRACERx](https://doi.org/10.1038/s41586-023-05729-x). *Nature*, 616(7957), 534–542.  
7. Abbosh, C., Frankell, A. M., Al Bakir, M., et al. (2023). [Tracking early lung cancer metastatic dissemination in TRACERx using ctDNA](https://doi.org/10.1038/s41586-023-05776-4). *Nature*, 616(7957), 553–562.  
8. Abbosh, C., Birkbak, N. J., Wilson, G. A., et al. (2017). Phylogenetic ctDNA analysis depicts early-stage lung cancer evolution. *Nature*, 545(7655), 446–451.  
9. Alexandrov, L. B., Kim, J., Haradhvala, N. J., et al. (2020). The repertoire of mutational signatures in human cancer. *Nature*, 578(7793), 94–101.  
10. Hayes, T. K., & Meyerson, M. (2023). Molecular portraits of lung cancer evolution. *Nature*, 616(7957), 435–436. — accessible News & Views overview of the 2023 TRACERx series.

### **Variant interpretation**

11. Richards, S., Aziz, N., Bale, S., et al. (2015). Standards and guidelines for the interpretation of sequence variants: a joint consensus recommendation of the American College of Medical Genetics and Genomics and the Association for Molecular Pathology. *Genetics in Medicine*, 17(5), 405–424.  
12. Tavtigian, S. V., Greenblatt, M. S., Harrison, S. M., et al. (2018). Modeling the ACMG/AMP variant classification guidelines as a Bayesian classification framework. *Genetics in Medicine*, 20(9), 1054–1060.  
13. Lek, M., Karczewski, K. J., Minikel, E. V., et al. (2016). Analysis of protein-coding genetic variation in 60,706 humans. *Nature*, 536(7616), 285–291. — ExAC.  
14. Karczewski, K. J., Francioli, L. C., Tiao, G., et al. (2020). The mutational constraint spectrum quantified from variation in 141,456 humans. *Nature*, 581(7809), 434–443. — gnomAD.  
15. Manrai, A. K., Funke, B. H., Rehm, H. L., et al. (2016). Genetic misdiagnoses and the potential for health disparities. *New England Journal of Medicine*, 375(7), 655–665. — the ancestry-bias misclassification problem.  
16. Landrum, M. J., Lee, J. M., Benson, M., et al. (2018). ClinVar: improving access to variant interpretations and supporting evidence. *Nucleic Acids Research*, 46(D1), D1062–D1067.  
17. Smemo, S., Tena, J. J., Kim, K.-H., et al. (2014). Obesity-associated variants within FTO form long-range functional connections with IRX3. *Nature*, 507(7492), 371–375.  
18. Claussnitzer, M., Dankel, S. N., Kim, K.-H., et al. (2015). [FTO obesity variant circuitry and adipocyte browning in humans](https://doi.org/10.1056/NEJMoa1502214). *New England Journal of Medicine*, 373(10), 895–907.  
19. Findlay, G. M., Daza, R. M., Martin, B., et al. (2018). [Accurate classification of BRCA1 variants with saturation genome editing](https://doi.org/10.1038/s41586-018-0461-z). *Nature*, 562(7726), 217–222.  
20. Starita, L. M., Ahituv, N., Dunham, M. J., et al. (2017). Variant interpretation: functional assays to the rescue. *American Journal of Human Genetics*, 101(3), 315–325.  
21. Cheng, J., Novati, G., Pan, J., et al. (2023). Accurate proteome-wide missense variant effect prediction with AlphaMissense. *Science*, 381(6664), eadg7492.  
22. Visscher, P. M., Wray, N. R., Zhang, Q., et al. (2017). 10 years of GWAS discovery: biology, function, and translation. *American Journal of Human Genetics*, 101(1), 5–22.  
23. Maurano, M. T., Humbert, R., Rynes, E., et al. (2012). Systematic localization of common disease-associated variation in regulatory DNA. *Science*, 337(6099), 1190–1195.  
24. Wright, C. F., West, B., Tuke, M., et al. (2019). Assessing the pathogenicity, penetrance, and expressivity of putative disease-causing variants in a population setting. *American Journal of Human Genetics*, 104(2), 275–286.

### **Antibiotic failure**

25. Balaban, N. Q., Merrin, J., Chait, R., Kowalik, L., & Leibler, S. (2004). Bacterial persistence as a phenotypic switch. *Science*, 305(5690), 1622–1625.  
26. Brauner, A., Fridman, O., Gefen, O., & Balaban, N. Q. (2016). Distinguishing between resistance, tolerance and persistence to antibiotic treatment. *Nature Reviews Microbiology*, 14(5), 320–330. — the clearest statement of the definitional problem.  
27. Levin-Reisman, I., Ronin, I., Gefen, O., et al. (2017). Antibiotic tolerance facilitates the evolution of resistance. *Science*, 355(6327), 826–830.  
28. Liu, Y.-Y., Wang, Y., Walsh, T. R., et al. (2016). Emergence of plasmid-mediated colistin resistance mechanism MCR-1 in animals and human beings in China: a microbiological and molecular biological study. *Lancet Infectious Diseases*, 16(2), 161–168.  
29. Partridge, S. R., Kwong, S. M., Firth, N., & Jensen, S. O. (2018). Mobile genetic elements associated with antimicrobial resistance. *Clinical Microbiology Reviews*, 31(4), e00088-17.  
30. Köser, C. U., Bryant, J. M., Becq, J., et al. (2013). Whole-genome sequencing for rapid susceptibility testing of M. tuberculosis. *New England Journal of Medicine*, 369(3), 290–292.  
31. The CRyPTIC Consortium and the 100,000 Genomes Project (2018). Prediction of susceptibility to first-line tuberculosis drugs by DNA sequencing. *New England Journal of Medicine*, 379(15), 1403–1415.  
32. The CRyPTIC Consortium (2022). A data compendium associating the genomes of 12,289 *Mycobacterium tuberculosis* isolates with quantitative resistance phenotypes to 13 antibiotics. *PLOS Biology*, 20(8), e3001721.  
33. World Health Organization (2023). *Catalogue of mutations in Mycobacterium tuberculosis complex and their association with drug resistance*, 2nd edition. WHO, Geneva.  
34. Antimicrobial Resistance Collaborators (2022). Global burden of bacterial antimicrobial resistance in 2019: a systematic analysis. *The Lancet*, 399(10325), 629–655. — the GRAM estimates.  
35. Alcock, B. P., Huynh, W., Chalil, R., et al. (2023). CARD 2023: expanded curation, support for machine learning, and resistome prediction at the Comprehensive Antibiotic Resistance Database. *Nucleic Acids Research*, 51(D1), D690–D699.  
36. Didelot, X., Bowden, R., Wilson, D. J., Peto, T. E. A., & Crook, D. W. (2012). Transforming clinical microbiology with bacterial genome sequencing. *Nature Reviews Genetics*, 13(9), 601–612.

### **Pandemic emergence**

37. Holmes, E. C., Goldstein, S. A., Rasmussen, A. L., et al. (2021). The origins of SARS-CoV-2: a critical review. *Cell*, 184(19), 4848–4856.  
38. Worobey, M., Levy, J. I., Malpica Serrano, L., et al. (2022). The Huanan Seafood Wholesale Market in Wuhan was the early epicenter of the COVID-19 pandemic. *Science*, 377(6609), 951–959.  
39. Pekar, J. E., Magee, A., Parker, E., et al. (2022). The molecular epidemiology of multiple zoonotic origins of SARS-CoV-2. *Science*, 377(6609), 960–966.  
40. Viana, R., Moyo, S., Amoako, D. G., et al. (2022). Rapid epidemic expansion of the SARS-CoV-2 Omicron variant in southern Africa. *Nature*, 603(7902), 679–686.  
41. du Plessis, L., McCrone, J. T., Zarebski, A. E., et al. (2021). Establishment and lineage dynamics of the SARS-CoV-2 epidemic in the UK. *Science*, 371(6530), 708–712.  
42. Hadfield, J., Megill, C., Bell, S. M., et al. (2018). Nextstrain: real-time tracking of pathogen evolution. *Bioinformatics*, 34(23), 4121–4123.  
43. Shu, Y., & McCauley, J. (2017). GISAID: Global initiative on sharing all influenza data – from vision to reality. *Eurosurveillance*, 22(13), 30494\.  
44. Rambaut, A., Holmes, E. C., O'Toole, Á., et al. (2020). A dynamic nomenclature proposal for SARS-CoV-2 lineages to assist genomic epidemiology. *Nature Microbiology*, 5(11), 1403–1407.  
45. Quick, J., Grubaugh, N. D., Pullan, S. T., et al. (2017). Multiplex PCR method for MinION and Illumina sequencing of Zika and other virus genomes directly from clinical samples. *Nature Protocols*, 12(6), 1261–1276. — the ARTIC approach.  
46. Suchard, M. A., Lemey, P., Baele, G., et al. (2018). Bayesian phylogenetic and phylodynamic data integration using BEAST 1.10. *Virus Evolution*, 4(1), vey016.  
47. Grubaugh, N. D., Ladner, J. T., Lemey, P., et al. (2019). Tracking virus outbreaks in the twenty-first century. *Nature Microbiology*, 4(1), 10–19.  
48. Plowright, R. K., Parrish, C. R., McCallum, H., et al. (2017). Pathways to zoonotic spillover. *Nature Reviews Microbiology*, 15(8), 502–510. — the conditional-steps framework for emergence.  
49. Peccia, J., Zulli, A., Brackney, D. E., et al. (2020). Measurement of SARS-CoV-2 RNA in wastewater tracks community infection dynamics. *Nature Biotechnology*, 38(10), 1164–1167.  
50. Dudas, G., Carvalho, L. M., Bedford, T., et al. (2017). Virus genomes reveal factors that spread and sustained the Ebola epidemic. *Nature*, 544(7650), 309–315.

### **A note on sources**

Entries with hyperlinks were checked against the publisher or repository record while drafting. The remainder are given from standard bibliographic records and should be verified against the publisher of record before publication, along with page ranges, which vary between online-first and print versions. The SARS-CoV-2 origins literature in particular continues to develop; readers should treat items 37–39 as of their publication dates rather than as a final account.