# 

\*\*\* This chapter was started by **Claude** on November 30th, 2026 with this prompt seed:  
I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:  
Chapter IC \- Biology as Information: Quantitative Foundations

1. Information theory  
2. Biological information  
3. Entropy  
4. Signals  
5. Noise  
6. Measurement

Please provide references.

Claude finished with this message:

I've written [Chapter I C: Biology as Information](https://claude.ai/artifact/2eqzcoXkPLtXLVLTvyMi4K) as a doc. It covers your six topics in order, with an introduction, worked equations, comparison tables, a chapter summary with the key equations and discussion questions. It cites about 85 papers and books in APA style, plus a short further-reading list.

I wrote the references from my own knowledge and didn't look them up online. They are standard, widely cited works, but check the volume and page numbers against the originals before the chapter goes to press.

You can edit it directly or leave comments, and I'll revise.

\*\*\*

# **Chapter I C: Biology as Information: Quantitative Foundations**

*Digital Biology* · Nov 30, 2026 · @Bart

## **Introduction: Why Count Bits in Living Things?**

Living systems store, copy, transmit and act on information, and that information can be measured in the same units we use for computers: bits. This chapter supplies the quantitative vocabulary the rest of *Digital Biology* depends on. It moves from Shannon's abstract theory of communication, through the information carried by genomes and proteins, to the physical realities of entropy, signals, noise and measurement that constrain every cell.

The idea is not new. In 1944 Erwin Schrödinger described the gene as an "aperiodic crystal" carrying a "code-script" (Schrödinger, 1944). Four years later Claude Shannon published the mathematical theory that made "information" a measurable quantity (Shannon, 1948). The discovery of the double helix (Watson & Crick, 1953\) and the cracking of the genetic code in the 1960s turned the metaphor into molecular fact. Since then, information has moved from metaphor to measurement: biologists now report how many bits a signaling pathway transmits, or how close an embryo's gene expression comes to optimal coding.

A caution runs through the chapter. Information theory measures *how much* is communicated, not *what it means*. Biology is full of meaning: a codon means an amino acid, a hormone means "grow". Keeping the quantitative core of the theory separate from its looser metaphorical uses is the first discipline of digital biology (Maynard Smith, 2000; Godfrey-Smith, 2007).

By the end of this chapter, the reader should be able to:

1. Compute the entropy, mutual information and channel capacity of simple biological systems.  
2. Distinguish syntactic (Shannon) information from semantic or functional information.  
3. Relate informational entropy to thermodynamic entropy and the energetic cost of computation.  
4. Describe cellular signaling as a noisy communication channel.  
5. Identify the main sources of noise in gene expression and how cells manage them.  
6. Explain the physical limits on what cells, and experimenters, can measure.

## **1\. Information Theory**

Information theory measures information as a reduction in uncertainty, and its unit, the bit, is the uncertainty in a fair coin toss. Shannon built the theory to solve an engineering problem: how to send messages reliably over noisy telephone lines (Shannon, 1948). Its generality is what makes it useful in biology. The theory does not care whether the channel is copper wire, a strand of DNA or a cascade of phosphorylated proteins.

### **1.1 The communication model**

Shannon's model has five parts, and each has a biological counterpart:

| Shannon's component | Engineering example | Biological example |
| :---- | :---- | :---- |
| Source | Speaker | Ligand concentration outside a cell |
| Transmitter (encoder) | Microphone, modulator | Receptor binding, phosphorylation |
| Channel | Telephone line | Signaling cascade, diffusion |
| Receiver (decoder) | Loudspeaker | Transcription factor, promoter |
| Destination | Listener | Gene expression program, cell fate |

Noise enters at the channel. In cells it enters almost everywhere, as Section 5 shows.

### **1.2 Self-information and Shannon entropy**

The information gained from an outcome x with probability p(x) is its *surprisal*:

I(x) \= \-\\log\_2 p(x)  
Rare events carry more information than common ones. Averaging surprisal over all outcomes gives the Shannon entropy of a random variable X:

H(X) \= \-\\sum\_{x} p(x)\\,\\log\_2 p(x)  
Entropy is maximal when all outcomes are equally likely. For N equiprobable outcomes, H \= log2 N bits. A random DNA base has H \= log2 4 \= 2 bits; a random amino acid has log2 20 ≈ 4.32 bits. Real genomes and proteomes fall below these maxima because their symbols are not used uniformly or independently.

### **1.3 Joint, conditional and mutual information**

Biology rarely asks about one variable alone. It asks how much one variable tells us about another: how much a gene's expression level tells a cell about its position in an embryo, for example. Three quantities answer this.

* **Joint entropy** H(X,Y) is the uncertainty of the pair.  
* **Conditional entropy** H(Y\|X) is the uncertainty left in Y once X is known.  
* **Mutual information** I(X;Y) is the reduction in uncertainty about one variable from knowing the other.

I(X;Y) \= H(Y) \- H(Y \\mid X) \= \\sum\_{x,y} p(x,y)\\,\\log\_2 \\frac{p(x,y)}{p(x)\\,p(y)}  
Mutual information is symmetric, never negative, and zero only when X and Y are independent. Unlike correlation, it captures nonlinear and non-monotonic relationships. That makes it the natural measure of how well a biological input is encoded in an output (Cover & Thomas, 2006; Tkačik & Bialek, 2016).

A related quantity, the **Kullback–Leibler divergence**, measures how one distribution differs from another:

D\_{\\mathrm{KL}}(P \\,\\\|\\, Q) \= \\sum\_{x} p(x)\\,\\log\_2 \\frac{p(x)}{q(x)}  
Mutual information is the KL divergence between the joint distribution and the product of its marginals. KL divergence reappears in Section 2 as the information content of a DNA binding site measured against background.

### **1.4 Channel capacity**

Every channel has a maximum rate at which it can carry information. Shannon defined this **channel capacity** as the mutual information maximized over all possible input distributions:

C \= \\max\_{p(x)} I(X;Y)  
Shannon's noisy-channel coding theorem states that information can be sent with arbitrarily small error at any rate below C, and at no rate above it. For a channel with Gaussian noise and bandwidth B, capacity follows the Shannon–Hartley law:

C \= B \\log\_2\\\!\\left(1 \+ \\frac{S}{N}\\right)  
Here S/N is the signal-to-noise power ratio. Capacity grows only logarithmically with signal-to-noise ratio, so doubling a signal buys far less than double the information. This explains why cells often use many parallel noisy channels rather than one very precise one (Section 5).

### **1.5 Coding and redundancy**

Shannon's source coding theorem shows that the entropy H is the minimum average number of bits per symbol needed to compress a message without loss. Redundancy, the gap between the maximum and the actual entropy, is wasteful for compression but valuable for error correction. Biology exploits redundancy constantly: the double helix stores every bit twice, and the genetic code maps 64 codons to only 21 meanings (20 amino acids and stop). Mistranslation or mutation therefore often produces a chemically similar amino acid, or the same one (Freeland & Hurst, 1998).

### **1.6 Algorithmic information**

Shannon entropy describes ensembles of messages, not single objects. Kolmogorov complexity fills the gap: the information in a single string is the length of the shortest computer program that produces it (Kolmogorov, 1965; Chaitin, 1966). A repetitive sequence such as ATATAT… has low Kolmogorov complexity; a random sequence has high complexity. Kolmogorov complexity cannot be computed exactly, but compression algorithms approximate it. They underpin practical tools for comparing genomes and classifying sequences without alignment (Li et al., 2004).

### **1.7 Estimating information from data**

In practice, probabilities are estimated from finite samples. Naive "plug-in" estimates of entropy are biased downward, and estimates of mutual information are biased upward, sometimes by a large margin when samples are few and bins many. Standard remedies include bias corrections, extrapolation to infinite sample size, and Bayesian or nearest-neighbor estimators (Paninski, 2003; Kraskov et al., 2004). Any reported "bits" figure in biology should be read together with how it was estimated.

## **2\. Biological Information**

Biological information is digital at its core: genomes are strings over a four-letter alphabet, read three letters at a time, and copied with remarkable fidelity. Crick's Central Dogma states the direction of flow. Information passes from nucleic acid to nucleic acid and from nucleic acid to protein, but never from protein back to nucleic acid sequence (Crick, 1958; Crick, 1970).

### **2.1 The genome as a digital store**

At 2 bits per base, the haploid human genome of about 3.1 billion base pairs has a raw capacity of roughly 6.2 × 10^9 bits, about 775 megabytes. That figure is an upper bound on its *storage*, not a measure of its *functional* information. Most of the sequence is repetitive or under weak selection, and the genome compresses well: specialized compressors reduce it to well under 2 bits per base.

The density of DNA storage is extraordinary. Experiments that encode digital files in synthetic DNA have reached densities of around 215 petabytes per gram (Erlich & Zielinski, 2017). DNA data storage is now an engineering field in its own right, and it returns later in this book.

| Level | Alphabet | Maximum entropy per symbol |
| :---- | :---- | :---- |
| DNA / RNA base | 4 nucleotides | 2.00 bits |
| Codon | 64 triplets | 6.00 bits |
| Amino acid (with stop) | 21 meanings | 4.39 bits |
| Amino acid (20 only) | 20 residues | 4.32 bits |

The drop from 6 bits per codon to about 4.4 bits per amino acid is the redundancy of the genetic code. That redundancy is not random. The standard code places chemically similar amino acids on neighboring codons, so that common point mutations and misreadings tend to do little harm. Freeland and Hurst (1998) estimated that the natural code is better at minimizing error than about one in a million random alternative codes.

### **2.2 Information in binding sites**

The most successful direct application of Shannon's theory to molecular biology is the measurement of information in DNA binding sites. Schneider and colleagues defined the information content of a site as the reduction in uncertainty about each position, compared with background (Schneider et al., 1986):

R\_{\\text{sequence}} \= \\sum\_{l} \\left( 2 \- H\_l \\right), \\qquad H\_l \= \-\\sum\_{b \\in \\{A,C,G,T\\}} f\_{b,l} \\log\_2 f\_{b,l}  
Here f is the frequency of base b at position l in a set of aligned sites. This is the quantity drawn in a **sequence logo**: the height of each stack is the information at that position, and the letters are scaled by frequency (Schneider & Stephens, 1990).

Schneider's key finding was that R\_sequence approximately equals R\_frequency, the information needed to find the sites in the genome:

R\_{\\text{frequency}} \= \\log\_2 \\frac{G}{\\gamma}  
G is the genome size and γ the number of sites. A binding site, in other words, carries just about enough information to be found, and no more. For non-uniform genomes, the background term 2 is replaced by the background entropy, which turns R\_sequence into a KL divergence (Section 1.3).

### **2.3 Syntactic, semantic and functional information**

Shannon information is purely syntactic. A random sequence has more Shannon entropy than a functional gene of the same length, yet it does nothing. Biology needs a measure that captures function. Three approaches are common.

* **Teleosemantic information.** A sequence carries information about a trait because natural selection shaped it to produce that trait. This links meaning to evolutionary history (Maynard Smith, 2000).  
* **Functional information.** Szostak defined the functional information of a level of activity E as the negative log of the fraction of all sequences that achieve at least that activity: I(E) \= −log2 F(E). A ribozyme that only one in 10^12 random RNAs can match carries about 40 bits of functional information (Szostak, 2003; Hazen et al., 2007).  
* **Information about the environment.** Adami argues that a genome's information is the mutual information between the genome and the environment in which it evolved. Evolution then acts as a process that copies information from the environment into the genome (Adami, 2004; Adami, 2012).

These views are complementary. Shannon's measures supply the arithmetic; selection and function supply the meaning.

### **2.4 Information beyond the sequence**

Not all heritable information is written in base sequence. DNA methylation, histone modifications and chromatin structure carry epigenetic information that can persist through cell division. Protein folds, prion conformations and cytoplasmic gradients transmit information too. Jablonka and Lamb (2005) describe four inheritance dimensions: genetic, epigenetic, behavioral and symbolic. A full account of biological information must eventually include all of them, though the genetic channel remains by far the most precisely quantified.

### **2.5 Information and evolution**

Natural selection is the process that puts functional information into genomes. Each generation, selection discards variants that do worse, and that filtering reduces uncertainty about which sequences work. Kimura (1961) estimated the rate at which selection can accumulate genetic information, and later work links fitness gain directly to information gain (Frank, 2012). The genome, on this view, is a compressed record of what has worked in an ancestral environment.

## **3\. Entropy**

Thermodynamic entropy and Shannon entropy share the same mathematical form, and the link between them is physical, not a coincidence: processing information costs energy. This section connects the two and shows why living systems, which are islands of order, do not violate the second law.

### **3.1 Two entropies, one formula**

Boltzmann and Gibbs defined the thermodynamic entropy of a system with microstates i of probability p\_i as:

S \= \-k\_B \\sum\_{i} p\_i \\ln p\_i  
k\_B is Boltzmann's constant, 1.38 × 10^-23 J/K. Apart from the constant and the base of the logarithm, this is Shannon's H. One bit of Shannon entropy corresponds to k\_B ln 2 of thermodynamic entropy. Shannon reportedly took the name "entropy" on von Neumann's advice. Jaynes (1957) later showed that statistical mechanics can be derived as an exercise in inference: the equilibrium distribution is the one that maximizes entropy subject to what we know, such as average energy.

### **3.2 The cost of information: Maxwell's demon and Landauer's principle**

Maxwell imagined a demon that sorts fast and slow molecules into two chambers, apparently lowering entropy without work. Szilard (1929) reduced the puzzle to a single-molecule engine and showed that the demon's measurement must carry an entropy cost. The modern resolution rests on Landauer's principle: erasing one bit of information in an environment at temperature T dissipates at least

E\_{\\min} \= k\_B T \\ln 2  
of heat (Landauer, 1961). At body temperature (310 K) this is about 3 × 10^-21 J, or roughly 0.43 kcal/mol per bit. Bennett (1982) showed that the demon pays this cost when it resets its memory to record the next molecule. Landauer's bound was confirmed experimentally with a colloidal particle in an optical trap (Bérut et al., 2012).

Cells are not far from these limits. Hydrolysis of one ATP under cellular conditions releases about 20 k\_BT, enough in principle to pay for erasing roughly 30 bits. Real biological computation runs well above the Landauer floor, but not by the many orders of magnitude typical of silicon. Copying DNA, for example, costs only modestly more per base than the thermodynamic minimum for its accuracy (Bennett, 1982; Ouldridge et al., 2017).

### **3.3 Life and the second law**

The second law says the total entropy of an isolated system does not decrease. A living cell is not isolated. Schrödinger (1944) put it memorably: an organism feeds on "negative entropy". In modern terms, a cell takes in low-entropy free energy (sunlight, glucose) and exports high-entropy heat and waste. Its internal order is paid for by a larger increase in the entropy of its surroundings.

The balance is captured by the Gibbs free energy, which combines energy and entropy at constant temperature and pressure:

\\Delta G \= \\Delta H \- T\\,\\Delta S  
In this equation H is enthalpy, not Shannon entropy. Reactions proceed spontaneously only when ΔG \< 0, and cells couple unfavorable steps (building a protein, copying a genome) to favorable ones such as ATP hydrolysis.

### **3.4 Non-equilibrium thermodynamics and precision**

Living systems operate far from equilibrium, and that is where much of their information processing happens. Three results link energy dissipation to biological precision.

* **Kinetic proofreading.** Hopfield (1974) and Ninio (1975) showed that an irreversible, energy-consuming step lets enzymes discriminate between correct and incorrect substrates far better than binding energies alone allow. Error rates fall roughly as the square of the equilibrium error, at the cost of extra ATP or GTP.  
* **Thermodynamic uncertainty relations.** The precision of any non-equilibrium current, such as a molecular motor's steps or a biochemical clock's ticks, is bounded by the energy dissipated to produce it (Barato & Seifert, 2015). Precise timing and sensing require continuous dissipation.  
* **Dissipation and self-replication.** England (2013) derived a lower bound on the heat a self-replicator must release, linking replication rate, durability and entropy production.

The lesson for digital biology is that information is physical. Every bit a cell senses, stores or erases has an energetic price, and natural selection has had billions of years to economize on it.

### **3.5 Entropy as a tool in biological data analysis**

Entropy also serves as a practical statistic. Common uses include:

* **Sequence conservation.** Low per-column entropy in a multiple alignment marks conserved, likely functional positions.  
* **Diversity indices.** The Shannon diversity index of a microbial community or an immune repertoire is H computed over species or clonotype frequencies.  
* **Cell-state entropy.** In single-cell transcriptomics, the entropy of a cell's expression profile or signaling network has been used as a proxy for differentiation potency (Teschendorff & Enver, 2017).  
* **Protein co-evolution.** Mutual information between alignment columns, corrected for phylogeny and indirect effects, predicts residue contacts in protein structures (Morcos et al., 2011).

## **4\. Signals**

A biological signal is any physical or chemical variable whose value carries information about something else, and cells read such signals with measurable, often surprisingly low, information capacity. A typical single mammalian signaling pathway, measured in one cell at one time point, transmits only about 1 bit about its input (Cheong et al., 2011). How cells nevertheless make fine decisions is one of the central questions of quantitative biology.

### **4.1 Kinds of biological signals**

| Signal type | Carrier | Typical time scale | Example |
| :---- | :---- | :---- | :---- |
| Neural | Action potentials (spikes) | Milliseconds | Retinal ganglion cell output |
| Endocrine | Hormones in blood | Minutes to hours | Insulin, cortisol |
| Paracrine / autocrine | Diffusing ligands | Seconds to minutes | Growth factors, cytokines |
| Intracellular | Second messengers, phosphorylation | Seconds to minutes | cAMP, Ca2+, ERK activity |
| Transcriptional | Transcription factor levels | Minutes to hours | NF-κB, p53 |
| Morphogen | Concentration gradients | Hours | Bicoid in the fly embryo |
| Contact | Membrane-bound ligands | Minutes to hours | Notch–Delta |

### **4.2 Encoding: amplitude, timing and dynamics**

Cells encode information in more than the level of a signal. The same molecule can convey different messages through its dynamics (Purvis & Lahav, 2013; Levine et al., 2013).

* **Amplitude modulation.** The concentration of an active molecule tracks the input. This is the simplest code and the most vulnerable to noise.  
* **Frequency modulation.** The input sets how often a molecule pulses. Yeast Msn2 and Crz1 move in and out of the nucleus in bursts whose frequency, not amplitude, scales with stress (Cai et al., 2008; Hansen & O'Shea, 2013).  
* **Duration and timing.** In PC12 cells, transient ERK activity drives proliferation while sustained ERK activity drives differentiation (Marshall, 1995). In p53 signaling, repeated pulses and sustained activation lead to different cell fates (Purvis et al., 2012).  
* **Combinatorial codes.** Several transcription factors or pathways act together, so that the meaning lies in the pattern across them.

Dynamic codes raise the information a pathway can carry. Measuring the whole time course of a response, rather than a single snapshot, increased the information transmitted by ERK, calcium and NF-κB pathways (Selimkhanov et al., 2014).

### **4.3 Measuring signaling capacity**

The information-theoretic approach treats a pathway as a channel. Researchers expose many single cells to a range of input doses, measure each cell's output, and estimate the mutual information between dose and response. Maximizing over input distributions gives the channel capacity (Section 1.4).

Landmark results include:

* **TNF–NF-κB.** About 0.92 bits from a single cell's NF-κB response, enough to distinguish roughly two levels of TNF. Combining responses across a small group of cells, or adding feedback, raises the capacity (Cheong et al., 2011).  
* **Akt pathway.** Uda et al. (2013) measured information transfer in Akt signaling downstream of growth factors and found robust transmission despite variation in pathway components.  
* **Bacterial chemotaxis.** *E. coli* chemotaxis has been analyzed as an information channel, and the rate of information acquired from the environment can be related directly to the bacterium's climbing speed up a gradient (Mattingly et al., 2021).

That a single pathway carries about 1 bit does not mean a cell knows only one bit. Cells integrate over time, combine pathways and use population responses. They also often need only a binary answer: divide or wait, live or die.

### **4.4 Positional information in development**

Wolpert (1969) proposed that cells in a developing embryo learn their position from morphogen concentrations and act on it. Information theory made this idea quantitative. In the *Drosophila* embryo, the gap genes hunchback, Krüppel, giant and knirps together carry enough positional information to specify each nucleus's position to about 1% of embryo length. That is roughly the spacing between neighboring cells (Tkačik et al., 2008; Dubuis et al., 2013). A decoder built from the gap gene levels can predict the positions of downstream pair-rule stripes, suggesting the embryo reads its position close to optimally (Petkova et al., 2019).

### **4.5 Optimal coding**

If biological signaling is constrained by noise and energy, then evolution should favor codes that make the most of limited capacity. Laughlin (1981) found that contrast-sensitive neurons in the fly eye match their input–output curve to the statistics of natural scenes. Each output level is used about equally often, which maximizes the entropy of the response. This principle, sometimes called histogram equalization or efficient coding, has since been applied to gene regulation: given a limited number of molecules, regulatory networks appear tuned to transmit near-maximal information (Tkačik et al., 2008; Tkačik & Bialek, 2016).

The efficient-coding hypothesis has a long history in neuroscience (Barlow, 1961), and neural spike trains remain the best-studied biological signal in information-theoretic terms (Rieke et al., 1997).

## **5\. Noise**

Noise in biology is the random variation that arises because cellular processes involve small numbers of molecules reacting at random times, and it sets the ultimate limit on how much information cells can transmit. Genetically identical cells in the same environment routinely differ several-fold in the level of a given protein. That variation is not merely error: cells suppress it where precision matters and exploit it where diversity helps (Raj & van Oudenaarden, 2008; Eldar & Elowitz, 2010).

### **5.1 Why cells are noisy**

Many key molecules exist in tiny numbers. A bacterial gene typically has one or two copies; its mRNA may average less than one molecule per cell; and many transcription factors number in the tens. Taniguchi et al. (2010) measured protein and mRNA levels for about 1,000 *E. coli* genes at single-molecule sensitivity. Most proteins were present at fewer than 100 copies per cell, and mRNA and protein levels in the same cell were largely uncorrelated.

When molecules are made and destroyed one at a time at random, their numbers fluctuate. For the simplest birth–death process, the copy number follows a Poisson distribution with:

\\eta^2 \= \\frac{\\sigma^2}{\\langle n \\rangle^2} \= \\frac{1}{\\langle n \\rangle}  
η is the coefficient of variation, the standard deviation divided by the mean. A molecule present at 100 copies has about 10% noise; one at 10 copies has about 32%.

### **5.2 Intrinsic and extrinsic noise**

Elowitz et al. (2002) separated two sources of noise with an elegant experiment. They placed two copies of the same promoter in *E. coli*, one driving cyan and one driving yellow fluorescent protein. Differences between the two colors within a cell reveal **intrinsic noise**: the randomness of the reactions at each gene. Correlated variation of both colors across cells reveals **extrinsic noise**: fluctuations in shared factors such as ribosomes, polymerases, cell size and cell-cycle stage. The two add:

\\eta\_{\\text{tot}}^2 \= \\eta\_{\\text{int}}^2 \+ \\eta\_{\\text{ext}}^2  
Swain et al. (2002) provided the theory, and the same dual-reporter approach was applied in yeast (Raser & O'Shea, 2004). In most systems extrinsic noise dominates at high expression, while intrinsic noise dominates at low expression.

### **5.3 Transcriptional bursting**

Gene expression is not a steady drip. Genes switch between active and inactive states, producing mRNA in bursts (Golding et al., 2005; Raj et al., 2006). The simplest description is the two-state or "telegraph" model, where a promoter flips randomly between ON and OFF. Bursting raises noise above the Poisson level. The Fano factor, variance over mean, rises from 1 to roughly 1 \+ b, where b is the mean number of molecules per burst (Paulsson, 2005).

Translational bursting adds a second amplification: each mRNA is translated many times before it decays. Ozbudak et al. (2002) showed that, at a fixed mean protein level, noise in *Bacillus subtilis* rose with translational efficiency, consistent with this burst model.

### **5.4 Fundamental limits on noise suppression**

Can cells reduce noise arbitrarily with feedback? Lestas, Vinnicombe and Paulsson (2010) showed that they cannot. Using information theory, they proved that suppressing fluctuations in a molecule's level requires the control system to make many signaling events. The noise can be lowered only as the fourth root of the number of signaling molecules, an extremely expensive rate. Halving the standard deviation needs about 16 times more signaling events. Precision, in short, has a steep molecular price.

### **5.5 How cells manage noise**

Cells use several network architectures to control noise:

* **Negative autoregulation.** A protein represses its own gene, damping fluctuations and speeding responses (Becskei & Serrano, 2000; Alon, 2007).  
* **Averaging.** Long protein lifetimes, many gene copies and spatial averaging over many receptors all reduce noise, at a cost in speed or resources.  
* **Feed-forward loops and integral feedback.** These motifs filter brief fluctuations and enable precise adaptation, as in bacterial chemotaxis (Alon et al., 1999).  
* **Redundancy and population coding.** Many cells or pathways reading the same signal can average out independent noise.

### **5.6 When noise is useful**

Noise is sometimes a feature rather than a bug.

* **Bet-hedging.** In a population of bacteria, a small random subset enters a dormant "persister" state that survives antibiotics (Balaban et al., 2004). Variation spreads risk across an unpredictable future.  
* **Cell-fate decisions.** Noise-driven excursions in a feedback circuit send *B. subtilis* cells transiently into competence for DNA uptake (Süel et al., 2006).  
* **Diversification.** Stochastic choice of one photoreceptor or olfactory receptor gene per cell generates diverse cell types from a uniform program (Losick & Desplan, 2008).

### **5.7 Noise and information**

Noise and information are two sides of the same calculation. Mutual information measures how much of a response's variance is explained by the input rather than by noise. In the small-noise limit, the capacity of a gene regulatory channel depends on how noise varies with the input, and it can be computed directly from measured input–output curves and noise profiles (Tkačik et al., 2008; Bowsher & Swain, 2014). Understanding noise is therefore the same task as understanding how much cells can know.

## **6\. Measurement**

Measurement is the act of turning a physical state into information, and both cells and scientists face hard physical limits on how precisely they can do it. A cell measuring a ligand concentration and a biologist measuring a protein level confront the same statistics: finite counts, random arrivals and trade-offs between precision, speed and cost. This section treats the cell as a measuring instrument first, then turns to the experimenter.

### **6.1 The cell as a measuring device: the Berg–Purcell limit**

Berg and Purcell (1977) asked how accurately a bacterium can measure the concentration c of a chemical using receptors on its surface. Molecules arrive by diffusion, so their count in any time window fluctuates. For a sensor of linear size a, diffusion constant D and averaging time T, the fractional error is at best about:

\\frac{\\delta c}{c} \\approx \\frac{1}{\\sqrt{D\\,a\\,c\\,T}}  
The estimate improves only as the square root of the averaging time, so doubling precision requires four times longer. Bialek and Setayeshgar (2005) refined the limit by accounting for rebinding of the same molecule. Endres and Wingreen (2009) showed that a cell using the timing of binding events, a maximum-likelihood strategy, can beat the classic bound by a factor of about two.

Real cells operate close to these limits. *E. coli* detects small fractional changes in attractant concentration, performing within a small factor of the Berg–Purcell limit (Berg & Purcell, 1977; Mattingly et al., 2021). In the fly embryo, nuclei read the Bicoid gradient with about 10% precision, near the physical limit set by the number of molecules and the available time (Gregor et al., 2007).

### **6.2 Counting single quanta**

Some biological detectors reach the absolute limit of measurement: single particles. Human observers can detect flashes of a few photons absorbed in the retina (Hecht et al., 1942), and individual rod cells give a reliable electrical response to a single photon (Baylor et al., 1979). Olfactory and pheromone receptors in insects respond to single molecules. These systems show that evolution, when the payoff justifies it, pushes measurement to the physical floor.

### **6.3 Statistical limits on estimation**

The general framework for measurement limits comes from estimation theory. The **Fisher information** J(θ) measures how sharply the probability of an observation depends on an unknown parameter θ. The Cramér–Rao bound states that no unbiased estimator can have a variance smaller than its inverse:

\\operatorname{Var}(\\hat{\\theta}) \\geq \\frac{1}{J(\\theta)}, \\qquad J(\\theta) \= \\mathbb{E}\\\!\\left\[\\left(\\frac{\\partial}{\\partial \\theta} \\ln p(x \\mid \\theta)\\right)^{2}\\right\]  
Fisher information and mutual information are closely related. In the small-noise limit, the channel capacity of a sensor can be computed from its Fisher information across inputs (Brunel & Nadal, 1998). This connection lets us treat measurement precision and information transmission as one problem.

### **6.4 The experimenter's measurements**

The same limits apply to the instruments of digital biology. Each major technology has its own dominant noise source and its own convention for reporting uncertainty.

| Technology | What it measures | Dominant noise sources | Typical uncertainty convention |
| :---- | :---- | :---- | :---- |
| DNA sequencing | Base identity | Chemistry and imaging errors, PCR artifacts | Phred quality score |
| Single-molecule FISH | mRNA counts per cell | Spot detection, background | Counting (Poisson) error |
| Fluorescence microscopy | Protein abundance and location | Photon shot noise, autofluorescence | Signal-to-noise ratio |
| Flow cytometry | Per-cell fluorescence | Detector noise, spectral overlap | CV of calibration beads |
| Single-cell RNA-seq | Transcriptome per cell | Low capture efficiency, amplification bias | Technical vs biological variance |
| Mass spectrometry | Protein and metabolite abundance | Ionization efficiency, missing values | False discovery rate |

The Phred score is a compact example of measurement expressed in information terms. A base call with error probability p has quality:

Q \= \-10 \\log\_{10} p  
Q30 means a 1-in-1,000 error rate (Ewing & Green, 1998).

Single-molecule FISH counts individual mRNA molecules in fixed cells and has become the reference method for absolute transcript numbers (Femino et al., 1998; Raj et al., 2008). Single-cell RNA sequencing captures only a fraction of each cell's transcripts, so much of the apparent cell-to-cell variation is technical. Separating it from biological noise needs explicit statistical models and spike-in controls (Brennecke et al., 2013; Grün et al., 2014).

### **6.5 Measuring information itself**

To report that a pathway transmits "1.2 bits", an experimenter must measure input–output distributions in many single cells. Several practical issues follow.

1. **Sample size.** Mutual information estimates are biased upward with too few cells. Reliable estimates usually need thousands of cells per condition, plus bias correction (Section 1.7).  
2. **Measurement noise.** Instrument noise adds to biological noise and lowers the estimated information. Information computed from measured data is therefore a lower bound on what the cell actually transmits.  
3. **Choice of input distribution.** Mutual information depends on how inputs are sampled. Channel capacity removes that dependence by optimizing over inputs.  
4. **Snapshots versus time courses.** A single time point can miss information carried in dynamics (Selimkhanov et al., 2014).  
5. **What counts as output.** Information about the input may be present in a reporter but not used by the cell. Measured information is an upper bound on what downstream processes can exploit.

### **6.6 Units, scales and quantitative intuition**

Good quantitative biology depends on knowing typical magnitudes. The BioNumbers database and the book *Cell Biology by the Numbers* collect measured values, such as cell volumes, molecule counts, rates and energies, with sources (Milo et al., 2010; Milo & Phillips, 2015). A few anchoring numbers for this chapter:

| Quantity | Typical value |
| :---- | :---- |
| *E. coli* volume | About 1 µm³ (1 fL) |
| 1 nM in an *E. coli* cell | About 1 molecule |
| Thermal energy k\_BT at 310 K | About 4.3 × 10^-21 J (0.6 kcal/mol) |
| ATP hydrolysis in the cell | About 20 k\_BT |
| Landauer cost per bit at 310 K | About 0.69 k\_BT |
| Protein diffusion in cytoplasm | About 1–10 µm²/s |
| Single-pathway signaling capacity | About 1–2 bits |

The second row is worth memorizing. In a bacterium, a nanomolar concentration means about one molecule, which is why noise and measurement limits are not small corrections but the central facts of cellular life.

## **Chapter Summary**

Information is a measurable physical quantity in biology, and the same few equations describe genomes, signaling pathways and the instruments we use to study them.

* **Information theory** gives the units (bits) and the core quantities: entropy, mutual information and channel capacity.  
* **Biological information** is digital in DNA, redundant in the genetic code, and just sufficient in binding sites. Its meaning comes from function and selection, not from Shannon's arithmetic alone.  
* **Entropy** links information to energy. Erasing a bit costs at least k\_BT ln 2, and precision in proofreading, sensing and timing costs continuous dissipation.  
* **Signals** in cells carry information in amplitude, frequency and dynamics. Single pathways transmit around 1 bit, but embryos and populations achieve near-optimal precision.  
* **Noise** arises from small molecule numbers and random timing. It can be split into intrinsic and extrinsic parts, suppressed at steep cost, and sometimes exploited.  
* **Measurement** by cells and by scientists is bounded by counting statistics, diffusion and estimation theory. Measured information is always relative to the method used to measure it.

### **Key equations**

| Quantity | Formula | Section |
| :---- | :---- | :---- |
| Shannon entropy | H(X) \= −Σ p(x) log2 p(x) | 1.2 |
| Mutual information | I(X;Y) \= H(Y) − H(Y\|X) | 1.3 |
| Channel capacity | C \= max over p(x) of I(X;Y) | 1.4 |
| Shannon–Hartley law | C \= B log2(1 \+ S/N) | 1.4 |
| Binding-site information | R\_sequence \= Σ (2 − H\_l) | 2.2 |
| Landauer limit | E\_min \= k\_BT ln 2 per bit erased | 3.2 |
| Poisson noise | η² \= 1 / ⟨n⟩ | 5.1 |
| Noise decomposition | η²\_tot \= η²\_int \+ η²\_ext | 5.2 |
| Berg–Purcell limit | δc/c ≈ 1 / √(D a c T) | 6.1 |
| Cramér–Rao bound | Var(θ̂) ≥ 1 / J(θ) | 6.3 |

### **Questions for further thought**

1. A transcription factor binds a 12-base site with an information content of 18 bits in a genome of 4.6 million base pairs. Roughly how many sites would you expect it to have?  
2. Why might a cell prefer frequency modulation to amplitude modulation for a signal that must cross a noisy channel?  
3. If noise falls only as the fourth root of signaling events, what does that imply about the cost of a tenfold improvement in precision?  
4. Is the information in a genome a property of the sequence alone, or of the sequence together with its environment? Defend your answer using Sections 2.3 and 3.3.

## **References**

Adami, C. (2004). Information theory in molecular biology. *Physics of Life Reviews*, 1(1), 3–22.

Adami, C. (2012). The use of information theory in evolutionary biology. *Annals of the New York Academy of Sciences*, 1256, 49–65.

Alon, U. (2007). Network motifs: theory and experimental approaches. *Nature Reviews Genetics*, 8(6), 450–461.

Alon, U., Surette, M. G., Barkai, N., & Leibler, S. (1999). Robustness in bacterial chemotaxis. *Nature*, 397(6715), 168–171.

Balaban, N. Q., Merrin, J., Chait, R., Kowalik, L., & Leibler, S. (2004). Bacterial persistence as a phenotypic switch. *Science*, 305(5690), 1622–1625.

Barato, A. C., & Seifert, U. (2015). Thermodynamic uncertainty relation for biomolecular processes. *Physical Review Letters*, 114(15), 158101\.

Barlow, H. B. (1961). Possible principles underlying the transformation of sensory messages. In W. A. Rosenblith (Ed.), *Sensory Communication* (pp. 217–234). MIT Press.

Baylor, D. A., Lamb, T. D., & Yau, K.-W. (1979). Responses of retinal rods to single photons. *Journal of Physiology*, 288, 613–634.

Becskei, A., & Serrano, L. (2000). Engineering stability in gene networks by autoregulation. *Nature*, 405(6786), 590–593.

Bennett, C. H. (1982). The thermodynamics of computation — a review. *International Journal of Theoretical Physics*, 21(12), 905–940.

Berg, H. C., & Purcell, E. M. (1977). Physics of chemoreception. *Biophysical Journal*, 20(2), 193–219.

Bérut, A., Arakelyan, A., Petrosyan, A., Ciliberto, S., Dillenschneider, R., & Lutz, E. (2012). Experimental verification of Landauer's principle linking information and thermodynamics. *Nature*, 483(7388), 187–189.

Bialek, W., & Setayeshgar, S. (2005). Physical limits to biochemical signaling. *Proceedings of the National Academy of Sciences*, 102(29), 10040–10045.

Bowsher, C. G., & Swain, P. S. (2014). Environmental sensing, information transfer, and cellular decision-making. *Current Opinion in Biotechnology*, 28, 149–155.

Brennecke, P., Anders, S., Kim, J. K., et al. (2013). Accounting for technical noise in single-cell RNA-seq experiments. *Nature Methods*, 10(11), 1093–1095.

Brunel, N., & Nadal, J.-P. (1998). Mutual information, Fisher information, and population coding. *Neural Computation*, 10(7), 1731–1757.

Cai, L., Dalal, C. K., & Elowitz, M. B. (2008). Frequency-modulated nuclear localization bursts coordinate gene regulation. *Nature*, 455(7212), 485–490.

Chaitin, G. J. (1966). On the length of programs for computing finite binary sequences. *Journal of the ACM*, 13(4), 547–569.

Cheong, R., Rhee, A., Wang, C. J., Nemenman, I., & Levchenko, A. (2011). Information transduction capacity of noisy biochemical signaling networks. *Science*, 334(6054), 354–358.

Cover, T. M., & Thomas, J. A. (2006). *Elements of Information Theory* (2nd ed.). Wiley.

Crick, F. H. C. (1958). On protein synthesis. *Symposia of the Society for Experimental Biology*, 12, 138–163.

Crick, F. (1970). Central dogma of molecular biology. *Nature*, 227(5258), 561–563.

Dubuis, J. O., Tkačik, G., Wieschaus, E. F., Gregor, T., & Bialek, W. (2013). Positional information, in bits. *Proceedings of the National Academy of Sciences*, 110(41), 16301–16308.

Eldar, A., & Elowitz, M. B. (2010). Functional roles for noise in genetic circuits. *Nature*, 467(7312), 167–173.

Elowitz, M. B., Levine, A. J., Siggia, E. D., & Swain, P. S. (2002). Stochastic gene expression in a single cell. *Science*, 297(5584), 1183–1186.

Endres, R. G., & Wingreen, N. S. (2009). Maximum likelihood and the single receptor. *Physical Review Letters*, 103(15), 158101\.

England, J. L. (2013). Statistical physics of self-replication. *Journal of Chemical Physics*, 139(12), 121923\.

Erlich, Y., & Zielinski, D. (2017). DNA Fountain enables a robust and efficient storage architecture. *Science*, 355(6328), 950–954.

Ewing, B., & Green, P. (1998). Base-calling of automated sequencer traces using Phred. II. Error probabilities. *Genome Research*, 8(3), 186–194.

Femino, A. M., Fay, F. S., Fogarty, K., & Singer, R. H. (1998). Visualization of single RNA transcripts in situ. *Science*, 280(5363), 585–590.

Frank, S. A. (2012). Natural selection. V. How to read the fundamental equations of evolutionary change in terms of information theory. *Journal of Evolutionary Biology*, 25(12), 2377–2396.

Freeland, S. J., & Hurst, L. D. (1998). The genetic code is one in a million. *Journal of Molecular Evolution*, 47(3), 238–248.

Godfrey-Smith, P. (2007). Information in biology. In D. Hull & M. Ruse (Eds.), *The Cambridge Companion to the Philosophy of Biology* (pp. 103–119). Cambridge University Press.

Golding, I., Paulsson, J., Zawilski, S. M., & Cox, E. C. (2005). Real-time kinetics of gene activity in individual bacteria. *Cell*, 123(6), 1025–1036.

Gregor, T., Tank, D. W., Wieschaus, E. F., & Bialek, W. (2007). Probing the limits to positional information. *Cell*, 130(1), 153–164.

Grün, D., Kester, L., & van Oudenaarden, A. (2014). Validation of noise models for single-cell transcriptomics. *Nature Methods*, 11(6), 637–640.

Hansen, A. S., & O'Shea, E. K. (2013). Promoter decoding of transcription factor dynamics involves a trade-off between noise and control of gene expression. *Molecular Systems Biology*, 9, 704\.

Hazen, R. M., Griffin, P. L., Carothers, J. M., & Szostak, J. W. (2007). Functional information and the emergence of biocomplexity. *Proceedings of the National Academy of Sciences*, 104(Suppl. 1), 8574–8581.

Hecht, S., Shlaer, S., & Pirenne, M. H. (1942). Energy, quanta, and vision. *Journal of General Physiology*, 25(6), 819–840.

Hopfield, J. J. (1974). Kinetic proofreading: a new mechanism for reducing errors in biosynthetic processes requiring high specificity. *Proceedings of the National Academy of Sciences*, 71(10), 4135–4139.

Jablonka, E., & Lamb, M. J. (2005). *Evolution in Four Dimensions*. MIT Press.

Jaynes, E. T. (1957). Information theory and statistical mechanics. *Physical Review*, 106(4), 620–630.

Kimura, M. (1961). Natural selection as the process of accumulating genetic information in adaptive evolution. *Genetical Research*, 2(1), 127–140.

Kolmogorov, A. N. (1965). Three approaches to the quantitative definition of information. *Problems of Information Transmission*, 1(1), 1–7.

Kraskov, A., Stögbauer, H., & Grassberger, P. (2004). Estimating mutual information. *Physical Review E*, 69(6), 066138\.

Landauer, R. (1961). Irreversibility and heat generation in the computing process. *IBM Journal of Research and Development*, 5(3), 183–191.

Laughlin, S. (1981). A simple coding procedure enhances a neuron's information capacity. *Zeitschrift für Naturforschung C*, 36(9–10), 910–912.

Lestas, I., Vinnicombe, G., & Paulsson, J. (2010). Fundamental limits on the suppression of molecular fluctuations. *Nature*, 467(7312), 174–178.

Levine, J. H., Lin, Y., & Elowitz, M. B. (2013). Functional roles of pulsing in genetic circuits. *Science*, 342(6163), 1193–1200.

Li, M., Chen, X., Li, X., Ma, B., & Vitányi, P. M. B. (2004). The similarity metric. *IEEE Transactions on Information Theory*, 50(12), 3250–3264.

Losick, R., & Desplan, C. (2008). Stochasticity and cell fate. *Science*, 320(5872), 65–68.

Marshall, C. J. (1995). Specificity of receptor tyrosine kinase signaling: transient versus sustained extracellular signal-regulated kinase activation. *Cell*, 80(2), 179–185.

Mattingly, H. H., Kamino, K., Machta, B. B., & Emonet, T. (2021). *Escherichia coli* chemotaxis is information limited. *Nature Physics*, 17, 1426–1431.

Maynard Smith, J. (2000). The concept of information in biology. *Philosophy of Science*, 67(2), 177–194.

Milo, R., Jorgensen, P., Moran, U., Weber, G., & Springer, M. (2010). BioNumbers — the database of key numbers in molecular and cell biology. *Nucleic Acids Research*, 38(Database issue), D750–D753.

Milo, R., & Phillips, R. (2015). *Cell Biology by the Numbers*. Garland Science.

Morcos, F., Pagnani, A., Lunt, B., et al. (2011). Direct-coupling analysis of residue coevolution captures native contacts across many protein families. *Proceedings of the National Academy of Sciences*, 108(49), E1293–E1301.

Ninio, J. (1975). Kinetic amplification of enzyme discrimination. *Biochimie*, 57(5), 587–595.

Ouldridge, T. E., Govern, C. C., & ten Wolde, P. R. (2017). Thermodynamics of computational copying in biochemical systems. *Physical Review X*, 7(2), 021004\.

Ozbudak, E. M., Thattai, M., Kurtser, I., Grossman, A. D., & van Oudenaarden, A. (2002). Regulation of noise in the expression of a single gene. *Nature Genetics*, 31(1), 69–73.

Paninski, L. (2003). Estimation of entropy and mutual information. *Neural Computation*, 15(6), 1191–1253.

Paulsson, J. (2005). Models of stochastic gene expression. *Physics of Life Reviews*, 2(2), 157–175.

Petkova, M. D., Tkačik, G., Bialek, W., Wieschaus, E. F., & Gregor, T. (2019). Optimal decoding of cellular identities in a genetic network. *Cell*, 176(4), 844–855.

Purvis, J. E., Karhohs, K. W., Mock, C., Batchelor, E., Loewer, A., & Lahav, G. (2012). p53 dynamics control cell fate. *Science*, 336(6087), 1440–1444.

Purvis, J. E., & Lahav, G. (2013). Encoding and decoding cellular information through signaling dynamics. *Cell*, 152(5), 945–956.

Raj, A., Peskin, C. S., Tranchina, D., Vargas, D. Y., & Tyagi, S. (2006). Stochastic mRNA synthesis in mammalian cells. *PLoS Biology*, 4(10), e309.

Raj, A., & van Oudenaarden, A. (2008). Nature, nurture, or chance: stochastic gene expression and its consequences. *Cell*, 135(2), 216–226.

Raj, A., van den Bogaard, P., Rifkin, S. A., van Oudenaarden, A., & Tyagi, S. (2008). Imaging individual mRNA molecules using multiple singly labeled probes. *Nature Methods*, 5(10), 877–879.

Raser, J. M., & O'Shea, E. K. (2004). Control of stochasticity in eukaryotic gene expression. *Science*, 304(5678), 1811–1814.

Rieke, F., Warland, D., de Ruyter van Steveninck, R., & Bialek, W. (1997). *Spikes: Exploring the Neural Code*. MIT Press.

Schneider, T. D., & Stephens, R. M. (1990). Sequence logos: a new way to display consensus sequences. *Nucleic Acids Research*, 18(20), 6097–6100.

Schneider, T. D., Stormo, G. D., Gold, L., & Ehrenfeucht, A. (1986). Information content of binding sites on nucleotide sequences. *Journal of Molecular Biology*, 188(3), 415–431.

Schrödinger, E. (1944). *What Is Life? The Physical Aspect of the Living Cell*. Cambridge University Press.

Selimkhanov, J., Taylor, B., Yao, J., et al. (2014). Accurate information transmission through dynamic biochemical signaling networks. *Science*, 346(6215), 1370–1373.

Shannon, C. E. (1948). A mathematical theory of communication. *Bell System Technical Journal*, 27(3), 379–423; 27(4), 623–656.

Süel, G. M., Garcia-Ojalvo, J., Liberman, L. M., & Elowitz, M. B. (2006). An excitable gene regulatory circuit induces transient cellular differentiation. *Nature*, 440(7083), 545–550.

Swain, P. S., Elowitz, M. B., & Siggia, E. D. (2002). Intrinsic and extrinsic contributions to stochasticity in gene expression. *Proceedings of the National Academy of Sciences*, 99(20), 12795–12800.

Szilard, L. (1929). Über die Entropieverminderung in einem thermodynamischen System bei Eingriffen intelligenter Wesen. *Zeitschrift für Physik*, 53, 840–856.

Szostak, J. W. (2003). Functional information: molecular messages. *Nature*, 423(6941), 689\.

Taniguchi, Y., Choi, P. J., Li, G.-W., et al. (2010). Quantifying *E. coli* proteome and transcriptome with single-molecule sensitivity in single cells. *Science*, 329(5991), 533–538.

Teschendorff, A. E., & Enver, T. (2017). Single-cell entropy for accurate estimation of differentiation potency from a cell's transcriptome. *Nature Communications*, 8, 15599\.

Tkačik, G., & Bialek, W. (2016). Information processing in living systems. *Annual Review of Condensed Matter Physics*, 7, 89–117.

Tkačik, G., Callan, C. G., & Bialek, W. (2008). Information flow and optimization in transcriptional regulation. *Proceedings of the National Academy of Sciences*, 105(34), 12265–12270.

Uda, S., Saito, T. H., Kudo, T., et al. (2013). Robustness and compensation of information transmission of signaling pathways. *Science*, 341(6145), 558–561.

Watson, J. D., & Crick, F. H. C. (1953). Molecular structure of nucleic acids: a structure for deoxyribose nucleic acid. *Nature*, 171(4356), 737–738.

Wolpert, L. (1969). Positional information and the spatial pattern of cellular differentiation. *Journal of Theoretical Biology*, 25(1), 1–47.

### **Further reading**

* Alon, U. (2019). *An Introduction to Systems Biology: Design Principles of Biological Circuits* (2nd ed.). CRC Press.  
* Bialek, W. (2012). *Biophysics: Searching for Principles*. Princeton University Press.  
* MacKay, D. J. C. (2003). *Information Theory, Inference, and Learning Algorithms*. Cambridge University Press.  
* Phillips, R., Kondev, J., Theriot, J., & Garcia, H. (2012). *Physical Biology of the Cell* (2nd ed.). Garland Science.