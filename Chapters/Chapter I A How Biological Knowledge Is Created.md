# **\*\*\*** This chapter started using Claude on November 30th, 2026, with the following prompt seed:

I'm writing a book about the intersection of Biology and Computing called Digital Biology. Write a chapter about the following:

Chapter I A: [How Biological Knowledge Is Created](https://docs.google.com/document/d/1fEHgEeEYdaNt7Nt4J27tOBCPYe0Cre1USovqb9S813I/edit?tab=t.0#bookmark=id.cnl9uxwn52ej)

1. observation  
2. measurement  
3. data  
4. evidence  
5. models  
6. predictions  
7. decisions

Please provide references.

Claude returned this message:

I've written the chapter as a doc, [Chapter I A: How Biological Knowledge Is Created](https://claude.ai/artifact/CPwMRDkMZMZJ5FUFsAQrBx). You can edit it directly or leave comments for me to revise.

* **Structure:** it has a section for each of your seven stages. Each one covers how the step works, what can go wrong at it, and what computing has changed.  
* **Running example:** one true story runs through all seven stages: the 2004 discovery of *EGFR* mutations in lung cancer. It starts with a few patients who responded to the drug gefitinib. It ends with genetic testing becoming standard care and with osimertinib, a newer drug built to overcome resistance.  
* **Ending:** the chapter closes with a diagram of the stages as a loop and a summary table.  
* **References:** there are about 60, in APA style and grouped by section. I gave them from memory, except the FDA's 2015 gefitinib approval, which I looked up. Please check the volume and page numbers before the book goes to print.  
* **Your Gemini draft:** I didn't reuse its "Chapter 3: What Is Biological Knowledge?" citation for Kampourakis & Uller's book, because I couldn't confirm that chapter title exists.

\*\*\*

# **Chapter I A: How Biological Knowledge Is Created**

*Digital Biology* · draft Nov 30, 2026 · @Bart

## **From a living thing to a choice**

Biological knowledge is made, not found. It is built step by step, through a chain that runs from something a person notices about living things to something a person decides to do. This chapter names seven links in that chain: **observation, measurement, data, evidence, models, predictions, and decisions**. Each link turns one kind of thing into another. A glimpse becomes a number. Numbers become a dataset. A dataset, tested against a question, becomes evidence. Evidence is compressed into a model, the model is asked about cases no one has seen yet, and its answers shape what a lab, a company, or a doctor does next.

None of these links is new. Antonie van Leeuwenhoek observed "animalcules" through his hand-ground lenses in the 1670s. Gregor Mendel counted peas and found ratios. John Snow mapped cholera deaths in 1854 and persuaded the parish to remove the handle of the Broad Street pump. What *is* new is that computing now runs through every link. Instruments observe without a human eye. Sensors measure millions of things at once. Data arrive faster than any person can read them. Statistics decide what counts as evidence. Models are written as code, predictions are made *in silico*, and decisions are increasingly made with software in the loop.

That is the subject of this book, and this chapter sets out the frame the rest of it uses. For each of the seven stages we ask three questions:

1. **What changes hands?** What goes into this stage, and what comes out?  
2. **What can go wrong?** Every link adds its own errors, and they travel down the chain.  
3. **What has computing changed?** Where has digital technology changed the scale, the speed, or the logic of the step?

The chain is easier to see in one story than in the abstract. So a single case runs through the chapter: the discovery that some lung cancers carry mutations in a gene called *EGFR*, and that those mutations predict whether a patient will respond to a targeted drug. It began, in the early 2000s, with doctors puzzled by a few patients who got remarkably better. It ended with a genetic test that is now standard care for lung cancer around the world. Each section picks up the story at its own stage.

One caution before we begin. Drawn as a line, the chain looks tidy and one-way. Real science loops back on itself, skips steps, and runs several links at once. The line is a teaching device. The chapter's last section returns to the loop that it really is.

## **1\. Observation: noticing what needs explaining**

Observation is the moment something in the living world stands out enough to need an explanation. Its output is not yet a number. It is a question: *why does that happen?*

For most of history, the instrument of observation was the trained human eye, sometimes helped by a lens. Robert Hooke's *Micrographia* (1665) showed readers the walls of cork and named the little boxes "cells." Leeuwenhoek's letters to the Royal Society described bacteria and sperm cells no one had seen before. Darwin's notebooks from the *Beagle* voyage are full of observations of finches, fossils, and barnacles. They were raw material for an explanation that came twenty years later (Darwin, 1859).

### **Observation is never neutral**

Philosophers of science have long pointed out that observation is "theory-laden": what we notice depends on what we already expect (Hanson, 1958; Kuhn, 1962). A pathologist sees a tumor where a novice sees a smear of pink and purple. Ian Hacking added a second point that matters even more for this book. Much of modern observation happens through instruments that *intervene* in nature: stains, dyes, probes, and engineered cells. We trust what a microscope shows partly because we can poke the specimen and watch it respond (Hacking, 1983).

Two lessons follow. First, every observation carries the assumptions of the observer and the instrument. Second, a surprise, an observation that does *not* fit what we expected, is the most valuable kind. In 1982, Robin Warren and Barry Marshall noticed curved bacteria in stomach biopsies from patients with gastritis and ulcers. The textbooks said bacteria could not live in stomach acid. Their observation, which first looked like contamination, eventually overturned the accepted view of what causes ulcers (Marshall & Warren, 1984).

### **What computing has changed**

Computing has changed observation in three ways.

* **Scale.** Automated microscopes image millions of cells a day. Sequencers read billions of DNA fragments in one run. Wearable devices record heart rhythms around the clock in millions of people. No human could look at all of it.  
* **Who notices.** Observation used to mean a person noticing. Increasingly, software notices first. Algorithms flag unusual cells in an image, odd clusters in a single-cell dataset, or unexpected trends in hospital records, and a human then decides whether the flag is interesting.  
* **Hypothesis-free observation.** Large projects such as the Human Genome Project (Lander et al., 2001\) and the Human Cell Atlas (Regev et al., 2017\) observe *everything* in a system, without a specific question in mind. The question comes later, when someone explores the catalogue. Some have called this a new, data-intensive way of doing science (Hey, Tansley, & Tolle, 2009), while others argue that it still rests on many choices about what to collect and how (Leonelli, 2016).

The risk of machine observation mirrors its strength. An algorithm trained to see patterns will find them, including patterns that come from the instrument, the hospital, or the day of the week rather than the biology. Noticing is cheap now. Noticing the right thing is still hard.

### **The case: a few remarkable patients**

In 2002 and 2003, two large trials (IDEAL 1 and IDEAL 2\) tested a new drug, gefitinib, in patients with advanced non-small-cell lung cancer whose disease had come back after chemotherapy. Gefitinib blocks the enzyme activity of the epidermal growth factor receptor, a protein encoded by the *EGFR* gene. Most patients did not respond. But a minority, roughly 10 to 20 percent, had tumors that shrank dramatically, sometimes for many months (Fukuoka et al., 2003; Kris et al., 2003). Clinicians noticed that these responders were more often women, people who had never smoked, people of East Asian origin, and people with a type of tumor called adenocarcinoma.

That was the observation. It was not yet an explanation, and it was easy to dismiss as noise. It raised a sharp question: *what is different about the tumors that respond?*

## **2\. Measurement: turning life into numbers**

Measurement assigns a value, on an agreed scale, to some property of a living system. It turns "this tumor shrank" into "this tumor's longest diameter fell from 42 mm to 18 mm in eight weeks." Without measurement, observations cannot be compared, combined, or tested.

### **Measuring by proxy**

Biologists rarely measure what they care about directly. They measure a **proxy**: a physical signal that stands in for a hidden biological quantity.

* To measure how active a gene is, we usually count copies of its RNA, not the protein the gene makes. The count itself often comes from light given off by fluorescent dyes, or from sequencing reads.  
* To measure brain activity with functional MRI, we measure changes in blood oxygen, which follow nerve activity with a delay of seconds.  
* To measure how well a cancer drug works, trials often measure tumor size on a scan, because waiting to measure survival takes years.

Every proxy rests on an assumption that links it to the real quantity. When that link is weak, the measurement can be precise and still mislead. Medicine has learned this painfully with "surrogate endpoints": drugs that improved a lab value without helping patients live longer or better (Fleming & DeMets, 1996).

### **Accuracy, precision, and variation**

The science of measurement, metrology, draws a few distinctions that every digital biologist needs (JCGM, 2012):

* **Accuracy** is how close a measurement is to the true value.  
* **Precision** is how close repeated measurements are to each other. A scale that always reads 2 kg too heavy is precise but not accurate.  
* **Uncertainty** is an honest statement of the range in which the true value probably lies. A measurement without an uncertainty is only half reported.

Biology adds a complication physics mostly avoids. Two genetically identical cells side by side in the same dish can differ widely in how much of a protein they make, because the chemistry inside a cell is partly random (Elowitz et al., 2002). So biologists must separate **biological variation**, real differences between cells, animals, or people, from **technical variation**, differences created by the instrument, the reagent batch, or the person running the experiment. Good experiments measure both. They include biological replicates (different samples) and technical replicates (the same sample measured again). Professional guidelines such as MIQE for quantitative PCR exist largely to make these choices visible to readers (Bustin et al., 2009).

### **What computing has changed**

Modern instruments are, in effect, converters from chemistry to digital signals. A DNA sequencer turns flashes of fluorescent light, or changes in electric current through a tiny pore, into strings of the letters A, C, G, and T. A mass spectrometer turns the flight times of charged molecules into lists of masses. A microscope's camera turns light into a grid of pixel values.

This matters in two ways. First, the price of measurement has fallen dramatically. Reading a human genome cost on the order of hundreds of millions of dollars in the first draft of 2001, and costs well under a thousand dollars today (Shendure et al., 2017). When a measurement becomes that cheap, scientists stop asking "can we afford to measure this?" and start asking "what should we do with all of it?"

Second, a great deal of software sits *inside* the measurement. Turning light signals into DNA letters ("base calling") is itself done by statistical and machine-learning models. Each letter comes with a quality score, a computed estimate of the chance that the letter is wrong. The modern biologist does not just read a measurement off a dial. They inherit a value that has already passed through layers of code, often written by someone else, with assumptions built in.

### **The case: reading the gene**

In early 2004, two teams in Boston took the obvious next step. If something in the responding tumors was different, a likely place to look was the drug's target. They sequenced the parts of the *EGFR* gene that code for its enzyme (kinase) region, in tumor samples from patients who had and had not responded to gefitinib (Lynch et al., 2004; Paez et al., 2004). A third team, in New York, did similar work with gefitinib and a related drug, erlotinib (Pao et al., 2004).

This was a deliberate act of measurement. It turned a clinical impression ("some patients respond") into a precise question with a measurable answer: does this patient's tumor carry a change in this stretch of DNA, and exactly which change?

## **3\. Data: recording, organizing, and sharing**

A measurement becomes **data** when it is recorded in a form that can be stored, moved, and used by someone else, including your future self. Data are the first product of the chain that can travel. A tumor stays in one hospital; a file of its DNA sequence can go anywhere in seconds.

### **Data are made, not given**

The word *data* comes from the Latin for "things given," but the philosopher Sabina Leonelli argues that this is misleading. In her account, data are whatever has been collected, stored, and circulated *so that it can serve as evidence* for some claim, now or later. The same numbers may become evidence for very different questions in different hands (Leonelli, 2016). That shapes how data must be handled. A dataset can travel to a new question only if it carries enough description with it. Who measured what, from which samples, with which instrument and settings? That description is called **metadata**, and in practice it is often worth as much as the data themselves.

Biology has a long history of building shared collections. Margaret Dayhoff's *Atlas of Protein Sequence and Structure* (1965) gathered every known protein sequence into a single printed book. The Protein Data Bank opened in 1971, and GenBank in 1982\. The historian Bruno Strasser shows that these were not just technical projects. They carried on the old tradition of the natural history museum, with all its debates about who collects, who gets credit, and who has access (Strasser, 2019).

### **The flood**

Today, biology produces data on a scale that rivals astronomy and particle physics. One widely cited estimate projected that genomics alone could need between 2 and 40 exabytes of storage a year by 2025 (Stephens et al., 2015). A single human genome, sequenced to the usual depth, produces on the order of a hundred gigabytes of raw reads. Imaging, single-cell studies, and electronic health records add their own floods.

Volume is the easy problem. The hard ones are these:

* **Heterogeneity.** A study of one disease may combine DNA sequences, microscope images, lab values, doctors' notes, and survey answers, each in its own format and vocabulary.  
* **Batch effects.** Samples processed on different days, by different people, or with different reagent lots differ in systematic ways that have nothing to do with biology. In large genomic studies, these technical patterns can be stronger than the biological signal, and can create findings that are pure artifact (Leek et al., 2010).  
* **Missing and messy values.** Some measurements fail; some patients skip a visit; some fields are filled in wrongly.  
* **Privacy and consent.** Human biological data, especially genomes, can identify people and their relatives. That limits how freely data can move, and rightly so.

### **What computing has changed**

Computing turned data from a by-product into a central product of biology. Three practices now define good data work.

1. **Standard formats.** Common file formats (FASTA and FASTQ for sequences, PDB and mmCIF for structures, VCF for genetic variants) let software from anywhere read data from anywhere.  
2. **Processing pipelines.** Raw data pass through chains of programs that clean, align, normalize, and summarize them. Every step is a choice, and different reasonable choices can change the answer. Pipelines written as code, with recorded versions, make those choices visible and repeatable.  
3. **FAIR principles.** The FAIR guidelines ask that data be **F**indable, **A**ccessible, **I**nteroperable, and **R**eusable, by machines as well as by people (Wilkinson et al., 2016). They have become a common expectation of funders and journals.

It is worth stressing what data are not. A table of 20,000 gene activity values for 500 tumors is not yet knowledge. It is a store of potential answers waiting for a question.

### **The case: a small table with a big signal**

The *EGFR* sequencing studies of 2004 produced, by modern standards, tiny datasets: sequence traces from a few dozen tumors. Each trace was read by software and checked by eye, and every change from the reference sequence was recorded together with the patient's response to the drug. Two kinds of mutations stood out. One was a small deletion in a part of the gene called exon 19\. The other was a single-letter change in exon 21, now known as L858R (Lynch et al., 2004; Paez et al., 2004).

Once published, those mutations entered public catalogues such as COSMIC, the Catalogue of Somatic Mutations in Cancer (Tate et al., 2019). There, they joined data from thousands of later tumors around the world. That is the quiet power of data done well: a finding from a handful of patients becomes a reference point that every later study can check itself against.

## **4\. Evidence: data that has survived a test**

Data become **evidence** only in relation to a claim. The same table of numbers can support one hypothesis, undercut another, and say nothing about a third. Evidence is what we get when data are weighed against a specific question, and the answer survives honest attempts to explain it away.

Suppose a gene is twice as active in tumors as in normal tissue. Is that evidence that the gene drives cancer? Not yet. The difference could be chance. It could be a batch effect, because tumors and normal samples were processed on different days. It could be a consequence of the cancer rather than a cause. Or the gene could simply sit next to another gene that matters. Turning data into evidence means ruling out these rivals one by one.

### **The tools of the test**

**Falsification and controls.** Karl Popper argued that a scientific claim must be able to fail a test (Popper, 1959). In biology, this idea lives in the **control**: the comparison group that shows what would have happened without the cause we suspect. Ronald Fisher added **randomization**. Assigning treatments by chance, rather than by choice, breaks hidden links between the treatment and everything else (Fisher, 1935). The randomized controlled trial remains the strongest single design for evidence about whether a treatment works.

**Statistics.** Statistical tests ask how surprising the data would be if there were no real effect. The famous *p*\-value is one such measure. It is also widely misread. A *p*\-value is not the probability that a hypothesis is true, and "*p* \< 0.05" is not a line between true and false. The American Statistical Association felt it necessary to say so in a formal statement (Wasserstein & Lazar, 2016). Good practice reports the **effect size**, meaning how big the difference is, and its **uncertainty**, alongside any test. A tiny effect can be "significant" in a huge dataset and still not matter to anyone.

**Many questions at once.** Digital biology creates a special trap. A study that tests 20,000 genes at a 5 percent threshold will find about 1,000 "significant" genes by chance alone. Methods that control the **false discovery rate** were developed for exactly this situation and are now routine in genomics (Benjamini & Hochberg, 1995).

**Causation.** Most large biological datasets are observational: we watch, but do not intervene. Telling cause from correlation in such data is hard. In 1965, Austin Bradford Hill listed considerations for judging whether an association is likely to be causal: strength, consistency, specificity, timing, a dose-response relationship, plausibility, coherence, experiment, and analogy (Hill, 1965). Modern causal inference has added formal tools on top, from diagrams of assumed causes to methods that treat genetic variants as natural experiments (Pearl & Mackenzie, 2018).

### **Reproducibility: the final filter**

A single result, however clean, is weak evidence. Strong evidence is a pattern that appears again in independent samples, labs, and methods. That filter fails more often than biology would like. When scientists at the biotech firm Amgen tried to confirm 53 "landmark" preclinical cancer studies, they succeeded in only 6 (Begley & Ellis, 2012). In a survey of more than 1,500 researchers, over 70 percent said they had tried and failed to reproduce another scientist's experiment (Baker, 2016). John Ioannidis argued that, under common conditions of small studies, small effects, and flexible analysis, most published findings in some fields are likely to be false (Ioannidis, 2005).

Computing is part of the problem and part of the cure. Flexible software makes it easy to try many analyses and report the one that "worked." But the same tools also make it possible to share code and data, re-run whole analyses, and check results against independent public datasets. A useful short definition: **evidence is data that has survived skepticism**.

### **The case: eight of nine**

The 2004 *EGFR* papers made a striking claim with modest numbers, and they were careful about it. In one study, mutations in the *EGFR* kinase region were found in tumors from eight of nine patients who responded to gefitinib, and in none of seven who did not (Lynch et al., 2004). The second study found a similar split (Paez et al., 2004). The third tied the mutations to never-smokers and to response to both gefitinib and erlotinib (Pao et al., 2004).

The numbers alone were small. What made them evidence was that several independent lines pointed the same way:

* **Consistency.** Three teams, working separately, found the same mutations linked to the same response.  
* **Coherence.** The mutations sat exactly where the drug binds, in the enzyme region of its target.  
* **Experiment.** In cell experiments, the mutant receptors behaved differently from normal ones and were more sensitive to the drug.  
* **Fit with the earlier observation.** Mutations were more common in exactly the groups clinicians had noticed: never-smokers, women, East Asian patients, and adenocarcinomas.

That combination, an association plus a mechanism plus a test in the lab plus an echo of the original clinical hunch, is what moved the finding from "interesting" to "credible."

## **5\. Models: compressing evidence into a working explanation**

A **model** is a simplified representation of how some part of the living world works. It gathers many pieces of evidence into one compact structure that can be reasoned with, tested, and handed on. The statistician George Box put the central truth bluntly: all models are wrong, in the sense that every model leaves things out, and the useful question is whether a model is wrong in ways that matter for the job at hand (Box, 1976).

### **Many kinds of models**

Biologists use the word "model" for very different things. It helps to keep them apart.

* **Conceptual models** are pictures or stories of how something works. The double helix is the classic case. James Watson and Francis Crick built it from physical reasoning and from X-ray data, notably Rosalind Franklin and Raymond Gosling's "Photo 51" (Watson & Crick, 1953; Franklin & Gosling, 1953). The model immediately suggested how DNA might copy itself.  
* **Model organisms** such as yeast, fruit flies, worms, zebrafish, and mice stand in for harder-to-study species, including us.  
* **Mechanistic mathematical models** describe a system with equations based on physics and chemistry. Alan Hodgkin and Andrew Huxley's 1952 equations for the nerve impulse, built from careful measurements in squid nerve cells, predicted the shape and speed of the impulse. They remain a model of what this kind of modeling can do (Hodgkin & Huxley, 1952). Today's descendants include simulations of molecules moving, of cell signaling networks, and of whole organs.  
* **Statistical and machine-learning models** learn patterns directly from data, without being told the underlying mechanism. They range from a simple regression line to deep neural networks with billions of adjustable values.

### **Two cultures**

The last two kinds reflect what Leo Breiman called the "two cultures" of modeling (Breiman, 2001). One culture writes down a model of how the data were generated and asks what its parameters mean. The other treats the system as a black box and asks only how well the model predicts. Galit Shmueli made a related point: a model built to *explain* and a model built to *predict* are judged by different standards and may look quite different (Shmueli, 2010).

Digital biology now lives in both cultures at once. The clearest example is protein structure. For fifty years, scientists tried to predict the three-dimensional shape of a protein from its sequence of amino acids. A community competition called CASP, run every two years since 1994, measured progress by asking groups to predict structures not yet made public (Moult et al., 1995). In 2020, a deep-learning system, AlphaFold 2, produced predictions that often rivaled experimental accuracy (Jumper et al., 2021). Its later versions extend the approach to complexes of proteins with DNA, RNA, and small molecules (Abramson et al., 2024). AlphaFold does not simulate the physics of folding. It learned the patterns from the structures that experimentalists had deposited in the Protein Data Bank over half a century, which is a reminder that the data stage feeds the model stage.

### **What a good model gives you**

A good model does four things. It **compresses**: many observations become a few rules. It **explains**: it says *why*, not just *what*. It **connects**: it links findings from different levels, such as genes, proteins, cells, and patients. And it **exposes itself to failure**: it says something specific enough to be wrong.

Computing has made models far more ambitious, but it has also opened a gap between prediction and understanding. A neural network may predict well while its reasoning stays hidden. Some argue that in high-stakes settings we should prefer models whose logic can be read directly (Rudin, 2019). Others argue that a well-tested black box is a useful scientific instrument in its own right, much like a microscope whose optics most users never examine. Yuri Lazebnik's essay asking whether a biologist could fix a radio is a reminder that, either way, a pile of parts lists is not yet a model of how the parts work together (Lazebnik, 2002). Systems biology grew in large part out of that complaint (Kitano, 2002).

### **The case: an addicted tumor**

By the mid-2000s, the *EGFR* evidence had been shaped into a clear model at two levels.

At the level of the molecule, structural studies showed how the common mutations change the receptor's shape. They tip the enzyme toward its "on" state, so it signals without the growth factor that normally switches it on. The same shape changes help explain why the mutant receptors bind the drugs so well (Yun et al., 2007).

At the level of the cell, the findings fitted an idea called **oncogene addiction**: some cancers come to depend so heavily on a single overactive gene that blocking it causes the tumor to collapse, while normal cells, which do not depend on it, are spared (Weinstein, 2002).

Together, these gave a model with a simple and testable shape: *a tumor whose growth is driven by a mutant, constantly active EGFR depends on that signal, and blocking it will shrink the tumor.* The model was wrong in places, as Box would expect. It said nothing yet about how tumors would escape the drug. But it was specific enough to make predictions.

## **6\. Predictions: asking the model about the unseen**

A **prediction** is a claim a model makes about something that has not yet been observed: a new patient, a new molecule, a mutation no one has tested, an experiment not yet run. Prediction is where a model earns its keep. Explaining the data you built the model from is easy, since any flexible enough model can do it. Predicting data the model has never seen is the real test.

### **Honest prediction**

Three habits separate honest prediction from self-deception.

* **Keep the test data apart.** A model must be judged on data that played no part in building it. In machine learning, a common failure is **data leakage**, where information from the test set slips into training, for example because the same patient appears in both. A review of machine-learning-based science found leakage behind inflated results in hundreds of papers across many fields (Kapoor & Narayanan, 2023).  
* **Predict before you look.** The strongest test is a *prospective* one, where the prediction is written down before the outcome is known. CASP is built on this principle: predictors never see the answers until after they submit (Moult et al., 1995). Clinical trials that register their main outcome in advance follow the same logic.  
* **Say how sure you are.** A useful prediction comes with a measure of confidence, and that measure should be **calibrated**: when the model says 80 percent, it should be right about 80 percent of the time. AlphaFold, for example, gives a confidence score for each part of every structure it predicts, and users are taught to trust low-confidence regions less (Jumper et al., 2021).

### **What computing has changed**

Computing has made prediction cheap, and this has changed how biology is done. An experiment run in a computer, *in silico*, can explore far more possibilities than a lab can.

* **Molecules.** Virtual screening can score millions or billions of possible drug molecules against a protein target before any is made, so that only a few hundred need to be tested in the lab.  
* **Variants.** Each person carries thousands of rare genetic variants, most never seen before in a clinic. AlphaMissense, a model built on AlphaFold-style methods, predicted whether each of 71 million possible single-letter protein changes in human proteins is likely to be harmful (Cheng et al., 2023). Predictions like these are not diagnoses. They are a ranked list of what is worth a closer look.  
* **Systems.** Mechanistic models of cells, organs, and diseases let researchers ask "what if?" questions: what if we block two pathways at once, or change the dose schedule? The vision of a patient-specific "digital twin" extends this idea to individual people, though it remains mostly a research goal.

The main role of prediction in modern biology is to narrow the search. It turns a nearly endless space of possible experiments into a short list of good bets. That makes the next stage, deciding what to do, both easier and more consequential.

### **The case: two predictions put to the test**

The *EGFR* model made two predictions that mattered.

The first was direct. If mutant tumors depend on EGFR signaling, then patients whose tumors carry the mutations should do better on an EGFR-blocking drug than on standard chemotherapy, and patients without the mutations should not. This was put to the test in the IPASS trial in East Asia, which compared gefitinib with chemotherapy as first treatment in clinically selected patients. A planned analysis looked separately at patients whose tumors could be tested for the mutations. Among patients with *EGFR* mutations, gefitinib roughly halved the risk of the cancer progressing at a given time. Among patients without them, gefitinib did much *worse* than chemotherapy (Mok et al., 2009). The model had predicted both halves of that result. The second half was as important as the first: the drug's benefit belonged to a genetically defined group, and giving it to everyone would harm many patients.

The second prediction came from asking how tumors would escape. A tumor addicted to a mutant receptor could survive the drug by acquiring a second change in the same receptor that blocks the drug from binding. Within a year of the first papers, teams found exactly such a mutation, called T790M, in tumors that had stopped responding (Kobayashi et al., 2005; Pao et al., 2005). That finding set up a new design problem: a drug that would block the receptor even with T790M present. Structure-guided chemistry produced one, osimertinib (Cross et al., 2014).

## **7\. Decisions: acting on what we know**

A **decision** is the point where knowledge changes what someone does: which experiment to run next, which molecule to advance, which treatment to give, which policy to adopt. Knowledge that never touches a decision may still be beautiful, but it has not yet done anything in the world.

### **Deciding under uncertainty**

Decisions are never made with complete knowledge. Every prediction comes with uncertainty, and every choice has costs and benefits that the science alone cannot weigh. A model may say a drug has a 30 percent chance of working in a given patient. Whether to give it depends on the alternatives, the side effects, the cost, and above all what the patient wants. Evidence-based medicine was defined from the start as combining the best research evidence with clinical expertise and the patient's own values (Sackett et al., 1996). The same logic applies outside medicine. Evidence tells you the odds. Values tell you which bets are worth taking.

Decisions also have very different stakes at different points in the chain.

* **At the bench**, a decision about which experiment to run next is cheap and easy to reverse.  
* **In drug development**, a decision to move a molecule into human trials commits years and very large sums of money. Estimates of the average cost to bring one new drug to market range from about one to more than two billion dollars, counting failures along the way (DiMasi, Grabowski, & Hansen, 2016; Wouters, McKee, & Luyten, 2020). Roughly nine in ten drugs that enter clinical trials never reach approval (Wong, Siah, & Lo, 2019).  
* **In the clinic**, a decision about one patient can be life-changing, and is made with whatever evidence exists that day.  
* **In regulation and public health**, decisions apply to millions of people at once.

### **What computing has changed**

Software now sits close to many of these decisions. Three developments stand out.

**Closing the loop in the lab.** In 2004, a team led by Ross King described a "robot scientist" that proposed hypotheses about yeast genes, chose experiments to test them, ran the experiments with lab robots, and interpreted the results, with little human input (King et al., 2004; King et al., 2009). Self-driving labs now apply the same idea to chemistry and materials science (Burger et al., 2020). Here, the decision about the next experiment is made by an algorithm, and the cycle from hypothesis to result can shrink from months to hours.

**Decision support in the clinic.** Genomic tests, risk scores, and image-reading algorithms increasingly feed into clinical choices (Topol, 2019). Professional rules govern how such inputs are weighed. For example, guidelines for deciding whether a genetic variant causes disease treat computer predictions as one line of evidence among many, never as enough on their own (Richards et al., 2015).

**Who the knowledge serves.** A decision is only as fair as the data behind it. A 2016 analysis found that around four in five participants in genome-wide association studies were of European descent (Popejoy & Fullerton, 2016). Models built on such data can predict less well, and so support worse decisions, for everyone else. When computing moves knowledge into decisions at scale, it also moves its blind spots.

### **The case: from a finding to standard care**

The *EGFR* story shows how a chain of evidence turns into decisions at every level.

* **Guidelines.** In 2013, pathology and lung cancer societies jointly recommended that patients with advanced lung adenocarcinoma be tested for *EGFR* mutations to guide treatment (Lindeman et al., 2013).  
* **Regulation.** In 2015, the U.S. Food and Drug Administration approved gefitinib as a first treatment for patients whose tumors carry the exon 19 deletion or L858R mutation, together with a test to detect them: a drug and its diagnostic, approved as a pair (Kazandjian et al., 2016). Gefitinib had first been approved in 2003 for patients in general, on the strength of a modest response rate, and its use was later restricted. The return twelve years later, now limited to a genetically defined group, is the chain of knowledge made visible.  
* **The clinic.** For a patient with newly diagnosed advanced lung adenocarcinoma, tumor DNA is now routinely tested, often with sequencing panels that check many genes at once, before treatment is chosen.  
* **The next round.** The resistance mutation T790M, predicted and then found, led to osimertinib. A later trial found it outperformed the earlier drugs as a first treatment (Soria et al., 2018), and decisions shifted again.

A puzzle noticed in a few patients in 2003 had, within about a decade, changed what is done for hundreds of thousands of people a year.

## **Closing the loop**

The seven stages are not a line but a loop. Every decision is also an intervention in a living system, and living systems respond. A drug given to a patient produces new observations: a tumor that shrinks, a side effect, a tumor that comes back. A gene edited in a cell produces a new phenotype to measure. Those observations start the chain again. The *EGFR* story went around the loop at least twice. A response led to a gene, a gene to a drug decision, and the drug decision to resistance. Resistance, observed and measured in its turn, led to a new model, a new drug, and new decisions.

![Figure I A.1 · the seven stages as a loop][image1]

Figure I A.1 · the seven stages as a loop

Read the top row left to right and the bottom row right to left. The highlighted arrow is the step a straight line hides: the living system's response to a decision becomes the next round's observation.

The table below gathers the chapter's main points stage by stage.

| Stage | What goes in | What comes out | Typical way it goes wrong | What computing changed |
| :---- | :---- | :---- | :---- | :---- |
| Observation | The living world | A question | Seeing what we expect; mistaking instrument artifacts for biology | Automated imaging and sensing at vast scale; software that flags patterns first |
| Measurement | A question and a system | Values on a scale | Weak proxies; technical noise confused with biological variation | Cheap, high-throughput instruments with software built into the measurement |
| Data | Values | Stored, described, shareable records | Missing metadata; batch effects; privacy breaches | Standard formats, code pipelines, FAIR sharing, global databases |
| Evidence | Data plus a claim | Support for or against the claim | Misread *p*\-values; many tests at once; confounding; failure to replicate | Statistics at scale, false-discovery control, reanalysis of shared data |
| Models | Evidence | A compact explanation | Overfitting; leaving out what matters; mistaking prediction for understanding | Simulation and machine learning, from mechanistic equations to AlphaFold |
| Predictions | A model and a new case | A claim about the unseen, with confidence | Data leakage; overconfidence; testing only on familiar cases | *In silico* screening of molecules, variants, and "what if" scenarios |
| Decisions | Predictions and values | An action in the world | Ignoring uncertainty or values; biased data leading to unfair choices | Self-driving labs, clinical decision support, decisions at population scale |

### **Why the loop matters for digital biology**

Computing speeds up every stage, but its deepest effect is on the loop as a whole. When observation, measurement, analysis, modeling, and prediction all happen in software, the time to go once around the loop shrinks. In some settings it has gone from years to weeks, and in automated labs to hours. Biology begins to look less like a purely descriptive science and more like an engineering discipline, one that designs, builds, tests, and learns in rapid cycles.

That speed brings a responsibility. Errors also travel around the loop faster. A batch effect mistaken for biology can become a model, the model a confident prediction, and the prediction a decision that affects real patients, all before anyone has gone back to check the original measurement. The habits this chapter has described are the brakes that keep a faster loop safe: careful observation, honest uncertainty, well-described data, skeptical tests, models that can fail, predictions made before the answer is known, and decisions that respect both evidence and values.

The rest of this book follows the loop into particular corners of digital biology, from sequencing and structural biology to systems models, clinical genomics, and automated discovery. In each one, it is worth asking the questions with which this chapter began: what changes hands at each stage, what can go wrong, and what has computing changed?

## **References**

References use APA style and are grouped by the stage where they are first cited. Works cited in more than one section appear once, under the first.

### **Opening and observation**

* Darwin, C. (1859). *On the origin of species by means of natural selection*. John Murray.  
* Fukuoka, M., Yano, S., Giaccone, G., et al. (2003). Multi-institutional randomized phase II trial of gefitinib for previously treated patients with advanced non-small-cell lung cancer. *Journal of Clinical Oncology, 21*(12), 2237–2246.  
* Hacking, I. (1983). *Representing and intervening: Introductory topics in the philosophy of natural science*. Cambridge University Press.  
* Hanson, N. R. (1958). *Patterns of discovery*. Cambridge University Press.  
* Hey, T., Tansley, S., & Tolle, K. (Eds.). (2009). *The fourth paradigm: Data-intensive scientific discovery*. Microsoft Research.  
* Hooke, R. (1665). *Micrographia*. The Royal Society.  
* Kris, M. G., Natale, R. B., Herbst, R. S., et al. (2003). Efficacy of gefitinib, an inhibitor of the epidermal growth factor receptor tyrosine kinase, in symptomatic patients with non-small cell lung cancer: A randomized trial. *JAMA, 290*(16), 2149–2158.  
* Kuhn, T. S. (1962). *The structure of scientific revolutions*. University of Chicago Press.  
* Lander, E. S., Linton, L. M., Birren, B., et al. (2001). Initial sequencing and analysis of the human genome. *Nature, 409*(6822), 860–921.  
* Leeuwenhoek, A. van. (1677). Observations concerning little animals observed in rain-, well-, sea- and snow-water. *Philosophical Transactions of the Royal Society, 12*, 821–831.  
* Marshall, B. J., & Warren, J. R. (1984). Unidentified curved bacilli in the stomach of patients with gastritis and peptic ulceration. *The Lancet, 323*(8390), 1311–1315.  
* Mendel, G. (1866). Versuche über Pflanzen-Hybriden. *Verhandlungen des naturforschenden Vereines in Brünn, 4*, 3–47.  
* Regev, A., Teichmann, S. A., Lander, E. S., et al. (2017). The Human Cell Atlas. *eLife, 6*, e27041.  
* Snow, J. (1855). *On the mode of communication of cholera* (2nd ed.). John Churchill.

### **Measurement**

* Bustin, S. A., Benes, V., Garson, J. A., et al. (2009). The MIQE guidelines: Minimum information for publication of quantitative real-time PCR experiments. *Clinical Chemistry, 55*(4), 611–622.  
* Elowitz, M. B., Levine, A. J., Siggia, E. D., & Swain, P. S. (2002). Stochastic gene expression in a single cell. *Science, 297*(5584), 1183–1186.  
* Fleming, T. R., & DeMets, D. L. (1996). Surrogate end points in clinical trials: Are we being misled? *Annals of Internal Medicine, 125*(7), 605–613.  
* Joint Committee for Guides in Metrology (JCGM). (2012). *International vocabulary of metrology: Basic and general concepts and associated terms (VIM)* (3rd ed., JCGM 200:2012). BIPM.  
* Lynch, T. J., Bell, D. W., Sordella, R., et al. (2004). Activating mutations in the epidermal growth factor receptor underlying responsiveness of non-small-cell lung cancer to gefitinib. *New England Journal of Medicine, 350*(21), 2129–2139.  
* Paez, J. G., Jänne, P. A., Lee, J. C., et al. (2004). EGFR mutations in lung cancer: Correlation with clinical response to gefitinib therapy. *Science, 304*(5676), 1497–1500.  
* Pao, W., Miller, V., Zakowski, M., et al. (2004). EGF receptor gene mutations are common in lung cancers from "never smokers" and are associated with sensitivity of tumors to gefitinib and erlotinib. *Proceedings of the National Academy of Sciences, 101*(36), 13306–13311.  
* Shendure, J., Balasubramanian, S., Church, G. M., et al. (2017). DNA sequencing at 40: Past, present and future. *Nature, 550*(7676), 345–353.

### **Data**

* Dayhoff, M. O. (1965). *Atlas of protein sequence and structure*. National Biomedical Research Foundation.  
* Leek, J. T., Scharpf, R. B., Bravo, H. C., et al. (2010). Tackling the widespread and critical impact of batch effects in high-throughput data. *Nature Reviews Genetics, 11*(10), 733–739.  
* Leonelli, S. (2016). *Data-centric biology: A philosophical study*. University of Chicago Press.  
* Stephens, Z. D., Lee, S. Y., Faghri, F., et al. (2015). Big data: Astronomical or genomical? *PLOS Biology, 13*(7), e1002195.  
* Strasser, B. J. (2019). *Collecting experiments: Making big data biology*. University of Chicago Press.  
* Tate, J. G., Bamford, S., Jubb, H. C., et al. (2019). COSMIC: The Catalogue of Somatic Mutations in Cancer. *Nucleic Acids Research, 47*(D1), D941–D947.  
* Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., et al. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, 160018\.

### **Evidence**

* Baker, M. (2016). 1,500 scientists lift the lid on reproducibility. *Nature, 533*(7604), 452–454.  
* Begley, C. G., & Ellis, L. M. (2012). Raise standards for preclinical cancer research. *Nature, 483*(7391), 531–533.  
* Benjamini, Y., & Hochberg, Y. (1995). Controlling the false discovery rate: A practical and powerful approach to multiple testing. *Journal of the Royal Statistical Society: Series B, 57*(1), 289–300.  
* Fisher, R. A. (1935). *The design of experiments*. Oliver & Boyd.  
* Hill, A. B. (1965). The environment and disease: Association or causation? *Proceedings of the Royal Society of Medicine, 58*(5), 295–300.  
* Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLOS Medicine, 2*(8), e124.  
* Pearl, J., & Mackenzie, D. (2018). *The book of why: The new science of cause and effect*. Basic Books.  
* Popper, K. (1959). *The logic of scientific discovery*. Hutchinson.  
* Wasserstein, R. L., & Lazar, N. A. (2016). The ASA statement on p-values: Context, process, and purpose. *The American Statistician, 70*(2), 129–133.

### **Models**

* Abramson, J., Adler, J., Dunger, J., et al. (2024). Accurate structure prediction of biomolecular interactions with AlphaFold 3\. *Nature, 630*(8016), 493–500.  
* Box, G. E. P. (1976). Science and statistics. *Journal of the American Statistical Association, 71*(356), 791–799.  
* Breiman, L. (2001). Statistical modeling: The two cultures. *Statistical Science, 16*(3), 199–231.  
* Franklin, R. E., & Gosling, R. G. (1953). Molecular configuration in sodium thymonucleate. *Nature, 171*(4356), 740–741.  
* Hodgkin, A. L., & Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. *The Journal of Physiology, 117*(4), 500–544.  
* Jumper, J., Evans, R., Pritzel, A., et al. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature, 596*(7873), 583–589.  
* Kitano, H. (2002). Systems biology: A brief overview. *Science, 295*(5560), 1662–1664.  
* Lazebnik, Y. (2002). Can a biologist fix a radio? Or, what I learned while studying apoptosis. *Cancer Cell, 2*(3), 179–182.  
* Moult, J., Pedersen, J. T., Judson, R., & Fidelis, K. (1995). A large-scale experiment to assess protein structure prediction methods. *Proteins, 23*(3), ii–v.  
* Rudin, C. (2019). Stop explaining black box machine learning models for high stakes decisions and use interpretable models instead. *Nature Machine Intelligence, 1*(5), 206–215.  
* Shmueli, G. (2010). To explain or to predict? *Statistical Science, 25*(3), 289–310.  
* Watson, J. D., & Crick, F. H. C. (1953). Molecular structure of nucleic acids: A structure for deoxyribose nucleic acid. *Nature, 171*(4356), 737–738.  
* Weinstein, I. B. (2002). Addiction to oncogenes: The Achilles heal of cancer. *Science, 297*(5578), 63–64.  
* Yun, C.-H., Boggon, T. J., Li, Y., et al. (2007). Structures of lung cancer-derived EGFR mutants and inhibitor complexes: Mechanism of activation and insights into differential inhibitor sensitivity. *Cancer Cell, 11*(3), 217–227.

### **Predictions**

* Cheng, J., Novati, G., Pan, J., et al. (2023). Accurate proteome-wide missense variant effect prediction with AlphaMissense. *Science, 381*(6664), eadg7492.  
* Cross, D. A. E., Ashton, S. E., Ghiorghiu, S., et al. (2014). AZD9291, an irreversible EGFR TKI, overcomes T790M-mediated resistance to EGFR inhibitors in lung cancer. *Cancer Discovery, 4*(9), 1046–1061.  
* Kapoor, S., & Narayanan, A. (2023). Leakage and the reproducibility crisis in machine-learning-based science. *Patterns, 4*(9), 100804\.  
* Kobayashi, S., Boggon, T. J., Dayaram, T., et al. (2005). EGFR mutation and resistance of non-small-cell lung cancer to gefitinib. *New England Journal of Medicine, 352*(8), 786–792.  
* Mok, T. S., Wu, Y.-L., Thongprasert, S., et al. (2009). Gefitinib or carboplatin–paclitaxel in pulmonary adenocarcinoma. *New England Journal of Medicine, 361*(10), 947–957.  
* Pao, W., Miller, V. A., Politi, K. A., et al. (2005). Acquired resistance of lung adenocarcinomas to gefitinib or erlotinib is associated with a second mutation in the EGFR kinase domain. *PLOS Medicine, 2*(3), e73.

### **Decisions**

* Burger, B., Maffettone, P. M., Gusev, V. V., et al. (2020). A mobile robotic chemist. *Nature, 583*(7815), 237–241.  
* DiMasi, J. A., Grabowski, H. G., & Hansen, R. W. (2016). Innovation in the pharmaceutical industry: New estimates of R\&D costs. *Journal of Health Economics, 47*, 20–33.  
* Kazandjian, D., Blumenthal, G. M., Yuan, W., et al. (2016). FDA approval of gefitinib for the treatment of patients with metastatic EGFR mutation-positive non-small cell lung cancer. *Clinical Cancer Research, 22*(6), 1307–1312. [PubMed](https://pubmed.ncbi.nlm.nih.gov/26980062)  
* King, R. D., Whelan, K. E., Jones, F. M., et al. (2004). Functional genomic hypothesis generation and experimentation by a robot scientist. *Nature, 427*(6971), 247–252.  
* King, R. D., Rowland, J., Oliver, S. G., et al. (2009). The automation of science. *Science, 324*(5923), 85–89.  
* Lindeman, N. I., Cagle, P. T., Beasley, M. B., et al. (2013). Molecular testing guideline for selection of lung cancer patients for EGFR and ALK tyrosine kinase inhibitors. *Journal of Thoracic Oncology, 8*(7), 823–859.  
* Popejoy, A. B., & Fullerton, S. M. (2016). Genomics is failing on diversity. *Nature, 538*(7624), 161–164.  
* Richards, S., Aziz, N., Bale, S., et al. (2015). Standards and guidelines for the interpretation of sequence variants. *Genetics in Medicine, 17*(5), 405–424.  
* Sackett, D. L., Rosenberg, W. M. C., Gray, J. A. M., Haynes, R. B., & Richardson, W. S. (1996). Evidence based medicine: What it is and what it isn't. *BMJ, 312*(7023), 71–72.  
* Soria, J.-C., Ohe, Y., Vansteenkiste, J., et al. (2018). Osimertinib in untreated EGFR-mutated advanced non-small-cell lung cancer. *New England Journal of Medicine, 378*(2), 113–125.  
* Topol, E. J. (2019). High-performance medicine: The convergence of human and artificial intelligence. *Nature Medicine, 25*(1), 44–56.  
* Wong, C. H., Siah, K. W., & Lo, A. W. (2019). Estimation of clinical trial success rates and related parameters. *Biostatistics, 20*(2), 273–286.  
* Wouters, O. J., McKee, M., & Luyten, J. (2020). Estimated research and development investment needed to bring a new medicine to market, 2009–2018. *JAMA, 323*(9), 844–853.

[image1]: <data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAkAAAADaCAIAAADBmmptAAA1RklEQVR4Xu2deXgVRbr/f//HR310HueO8zguV30cr3fG5XF85t7rcmdGr165LgFkCTthBxEQ2RcBjYhsorIoyI6IIPu+DFkhCRAgCYQESCKEhEDIAoQl0L/v6ZcURZ2TmJzTJ5w++X6efvp56623q7urUvWt6nPS5/9ZhBBCiAv5f6aDEEIIcQMUMEIIIa6EAkYIIcSVUMAIIYS4EgoYIYQQV0IBI4QQ4kooYIQQQlwJBYwQQogroYARQghxJRQwQgghroQCRgghxJVQwAghhLgSChghhBBX4iYBa9KkydKlS01vzUTYmF6bWrJCk7Fjx+L2TW+tNGvWzHTdJlDVhYWFppcQQgLDfwETDVC0aNHCjHAanGXSpEmmt2bkwkyvTS1ZflCvotasWYP44uJiM8OLF198ceDAgWJHRUXV6yxWPa8qqERQwAghQSBQAdM9O230pBh5eXmTJ0/OyMgwsjZu3Ch2QkKCkaWzdevWtWvXWrcK2MWLF+fNm3f27Fk9sqSkZNasWadOnZJkUlKSKu38+fNTpkw5efKkJI1LRVE7duxQScnKzMz0qZcnTpyYNm1aXFycJBGMC9MLxFXhMpREpaenI6u8vBxOJCdMmIB43FFWVpYErFixAlllZWWSFHDIs88+26ZNGxiXLl1SAjZ16tT169frkUhiYVpVVaU7rVsFDJWP28/NzdXyrZSUFNyISuJEuGXLPoURKaAdFyxYgJrUnQiWK1e3L00jjSuoLDFSU1OXL1+ucgkhxD+cFLCXXnpJeTCKiQ35kUiAwU5yYf/ud7+TgHvuuUcdlZiYaJTZvn17dXhEtYA1b95ceZ577jmJfOaZZ5Tz6aefhuexxx6LsEv7+eefVdZf//pXS7v4K1euqCzxSO7zzz9vOBXK37t3bz0ZYUc2adJEJaOjo63qxZMKUHafPn2Q/PDDD/Vc77MASKZeCHjooYck7Le//a1y6odbmoBNnDhRxWzevFnlKo4dOyaezp07K+ef/vQnVZRVXZnC3Llz4YFCK8/IkSMjtNoTIMDKo4x7771XBYiTEEL8I1ABMwYjZUCWsADSPWLL8ggGpv/ivHbtmn741atXVTzWAcbhImAwioqKlPODDz4QGcBKBZ7k5OSYmBhLEzD9CtVR3lmPPvooihKnjNFiL1q0qPo4C+sYoyjr1ntUvPXWW+I3nv4ZjxBhb9++XeXqeD9CRF3BHjBggBT4l7/8RZWMizQuQ5KFhYW6X+xly5YpJ+5a7AgbcaIOjdIUd911l3d8165dveOVRzeys7NhYAUGG0s6FUwIIfUlUAEznP/6r/86efJkycX+4MGDEqYQYTAORHLv3r2GXIHp06frnghNwHT++Mc/Pvzww8axliZgq1evVsHbtm1TJYjx8ssvS/yoUaMeeOABce7Zs0ecsBcuXCi28gg5OTnKo3KHDh2qAsRfu4DhpHqwjreAiQ15FlsdqFDHSi72M2bM0P2w09LS2rVrp9+1BBglGKW988476iwq/pVXXpFcaWixjTDxGIY8d/X5oJIQQuqIwwJ2+PDhCFulJOvs2bPeMZbX4Dhz5synnnrqkUceMfzy6E8lIzQBuxlkg7He26kETPj6669///vfi0ddPPYiWqBt27bqAWMtAgZiY2P1NYcyysrKYL/77ruw33zzTfHXLmCWvQadOHHiHXfcgUjltOosYCreQLJWrVqlx8ipBw0apN+1d2lVVVX6UVB9JMeNGwcb16ni7777bglQLf76668/8cQT4lQleBsUMEJI4AQqYDq6v1+/fpJ84YUXMORhzNXlRBkKOaqkpMSnf/DgwWLoK7AhQ4bI4yyopnLK4B5hl6/OeOedd0qW+rxNxcyZMwdGZGSk+kxOcmsSMIlHUa1atdLjQZMmTSoqKmDgvH//+9/VKQwBO336tIqXY99++225bBSuwgBkBk4I4aeffupTwM6fPw+jadOm0dHREdUfuSlUvHzsBC2M0D4yhI1q6dGjR4T90Zd4hBYtWoihihK9eemllzDPUFnyHPK1117785//rJy4KagarlDpnJRsGBQwQkjgBEvA9MiHHnpInOq71EaAeLydgmRBumQvTvmuBEbJdevWiefChQsykuJ08kGaLpnPPvss7Pvuu6+0tFSVKVk//PCDJD///HPxRNQsYODBBx+UePXFPxyIkqXATz75BMYzzzyzfft28Xh/A37evHlSJ1b1WgeohYvOyy+/jKz27dv7FDBw6tQpOfzxxx+/eZiNflKRcIi08vi86wj765HY33///ca3Irt06QL///3f/40dO1aVjEVthP29GFl5i1PKWbBgge4xDAoYISRw/BcwZ8FwtnjxYtNLGhAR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>