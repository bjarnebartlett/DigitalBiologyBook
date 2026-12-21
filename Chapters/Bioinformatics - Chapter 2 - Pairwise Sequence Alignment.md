
**Section 3-1: Sequence Alignment**

“Biology is written in a language of letters. Sequence alignment helps us read the story.”

**Introduction: Why Align Sequences?**

Imagine two ancient manuscripts, damaged with time, yet sharing mysterious similarities. By comparing the surviving text, historians can reconstruct their origin, authorship, and meaning. In bioinformatics, **sequence alignment** plays a similar role—except the manuscripts are biological sequences: DNA, RNA, or proteins. Alignment allows scientists to uncover evolutionary relationships, predict protein functions, and even track the origins of diseases.

At its core, **sequence alignment** is about matching sequences to see where they are the same, where they differ, and what that might mean. Whether you're comparing genes from humans and chimpanzees or scanning a bacterial genome for antibiotic resistance genes, sequence alignment is your entry point into the molecular language of life.

**Representing Sequences: The Alphabet of Life**

To compare biological sequences, we need to represent them digitally. Fortunately, biologists have agreed on a standard one-letter code for each nucleotide and amino acid.

**Nucleotide Codes**

| Symbol | Meaning | Explanation |
| :---- | :---- | :---- |
| A | Adenine |  |
| T | Thymine |  |
| G | Guanine |  |
| C | Cytosine |  |
| R | A or G | puRine |
| Y | C or T | pYrimidine |
| M | A or C | aMino |
| K | G or T | Keto |
| S | C or G | Strong interaction (3 bonds) |
| W | A or T | Weak interaction (2 bonds) |
| H | A, C, or T | Not G |
| B | C, G, or T | Not A |
| V | A, C, or G | Not T |
| D | A, G, or T | Not C |
| N | A, C, G, or T | aNy base |

**Amino Acid Codes**

| One-letter | Three-letter | Amino Acid |
| :---- | :---- | :---- |
| A | Ala | Alanine |
| C | Cys | Cysteine |
| D | Asp | Aspartic acid |
| E | Glu | Glutamic acid |
| F | Phe | Phenylalanine |
| G | Gly | Glycine |
| H | His | Histidine |
| I | Ile | Isoleucine |
| K | Lys | Lysine |
| L | Leu | Leucine |
| M | Met | Methionine |
| N | Asn | Asparagine |
| O | Pyl | Pyrrolysine |
| P | Pro | Proline |
| Q | Gln | Glutamine |
| R | Arg | Arginine |
| S | Ser | Serine |
| T | Thr | Threonine |
| U | Sec | Selenocysteine |
| V | Val | Valine |
| W | Trp | Tryptophan |
| X | Xaa | Undetermined |
| Y | Tyr | Tyrosine |
| Z | Glx | Glutamic acid or Glutamine |

**The Purpose of Sequence Alignment**

**Why align sequences at all?**

Sequence alignment answers key questions:

* **Are these genes related?**

* **Do they share a common ancestor?**

* **What do differences in sequence tell us about evolution or disease?**

**Alignment allows us to:**

* **Compare sequences** from different species (orthologs).

* **Detect gene duplications** within a genome (paralogs).

* **Predict function** of newly discovered genes.

* **Identify conserved domains** or motifs across species.

* **Design primers** for PCR experiments.

* **Infer phylogenetic trees** (evolutionary history).

**Objectives of Sequence Alignment**

By the end of section 3, you should be able to:

* Perform basic **BLAST** and **FASTA** searches.

* Interpret **E-values** and understand their significance.

* Use E-values to assess **homology** between sequences.

* Recognize E-values as a **sorting mechanism** in search outputs.

* Identify **orthologs** (genes in different species from a common ancestor).

* Identify **paralogs** (genes within the same species from duplication).

* Define and use **neighborhood words** in sequence searches.

* Understand **translated searches** (e.g., BLASTx, tBLASTn).

* Calculate **search space** in bits.

* Compute **E-values** based on search space and alignment score.

**Tools of the Trade: BLAST and FASTA**

**BLAST (Basic Local Alignment Search Tool):**

Think of BLAST as a "Google for genes." You input a query sequence, and it searches a vast database for similar sequences.

**Types of BLAST:**

* blastn – Nucleotide vs. nucleotide

* blastp – Protein vs. protein

* blastx – Translated nucleotide vs. protein database

* tblastn – Protein vs. translated nucleotide database

* tblastx – Translated nucleotide vs. translated nucleotide

**FASTA:**

The term **FASTA** can be confusing because it refers to both:

1. **A File Format**, and

2. **A Sequence Alignment Algorithm/Tool** (developed before BLAST).

**1\. FASTA as a File Format**

FASTA files are plain-text files used to represent nucleotide or protein sequences. They are universally accepted in bioinformatics tools and pipelines.

**FASTA File Format Example:**

\>Sequence\_ID Description (optional)

ATCGTACGATCGATCGATCGTAGCTAGCTA

Each sequence begins with a **greater-than (\>) symbol**, followed by a **sequence ID** and optional description. The actual sequence is listed on subsequent lines.

**2\. FASTA as an Alignment Tool**

FASTA (the algorithm/tool) predates BLAST and performs **local sequence alignment** using a different methodology. It's particularly useful when:

* You're aligning very divergent sequences.

* You want more sensitive alignments for certain cases.

Although FASTA is slower than BLAST, it can be more accurate under specific conditions.

**Translated Search (e.g., BLASTx):**

When nucleotide sequences are converted into six possible protein translations before aligning to protein databases. Useful when:

* You're unsure about reading frame.

* You suspect a protein-coding gene in a DNA sequence.

**3.4 Practical Exercise: Finding Rare Amino Acids**

**Task:** Search the protein database for accession number **NP\_003000.1** and locate the rare amino acid **selenocysteine (U)**.

This exercise helps reinforce the concept of sequence representation and the use of databases in identifying specific residues.

Try this mini-project:

1. Go to the NCBI Protein database.

2. Search for **NP\_003000.1**.

3. Find the location of **selenocysteine (U)** in the sequence.

**Why it matters:**

* Selenocysteine is not directly coded by standard codons.

* It’s inserted during translation by special mechanisms (e.g., SECIS elements).

* Learning to find such rare residues trains your eye for special functional elements in proteins.

**Vocabulary Terms:**

| Term | Definition |
| :---- | :---- |
| **Sequence Alignment** | The process of comparing two or more sequences to identify regions of similarity that may indicate structural, functional, or evolutionary relationships. |
| **E-value (Expectation Value)** | A statistical value representing the number of expected matches by chance in a database search; lower E-values indicate more significant alignments. |
| **Homology** | Similarity between sequences due to shared ancestry. |
| **Ortholog** | Genes in different species that evolved from a common ancestral gene through speciation. |
| **Paralog** | Genes related by duplication within the same genome; they may evolve new functions. |
| **BLAST (Basic Local Alignment Search Tool)** | A fast, heuristic-based algorithm for finding local sequence alignments between a query and database sequences. |
| **FASTA (Format)** | A text-based format for representing nucleotide or protein sequences; begins with a \> followed by a sequence ID and optional description. |
| **FASTA (Tool)** | An early sequence alignment algorithm that identifies regions of local similarity using word-based seeding and scoring matrices; slower but sometimes more sensitive than BLAST. |
| **Translated Search** | A method that converts nucleotide sequences into their six possible protein translations to align with a protein database (e.g., BLASTx). |
| **Selenocysteine (U)** | The 21st amino acid, rare and encoded by a UGA stop codon under specific conditions involving special translation signals. |
| **Search Space** | The total number of sequence comparisons made during a database search; influences the calculation of E-values. |
| **Score (Alignment Score)** | A numerical value representing the quality of an alignment, calculated from matches, mismatches, and gaps using a scoring matrix. |
| **Gap** | A space introduced into one sequence during alignment to maximize similarity with another sequence; represents an insertion or deletion (indel). |
| **Mismatch** | A position in the alignment where two sequences have different nucleotides or amino acids. |
| **Match** | A position in the alignment where both sequences have the same character (nucleotide or amino acid). |
| **Substitution** |  |

**Chapter 3.2: Homology in Sequence Alignment**

*“Genes are not just strings of letters — they are echoes of evolutionary history. Alignment reveals the echoes; homology tells the story.”*

**3.2.1 Homology: What Does It Mean for Sequences to Be Related?**

When we align sequences, we often ask: **"Are these two sequences related?"** In bioinformatics, **homology** refers to the evolutionary relationship between biological sequences. But “related” in biology can mean many things. Are they similar? Are they identical? Did they come from the same ancestral gene?

Determining whether two sequences are homologous helps infer shared ancestry, functional similarity, and evolutionary pathways. Homology is a **binary concept**—sequences are either homologous or not. This section focuses on how **homology** and its related concepts—**similarity, identity, orthology, paralogy**, and more—help us interpret alignment results. These terms guide us in distinguishing between sequences that share a common ancestor and those that just look alike by coincidence or function.

**Types of Homologs**

| Term | Description |
| :---- | :---- |
| **Orthologs** | Homologous sequences in different species that diverged after a speciation event. |
| **Paralogs** | Homologous sequences within the same species that arose from gene duplication. |
| **Analogous** | Sequences that perform similar functions or have similar structures but do not share a common ancestor. |
| **Xenologs** | Sequences that are similar due to horizontal gene transfer between species. |

**Key Concepts in Evolutionary Relationships**

| Term | Definition |
| :---- | :---- |
| **Homology** | **Sequences are homologous if they share a common evolutionary ancestor.** |
| **Similarity** | **Refers to how alike two sequences appear, regardless of evolutionary history.** |
| **Identity** | **A mathematical measure: the exact match of letters (A \= A, G \= G, etc.).** |

**Homology**

* Binary concept: either sequences are homologous, or they are not.

* Cannot be expressed as a percentage.

* Homology is inferred from high similarity and biological context (e.g., species relationships).

**Similarity**

Includes **conservative substitutions**. For example, valine (V) → leucine (L) –are different amino acids but have similar chemical properties. 

* Often calculated as identity \+ conservative substitutions.

* Helps guide homology inference.

* Depends on how many changes preserve function (e.g., leucine → isoleucine \= similar, not identical).

**Identity**

Each exact match is counted. Does **not** account for biochemical properties.

* % Identity \= (Number of exact matches) / (Alignment length).

* Exact 1-to-1 matches; no room for biochemical wiggle room.

**Conservation in Protein Sequences**

Conservative substitutions preserve the function and structure of proteins. For example, replacing leucine with isoleucine may not significantly affect protein function due to their similar hydrophobic nature.

**Sequence Alignment Example**

Consider the alignment (RES) between **Retinol Binding Protein (RBP)** and **lactoglobulin (LAC)**:

\[RBP\]MVLSEGEWQLVLHVWAKVEADVAGHGQDILIRLFKSHPETLEKFDRFKHLKTEAEM-KASEDLKK

\[LAC\]MVVA-GEWQLILHVWA-VEKDVAGHGQDIVIRLHKSHPEALEKFDRFQRLKTELEAEKASEDLKE

\[RES\]\*\*:: \*\*\*\*\*:\*\*\*\*\* \*\* \*\*\*\*\*\*\*\*\*:\*\*\*.\*\*\*\*\*:\*\*\*\*\*\*\*:.\*\*\*\* \*  \*\*\* \*\*\*\*:

* **One dot (.)**: Somewhat similar residues.

* **Two dots (::)**: Very similar residues.

* **No symbol**: Mismatch.

Different alignment tools may use different notations, but the principles remain consistent.

**Practical Example: Human vs. Bovine RBP**

Query:  MSATAKGRVRLLNNWDVCADMVGTFTDTEDPAKFKMKYWGVASFLQKG

Sbjct:  MSATAKGRVRLLNNWDVCADMVGTFTDTEDPAKFKMKYWGVASFLQKG

**Alignment Statistics:**

* **Score**: 104 bits (259)

* **E-value**: 1e-21

* **Identities**: 48/48 (100%)

* **Positives**: 48/48 (100%)

* **Gaps**: 0/48 (0%)

This perfect match suggests a **high degree of conservation**, indicating strong evolutionary pressure to maintain function.

**Phylogenetic Implications**

Once we establish homology, we go deeper: *how* are they related?

**Orthologs**

* Homologous genes separated by a speciation event.

* Usually retain the same function across species.

* Example: Human RBP and mouse RBP.

**Paralogs**

* Homologous genes arising from duplication within the same genome.

* May evolve new functions.

* Example: Human gene A1 and Human gene A2 after a duplication event.

**Analogous**

* Genes or proteins that perform similar functions but do not share a common ancestor.

* A case of convergent evolution.

**Xenologs**

* Genes whose similarity is due to horizontal gene transfer (e.g., from one species to another, not by descent).

**Orthologs vs. Paralogs in Evolution: A Simple Example**

Imagine five genes in the human and mouse mammalian ancestral species: **A, B, C, D, and E**.

At some point:

* **Gene A duplicates** → **A1** and **A2**.

* Over millions of years, mammals evolve.

* Each mammal species now has **A1**, **A2**, **B**, **C**, **D**, and **E**.

So now we have:

* **Human A1** and **Mouse A1** \= **orthologs**

* **Human A1** and **Human A2** \= **paralogs**

This is how gene duplication and speciation shape the gene landscape we analyze today. Which do you think are more closely related? **Human A1** and **Mouse A1** (the orthologs) or **Human A1 and Human A2** (the paralogs)**?** 

**Summary**

* Homology is about **evolutionary relationships**, not just sequence similarity.

* **Identity** is a strict measure; **similarity** includes conservative changes.

* **Orthologs** and **paralogs** help trace gene function and evolution.

* Sequence alignment tools provide metrics like **E-values**, **identity**, and **similarity** to assess homology.

**Vocabulary:**

| Term | Definition |
| :---- | :---- |
| **Homology** | A binary relationship indicating common evolutionary ancestry between two sequences. |
| **Similarity** | A measure of how closely sequences resemble each other, including identical and conservatively substituted residues. |
| **Identity** | The proportion of exactly matching residues in an alignment. |
| **Conservative Substitution** | A change in amino acid that preserves similar properties (e.g., charge, size, hydrophobicity). |
| **Ortholog** | Genes in different species that diverged due to speciation and typically retain the same function. |
| **Paralog** | Genes related by duplication within a genome; may evolve new functions. |
| **Analogous** | Sequences or structures that perform similar functions but do not share ancestry. |
| **Xenolog** | Genes acquired through horizontal gene transfer across species. |
| **Alignment Length** | Total number of positions considered in an alignment. |
| **Gaps** | Spaces introduced in alignments to maximize matching regions; represent insertions or deletions. |
| **Positives** | Alignment positions that are either identical or conservatively substituted. |
| **Phylogeny** | The evolutionary history and relationships among genes or species. |

**Chapter 3: Sequence Alignment – Aligning DNA and Protein Sequences**

“Biology is now accelerating at a pace more like physics.”  
— Craig Venter

**Introduction: Why Align Sequences?**

Imagine receiving two ancient scrolls written in nearly identical dialects. You’re an archaeologist tasked with discovering their similarities and differences. The words might have shifted over centuries—some deleted, some swapped—but their meanings still shimmer beneath the surface.

This is exactly the challenge bioinformatics faces when aligning biological sequences. Whether DNA, RNA, or protein, these sequences contain the genetic instructions that define life. By aligning them, we reveal shared ancestry, functional relationships, and evolutionary patterns. Sequence alignment is a cornerstone technique in genomics, proteomics, and evolutionary biology.

In this chapter, we'll uncover how sequence alignment works, why protein sequences are often preferred, and how tools like FASTA and scoring matrices make it all possible. We'll walk through classic examples, such as the alignment of globins, and learn the principles that drive modern alignment algorithms.

So grab your molecular magnifying glass—it's time to line up some sequences\!

**1\. What is Sequence Alignment?**

Sequence alignment is the process of arranging sequences of nucleotides (DNA or RNA) or amino acids (proteins) to identify regions of similarity that may indicate functional, structural, or evolutionary relationships.

Alignments can reveal:

* Conserved motifs or domains

* Mutations (substitutions, insertions, deletions)

* Phylogenetic relationships

* Gene function predictions

There are two major types of sequence alignment:

* **Pairwise alignment** – Comparing two sequences

* **Multiple sequence alignment (MSA)** – Comparing more than two sequences (covered in a later chapter)

**2\. Types of Pairwise Alignment**

**2.1 Global Alignment**

* Compares sequences from end to end

* Useful when sequences are of similar length and expected to be homologous throughout

* Algorithm: **Needleman–Wunsch**

**2.2 Local Alignment**

* Finds regions of similarity within parts of the sequences

* Ideal for sequences with conserved subsequences or motifs

* Algorithm: **Smith–Waterman**

**2.3 Semi-global Alignment**

* Ignores gaps at the ends of sequences

* Good for aligning a short read (like from RNA-seq) to a longer reference sequence

**3\. Scoring Systems: How Matches Are Measured**

**3.1 Match, Mismatch, and Gaps**

* **Match**: Two identical characters (e.g., A aligned with A)

* **Mismatch**: Different characters aligned (e.g., A with G)

* **Gap**: Insertion or deletion (indel) represented by a dash (–)

Each alignment is scored based on:

* **Match Score**

* **Mismatch Penalty**

* **Gap Penalties**:

  * **Gap opening penalty**: Starting a gap

  * **Gap extension penalty**: Extending an existing gap

**3.2 Protein Alignment is Preferred**

Why are proteins often favored over DNA in alignments?

| Feature | Protein | DNA |
| :---- | :---- | :---- |
| Alphabet size | 20 amino acids | 4 nucleotides |
| Informative power | Higher | Lower |
| Biophysical diversity | Great | Minimal |
| Evolutionary “look-back” | Up to 1 billion years | \~600 million years |

Moreover, many amino acids have similar chemical properties, allowing for more biologically relevant scoring using substitution matrices.

**4\. Substitution Matrices: Quantifying Similarity**

**4.1 PAM (Point Accepted Mutation)**

* Based on observed mutations in closely related proteins

* PAM1: 1% accepted mutations

* Higher PAM numbers for more divergent sequences

**4.2 BLOSUM (Blocks Substitution Matrix)**

* Based on conserved blocks in multiple sequence alignments

* BLOSUM62 is the most widely used

* Lower numbers (e.g., BLOSUM45) for more divergent sequences

These matrices assign different scores to substitutions based on evolutionary likelihood.

**5\. Aligning Protein vs. DNA Sequences**

**5.1 Translating DNA to Protein**

DNA sequences can be translated into proteins using the genetic code. This is useful because:

* Protein sequences are less prone to silent mutations

* More informative alignments

* Better functional predictions

However, DNA alignment is still valuable:

* Noncoding regions (e.g., regulatory sequences)

* Closely related species (e.g., human vs. Neanderthal)

**6\. Example: Globin Alignment**

One of the earliest examples of protein sequence alignment comes from the study of **globins**—oxygen-binding proteins like hemoglobin and myoglobin.

In 1961, Watson and Kendrew aligned alpha and beta globin sequences to reveal conserved regions. This was among the first glimpses into the molecular basis of evolution.

text

CopyEdit

Query: 181 catcaactacaactccaaagacacccttacacccactaggatatcaacaaacctacccac 240

            \|\|\|\|\|\|\|\| \|\|\|\| \|\|\|\|\|\| \|\|\|\|\| \| \|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|\|

Sbjct: 189 catcaactgcaaccccaaagccacccct-cacccactaggatatcaacaaacctacccac 247

Here, matches, mismatches, and a gap reveal both the similarity and divergence between sequences.

**7\. FASTA and Sequence Databases**

**7.1 FASTA Format**

The standard format for representing sequences:

text

CopyEdit

\>sequence\_id description

ATCGTACGTACGTTAGC...

**7.2 FASTA Algorithm**

* Introduced by Lipman and Pearson (1985)

* Fast local alignment

* Heuristic approach to find similar sequences in databases

Other tools include:

* **BLAST** (Basic Local Alignment Search Tool)

* **ClustalW** (for MSA)

**8\. Alignment Algorithms**

**8.1 Dynamic Programming**

Used by Needleman-Wunsch and Smith-Waterman:

* Constructs a matrix of scores

* Finds optimal alignment by backtracking

**8.2 Heuristic Methods**

Used by FASTA and BLAST:

* Faster

* May miss optimal alignments

* Suitable for large database searches

**8.3 Affine Gap Penalties**

Instead of penalizing each gap equally:

* Gap opening: High penalty

* Gap extension: Lower penalty  
  This better reflects biological reality (long insertions/deletions are more likely than many short ones).

**9\. Applications of Sequence Alignment**

* **Comparative genomics**: Align genomes to study evolution

* **Molecular phylogenetics**: Build evolutionary trees

* **Gene prediction**: Identify exons and introns

* **Functional annotation**: Infer gene/protein function from homology

* **Medical genetics**: Detect mutations, study disease alleles

**10\. Challenges in Sequence Alignment**

* **Repetitive sequences**: Cause ambiguous alignments

* **Highly divergent sequences**: Harder to align

* **Computational cost**: Especially in multiple sequence alignment

* **Biological interpretation**: Not all alignments imply function or homology

**11\. Looking Forward**

With the explosion of genomic data, alignment tools are evolving. Cloud computing, machine learning, and graph-based approaches are pushing the boundaries of what we can align and understand.

Soon, we may be aligning entire ecosystems’ worth of data—from microbiomes to metagenomes—turning the scrolls of life into readable libraries.

**Vocabulary List**

| Term | Definition |
| :---- | :---- |
| **Sequence Alignment** | Arrangement of DNA, RNA, or protein sequences to identify similarities |
| **Global Alignment** | Aligns sequences from start to end |
| **Local Alignment** | Finds the best matching region between sequences |
| **Match** | Identical nucleotides or amino acids in alignment |
| **Mismatch** | Different residues aligned |
| **Gap** | Insertion or deletion in alignment, represented by “–” |
| **Gap Penalty** | Score reduction for introducing gaps |
| **Affine Gap Penalty** | Higher cost for opening a gap, lower for extending it |
| **FASTA** | A sequence format and an early alignment tool |
| **BLAST** | Widely used tool for local sequence alignment |
| **PAM Matrix** | Scoring matrix based on observed mutations |
| **BLOSUM Matrix** | Matrix based on conserved sequence blocks |
| **Needleman–Wunsch** | Algorithm for global alignment using dynamic programming |
| **Smith–Waterman** | Algorithm for local alignment |
| **Homology** | Similarity due to shared ancestry |
| **Substitution Matrix** | A scoring table for amino acid or nucleotide substitutions |

**Chapter 3-4: Substitution Matrices – Scoring Evolutionary Change**

“The score tells the story.”  
— Bioinformatics proverb

**1\. Introduction: Why Substitution Matrices Matter**

Imagine trying to compare two ancient texts written in different dialects. Some words are identical, others are similar, and some are completely different. To make sense of the changes, you’d need a guide—a dictionary of how likely one word is to have evolved into another.

In bioinformatics, **substitution matrices** serve this purpose. They quantify how likely one amino acid is to be replaced by another over evolutionary time. These matrices are essential for scoring alignments, especially in protein sequences, where chemical properties and evolutionary pressures shape substitutions.

---

**2\. What Is a Substitution Matrix?**

A **substitution matrix** is a table that assigns scores to every possible pair of amino acids (or nucleotides). These scores reflect the likelihood or evolutionary favorability of one amino acid replacing another.

* **Positive scores**: Likely substitutions (e.g., conservative changes)

* **Negative scores**: Unlikely substitutions (e.g., radical changes)

These matrices are **not symmetric by chance**—they are symmetric because the probability of A replacing B is considered equal to B replacing A in most models.

---

**3\. PAM Matrices: Mutation-Based Scoring**

**PAM** stands for **Point Accepted Mutation**. These matrices are derived from observed mutations in closely related proteins.

* **PAM1**: Represents 1% accepted mutations per 100 amino acids.

* **PAM250**: Extrapolated to represent 250% accepted mutations—used for more divergent sequences.

**Key Features:**

* Based on evolutionary models.

* Extrapolated to simulate deeper evolutionary distances.

* **Shallow matrices** (e.g., PAM10) are better for closely related sequences.

* **Deep matrices** (e.g., PAM250) are better for distantly related sequences.

**Example**: PAM250 assigns a score of 2 for M→S, while PAM10 might assign a higher score for the same substitution due to its focus on recent divergence.

---

**4\. BLOSUM Matrices: Conservation-Based Scoring**

**BLOSUM** stands for **Blocks Substitution Matrix**. These are derived from conserved regions (blocks) in multiple sequence alignments.

* **BLOSUM62**: Built from sequences with less than 62% identity.

* **BLOSUM80**: Built from more closely related sequences.

* **BLOSUM45**: Built from more divergent sequences.

**Key Features:**

* No extrapolation—based on actual observed substitutions.

* Higher-numbered matrices (e.g., BLOSUM80) are **shallow**.

* Lower-numbered matrices (e.g., BLOSUM45) are **deep**.

**Example**: Human RNAse H2A is 64% identical to lizard RNAse H2A—too close for BLOSUM62, but suitable for BLOSUM80.

---

**5\. Shallow vs. Deep Matrices**

| Matrix Type | Example | Best For | Notes |
| :---- | :---- | :---- | :---- |
| Shallow | PAM10, BLOSUM80 | Closely related sequences | Higher match scores |
| Deep | PAM250, BLOSUM45 | Distantly related sequences | Lower match scores, more tolerant of divergence |

Choosing the right matrix depends on the **evolutionary distance** between sequences and the **length** of the alignment.

---

**6\. Scoring Alignments with Substitution Matrices**

Let’s apply what we’ve learned to a real example.

**Alignment:**

msatakgrv

vsatakgrv

**Using BLOSUM62:**

* Match/mismatch scores: 144545654

* Total score: **38**

**Using PAM250:**

* Match/mismatch scores: 222325564

* Total score: **31**

**Interpretation**: BLOSUM62 gives a higher score, suggesting it’s more suitable for this alignment—likely because the sequences are relatively similar.

---

**7\. Practical Applications**

* **Protein function prediction**: Identify conserved residues.

* **Phylogenetics**: Infer evolutionary relationships.

* **Database searches**: Tools like BLAST use BLOSUM62 by default.

* **Drug design**: Understand mutation impacts on protein targets.

---

**8\. Summary**

Substitution matrices are the backbone of protein sequence alignment. They transform biological intuition into quantifiable scores, enabling algorithms to detect meaningful similarities across evolutionary time.

| Matrix | Based On | Best For | Example |
| :---- | :---- | :---- | :---- |
| PAM | Mutation rates | Evolutionary modeling | PAM250 |
| BLOSUM | Conserved blocks | Empirical similarity | BLOSUM62 |

Choosing the right matrix is both an art and a science—guided by the evolutionary context of your sequences.

| Vocabulary List |  |
| :---- | :---- |
| Term | Definition |
| Substitution Matrix | A scoring table used in sequence alignment to quantify the likelihood of one amino acid being replaced by another. |
| PAM (Point Accepted Mutation) | A family of substitution matrices based on observed mutations in closely related proteins, extrapolated for evolutionary distance. |
| PAM1 | A matrix representing 1% accepted mutations; used for closely related sequences. |
| PAM250 | A matrix extrapolated to represent 250% accepted mutations; used for distantly related sequences. |
| BLOSUM (Blocks Substitution Matrix) | A family of substitution matrices based on conserved regions (blocks) in multiple sequence alignments. |
| BLOSUM62 | The most commonly used BLOSUM matrix, built from sequences with less than 62% identity. |
| Shallow Matrix | A substitution matrix designed for closely related sequences (e.g., PAM10, BLOSUM80). |
| Deep Matrix | A substitution matrix designed for distantly related sequences (e.g., PAM250, BLOSUM45). |
| Conservative Substitution | A substitution between amino acids with similar properties, often scored positively. |
| Radical Substitution | A substitution between amino acids with different properties, often scored negatively. |
| Log-Odds Score | A scoring method used in substitution matrices, calculated as the logarithm of the ratio of observed to expected substitution frequencies. |
| Alignment Score | The total score of a sequence alignment, calculated using a substitution matrix and gap penalties. |
| Gap Penalty | A score reduction applied when a gap (insertion or deletion) is introduced in an alignment. |
| Ortholog | Genes in different species that evolved from a common ancestral gene by speciation. |
| Similarity | The degree to which sequences are alike, including both identical and conservatively substituted residues. |

**Chapter 3-5: Local vs. Global Alignment**

**Introduction**

In the field of bioinformatics, sequence alignment is a foundational technique used to identify regions of similarity that may indicate functional, structural, or evolutionary relationships between biological sequences. These sequences can be DNA, RNA, or proteins. Two primary types of pairwise sequence alignment are **global alignment** and **local alignment**. Understanding the differences between these approaches, their algorithms, and their appropriate applications is essential for interpreting biological data accurately.

This section explores the conceptual and practical distinctions between global and local alignment. It introduces the algorithms that underpin each method—**Needleman-Wunsch** for global alignment and **Smith-Waterman** for local alignment—and discusses how scoring systems, gap penalties, and alignment strategies influence the results. Through examples and comparisons, students will gain a deeper understanding of how to choose and apply the appropriate alignment method for different biological questions.

**What is Sequence Alignment?**

**Sequence alignment** is the process of arranging two or more sequences to identify regions of similarity. These similarities may arise from functional, structural, or evolutionary relationships. Alignments can be used to:

* Infer homology between genes or proteins.

* Predict the function of unknown sequences.

* Identify conserved motifs or domains.

* Assist in phylogenetic analysis.

There are two main types of pairwise sequence alignment:

* **Global alignment**: Aligns sequences from beginning to end.

* **Local alignment**: Identifies the most similar subregions within the sequences.

**Global Alignment**

**Definition and Characteristics**

**Global alignment** attempts to align every residue in every sequence. It is most effective when the sequences are of similar length and are expected to be homologous over their entire length.

Key characteristics of global alignment:

* Aligns sequences from start to finish.

* Often introduces gaps to maximize alignment score.

* Suitable for comparing closely related sequences.

**Needleman-Wunsch Algorithm**

The **Needleman-Wunsch algorithm**, developed in 1970, is the classic dynamic programming approach for global alignment. It constructs a scoring matrix where each cell represents the best score for aligning prefixes of the sequences up to that point.

**End Gap Penalties**

In global alignment, **end gaps are penalized**, which forces the alignment to span the entire length of both sequences. This can lead to suboptimal alignments when sequences differ significantly in length or contain non-homologous terminal regions.

Example:

Sequence A: M-N-A-L-S-D-R-T

Sequence B: M-G-S-D-R-T-T-E-T

Score: \-5 (with end gap penalties)

**Local Alignment**

**Definition and Characteristics**

**Local alignment** focuses on finding the most similar subregions within two sequences. It is particularly useful when sequences differ in length or contain only a small region of similarity.

Key characteristics of local alignment:

* Aligns the most similar subsequences.

* Ignores flanking regions with low similarity.

* Suitable for comparing distantly related sequences or domains.

**Smith-Waterman Algorithm**

The **Smith-Waterman algorithm**, introduced in 1981, is the dynamic programming method for local alignment. It modifies the Needleman-Wunsch approach to allow alignments to start and end at any position.

**Algorithm Steps:**

1. **Initialization**: The first row and column are initialized to zero.

2. **Matrix Filling**: Each cell is filled using:

F(i,j)=max⁡{0F(i−1,j−1)+match/mismatch scoreF(i−1,j)+gap penaltyF(i,j−1)+gap penalty*F*(*i*,*j*)=max⎩⎨⎧​0*F*(*i*−1,*j*−1)+match/mismatch score*F*(*i*−1,*j*)+gap penalty*F*(*i*,*j*−1)+gap penalty​

3. **Traceback**: Begins at the cell with the highest score and continues until a cell with zero is reached.

\[Figure 3.5.4: Smith-Waterman scoring matrix and traceback path\]

**No End Gap Penalties**

Local alignment **does not penalize end gaps**, allowing the algorithm to focus on the most similar internal regions. This often results in higher alignment scores and more biologically meaningful results for sequences with partial similarity.

Example:

Sequence A: M-N-A-L-S-D-R-T

Sequence B: M-G-S-D-R-T-T-E-T

Score: 10 (without end gap penalties)

**Comparing Global and Local Alignment**

| Feature | Global Alignment | Local Alignment |
| :---- | :---- | :---- |
| Algorithm | Needleman-Wunsch | Smith-Waterman |
| Alignment Scope | Entire sequence | Subsequence |
| End Gap Penalty | Yes | No |
| Best For | Similar-length, homologous sequences | Dissimilar-length, partially similar sequences |
| Gaps | Often many small gaps | Few, longer gaps |
| Identity % | Higher | Lower |

**Example: Word Alignment**

Consider aligning the words:

* Sequence A: CURRENT—-T-OPIC-S

* Sequence B: CURRENTLYTROPICAL

**Global alignment** forces alignment across the entire length, introducing many gaps to maintain sequence order.

**Local alignment** focuses on the best matching region (e.g., "TOPIC" vs. "TROPIC"), ignoring mismatched ends.

**Gap Penalties: Opening vs. Extension**

In both global and local alignment, **gap penalties** are used to discourage excessive insertion or deletion of residues.

* **Gap opening penalty (G)**: Cost to start a new gap.

* **Gap extension penalty (L)**: Cost to extend an existing gap.

Most algorithms use higher penalties for opening a gap than for extending it.

Example:

* Gap opening penalty: G=−5*G*\=−5

* Gap extension penalty: L=−1*L*\=−1

**Alignment Comparison**

**Alignment A:**

GCTACTAG-T-T--CGC-T-TAGC

GCTACTAGCTCTAGCGCGTATAGC

Penalty \= 5G \+ 6L \= \-31

**Alignment B:**

GCTACTAGTT------CGCTTAGC

GCTACTAGCTCTAGCGCGTATAGC

Penalty \= 1G \+ 6L \= \-11

Despite having more mismatches, Alignment B is favored due to fewer gap openings.

**Practical Considerations**

**When to Use Global Alignment**

* Comparing full-length genes or proteins.

* Sequences are of similar length and expected to be homologous throughout.

* Applications: genome assembly, ortholog identification.

**When to Use Local Alignment**

* Searching for conserved domains or motifs.

* Sequences differ in length or contain non-homologous regions.

* Applications: database searches (e.g., BLAST), domain identification.

**Biological Relevance**

Local alignment often yields more biologically meaningful results, especially when comparing sequences from different organisms or identifying functional domains within larger sequences.

**Key Terms**

* **Global Alignment**: Sequence alignment that spans the entire length of both sequences.

* **Local Alignment**: Sequence alignment that identifies the most similar subregions.

* **Needleman-Wunsch Algorithm**: Dynamic programming algorithm for global alignment.

* **Smith-Waterman Algorithm**: Dynamic programming algorithm for local alignment.

* **Gap Penalty**: Score deduction for introducing gaps in an alignment.

* **Gap Opening Penalty**: Higher penalty for starting a new gap.

* **Gap Extension Penalty**: Lower penalty for extending an existing gap.

* **End Gap Penalty**: Penalty applied to gaps at the beginning or end of sequences in global alignment.

* **Scoring Matrix**: Matrix used to assign scores to matches, mismatches, and gaps.

* **Traceback**: Process of reconstructing the optimal alignment from the scoring matrix.

**Review Questions**

1. What are the main differences between global and local alignment in terms of algorithm behavior and biological application?

2. Why does the Smith-Waterman algorithm not penalize end gaps, and how does this affect the resulting alignment?

3. Given two sequences with a conserved domain but different lengths, which alignment method would be more appropriate and why?

4. How do gap opening and extension penalties influence the structure of an alignment?

5. Construct a simple scoring matrix and perform a global alignment on the sequences "GATTACA" and "GCATGCU".

**Further Reading**

1. Needleman, S. B., & Wunsch, C. D. (1970). A general method applicable to the search for similarities in the amino acid sequence of two proteins. *Journal of Molecular Biology*, 48(3), 443–453.

2. Smith, T. F., & Waterman

**Dynamic Programming in Sequence Alignment**

**Introduction**

Dynamic programming is a foundational algorithmic technique in bioinformatics, particularly for solving problems in **sequence alignment**. It provides a systematic way to compute optimal alignments between biological sequences—DNA, RNA, or proteins—by breaking down the problem into smaller, manageable subproblems and building up the solution.

This chapter introduces the principles of dynamic programming, its application in **global** and **local** sequence alignment, and the algorithms that implement it, such as **Needleman-Wunsch** and **Smith-Waterman**. Understanding these methods is essential for interpreting sequence similarity and for appreciating the heuristics used in faster tools like BLAST.

---

**6.1 Objectives**

* Understand the concept of dynamic programming

* Apply dynamic programming to sequence alignment

* Distinguish between global and local alignment

* Use scoring matrices and gap penalties

* Trace back optimal alignments from scoring matrices

---

**6.2 What is Dynamic Programming?**

Dynamic programming (DP) is a method for solving complex problems by dividing them into simpler subproblems. It is particularly useful when the problem has **overlapping subproblems** and **optimal substructure**—properties that are characteristic of sequence alignment.

In sequence alignment, DP is used to fill a matrix where each cell represents the best score for aligning prefixes of two sequences. The final alignment is obtained by tracing back from the optimal score.

---

**6.3 Global vs. Local Alignment**

| Type | Algorithm | Purpose |
| :---- | :---- | :---- |
| **Global Alignment** | Needleman-Wunsch | Aligns entire sequences from end to end |
| **Local Alignment** | Smith-Waterman | Finds the best matching region within sequences |

* **Global alignment** is ideal when sequences are of similar length and expected to be similar throughout.

* **Local alignment** is better for identifying conserved regions within otherwise divergent sequences.

---

**6.4 Scoring Systems**

Dynamic programming relies on a **scoring system** to evaluate alignments:

* **Match score**: Positive value for identical residues

* **Mismatch penalty**: Negative value for substitutions

* **Gap penalty**: Negative value for insertions/deletions (indels)

Scoring matrices like **PAM** and **BLOSUM** are used for protein alignments to reflect evolutionary substitution probabilities.

---

**6.5 The DP Matrix**

To align two sequences, a matrix is constructed with one sequence along the top and the other along the side. Each cell is filled based on the best score from:

1. **Diagonal** (match/mismatch)

2. **Left** (gap in vertical sequence)

3. **Above** (gap in horizontal sequence)

**Needleman-Wunsch (Global Alignment)**

First row and column initialized with cumulative gap penalties

**Smith-Waterman (Local Alignment)**

Initialization:

* First row and column set to zero

Recurrence:

* 

0 \\\\ M(i-1,j-1) \+ \\text{match/mismatch} \\\\ M(i-1,j) \+ \\text{gap penalty} \\\\ M(i,j-1) \+ \\text{gap penalty} \\end{cases} \$\$

Traceback:

* Start from the highest scoring cell and trace back to a cell with score 0

---

**6.6 Example: Aligning Two Sequences**

Given sequences:

* Sequence A: **GATTACA**

* Sequence B: **GCATGCU**

Using a simple scoring scheme:

* Match \= \+1

* Mismatch \= \-1

* Gap \= \-1

A DP matrix is constructed and filled using the recurrence relations. The optimal alignment is then derived by tracing back through the matrix.

---

**6.7 Applications in Bioinformatics**

* **Gene and protein comparison**

* **Phylogenetic analysis**

* **Motif and domain identification**

* **Benchmarking heuristic algorithms (e.g., BLAST)**

Dynamic programming provides the **gold standard** for alignment accuracy, though it is computationally intensive for large datasets.

---

**Vocabulary**

| Term | Definition |
| :---- | :---- |
| **Dynamic Programming** | Algorithmic technique for solving problems by combining solutions to subproblems |
| **Global Alignment** | Aligns entire sequences from start to end |
| **Local Alignment** | Finds the best matching region between sequences |
| **Needleman-Wunsch** | Algorithm for global alignment |
| **Smith-Waterman** | Algorithm for local alignment |
| **Scoring Matrix** | Table of scores for matches/mismatches (e.g., BLOSUM, PAM) |
| **Gap Penalty** | Score deduction for insertions or deletions |
| **Traceback** | Process of reconstructing the optimal alignment from the DP matrix |
| **Match/Mismatch** | Scoring rules for aligned residues |
| **Alignment Matrix** | Grid used to compute alignment scores between sequences |

**Chapter 7: BLAST and E-values**

**Introduction**

In the realm of bioinformatics, the ability to compare biological sequences efficiently and accurately is foundational. One of the most widely used tools for this purpose is **BLAST** (Basic Local Alignment Search Tool). This chapter explores the principles behind BLAST, the interpretation of its results—particularly the **E-value**, and how these tools are used to infer biological relationships such as **homology**, **orthology**, and **paralogy**.

We will delve into the mechanics of BLAST, including its algorithmic shortcuts, the role of word size and neighborhood words, and the mathematical underpinnings of E-value calculations. By the end of this chapter, you will be equipped to perform BLAST searches, interpret their outputs, and apply these insights to real biological questions.

---

**7.1 Objectives of Sequence Alignment and BLAST**

* Perform BLAST and FASTA searches

* Interpret E-values and use them to assess homology

* Understand the role of word size and neighborhood words

* Use translated BLAST searches (e.g., tblastn, blastx)

* Calculate search space and E-values

* Identify orthologs and paralogs

* Adjust BLAST parameters for optimal results

---

**7.2 BLAST Basics**

BLAST is a heuristic algorithm designed to find regions of local similarity between sequences. It compares a query sequence against a database and identifies matches based on scoring matrices and gap penalties.

**Why Use BLAST?**

* Identify related genes or proteins

* Discover orthologs and paralogs

* Investigate alternative splicing via ESTs

* Find functionally important amino acids

**Protein vs. DNA Searches**

Protein-level searches are generally preferred due to:

* Greater diversity (20 amino acids vs. 4 nucleotides)

* More informative substitution matrices

* Better statistical significance

---

**7.3 Word Size and Sensitivity**

BLAST uses a **word size** (default \= 3 for proteins) to initiate matches. Smaller word sizes increase sensitivity but reduce speed. **Neighborhood words** allow for conservative mismatches, improving sensitivity without drastically increasing computational cost.

| Program | Word Size | Sensitivity |
| :---- | :---- | :---- |
| FASTA (ktup=1) | 1 | High |
| BLAST | 3 | Moderate |
| MegaBLAST | 28 (nucleotides) | Low (for very similar sequences) |

---

**7.4 Translated Searches**

BLAST supports translated searches to bridge DNA and protein comparisons:

| Program | Query | Database | Description |
| :---- | :---- | :---- | :---- |
| blastp | Protein | Protein | Protein vs. protein |
| blastn | DNA | DNA | Nucleotide vs. nucleotide |
| blastx | DNA (translated) | Protein | Translated DNA vs. protein |
| tblastn | Protein | DNA (translated) | Protein vs. translated DNA |
| tblastx | DNA (translated) | DNA (translated) | Translated DNA vs. translated DNA |

---

**7.5 BLAST Output and Databases**

BLAST output includes:

* **Score (bits)**: Normalized alignment score

* **E-value**: Expected number of matches by chance

* **% Identity**: Proportion of identical residues

* **Accession Number**: Unique identifier for matched sequence

Databases include:

* **Protein**: nr, refseq\_protein, swissprot, pdb

* **DNA**: nt, refseq\_rna, est, gss, HTGS

---

**7.6 E-value and Search Space**

**What is E-value?**

The **E-value** estimates the number of alignments with a given score expected by chance in a database of a certain size.

**Calculating E-value**

1. **Normalized Score (S')**: S′=λS−ln⁡Kln⁡2*S*′\=ln2*λS*−ln*K*​

2. **E-value**: E=KNe−λS*E*\=*KNe*−*λS* or using bits: E=N2S′*E*\=2*S*′*N*​

Where:

* **S** = raw score

* **λ, K** = statistical parameters from scoring matrix

* **N** = search space (query length × database size)

**Interpretation**

* **E \< 1e-4**: Strong evidence of homology

* **E \> 1e-4**: No conclusion; cannot infer non-homology

---

**7.7 Inferring Homology**

Homology implies shared ancestry. BLAST helps infer homology when:

* E-values are significantly low

* Scores are non-random and statistically significant

**Important**: Never infer non-homology from high E-values alone. Lack of evidence is not evidence of absence.

---

**7.8 Adjusting BLAST Parameters**

To refine results:

* **Too many hits**: Use smaller database, limit by organism, increase word size

* **Too few hits**: Lower word size, increase E-value cutoff, use PSI-BLAST

---

**Vocabulary**

| Term | Definition |
| :---- | :---- |
| **BLAST** | Basic Local Alignment Search Tool for comparing sequences |
| **E-value** | Expected number of chance matches in a database |
| **Homology** | Shared ancestry between sequences |
| **Ortholog** | Homologous genes in different species |
| **Paralog** | Homologous genes within the same species |
| **Word size** | Length of exact match used to initiate alignment |
| **Neighborhood words** | Words similar to the query used to improve sensitivity |
| **Search space** | Total number of possible alignments considered |
| **Substitution matrix** | Scores for aligning different residues (e.g., BLOSUM, PAM) |
| **Translated search** | BLAST search involving translation of DNA to protein |

