# Chapter 7: Digital Biology in Society

> *"The question is no longer whether we can read and write the code of life, but who gets to hold the pen, and who must live with what is written."*

---

## 7.1 Framing: Why Society Is Part of the Story

In January 2020, a team of Chinese scientists posted the genome sequence of a new coronavirus to an online database. It was a string of about 30,000 letters, A, C, G and U. Within days, and before most of the world had heard the word "COVID," researchers at Moderna and the U.S. National Institutes of Health had used that sequence to design a vaccine candidate. They did not need a sample of the virus. They needed the information. Less than a year later, mRNA vaccines built on that digital design were going into people's arms.

That story shows the central idea of this book. Biology has become an information science. We can **read** living systems with sequencing, **write** them with DNA synthesis, **edit** them with tools like CRISPR, and increasingly **compute** and **design** them with machine learning. In earlier chapters we looked at how these capabilities work. This chapter asks a different question: *what do they mean for the people and societies that use them, pay for them, are studied by them, and are changed by them?*

There are three reasons this question cannot be left as an afterthought.

**First, the pace is uneven.** The cost of sequencing a human genome fell from roughly $100 million in 2001 to a few hundred dollars today, faster than the famous fall in computing costs described by Moore's Law. AI tools that predict protein structures went from research curiosity to Nobel Prize (Chemistry, 2024) in about four years. Laws, professional norms, insurance systems, school curricula and public understanding move much more slowly. Most of the social challenges in this chapter come from that gap.

**Second, biological data is personal in an unusual way.** A password can be changed. A genome cannot. And your genome is not only yours: it is partly shared with your parents, siblings, children and distant cousins, none of whom were asked when you mailed off a saliva sample.

**Third, the benefits and burdens are not evenly shared.** Who gets the new therapies, whose data trains the algorithms, whose ecosystems are used for field trials, and whose economies capture the value are all social and political questions as much as technical ones.

Throughout this chapter we will return to three running cases that tie these themes together:

| Running case | What it is | Why it matters here |
|---|---|---|
| **The home DNA test** | A consumer genetic test bought online, analyzed by a company, stored in its database | Privacy, consent, family data, forensic use, corporate ownership |
| **A CRISPR cure** | Casgevy, the first approved CRISPR-based therapy, for sickle cell disease and beta-thalassemia | Access, cost, equity, regulation, the promise of precision medicine |
| **An AI-designed protein** | A protein designed by computer that does not exist in nature | Innovation, intellectual property, biosecurity, governance |

---

## 7.2 Health and Medicine

Medicine is where most people will first meet digital biology, often without knowing it. A genetic test before a prescription, a cancer drug chosen by tumor sequencing, a diagnosis supported by an algorithm: these are already routine in many hospitals.

### 7.2.1 Precision medicine: the promise

The idea behind **precision medicine** is simple: treat the patient, not the average. Instead of giving everyone with a condition the same drug at the same dose, use information about a person's genes, environment and lifestyle to choose what is most likely to work.

Some of this is well established:

- **Pharmacogenomics.** Variants in genes such as *CYP2C19* and *CYP2D6* affect how quickly people break down common drugs, including the blood thinner clopidogrel and some antidepressants and pain medicines. Testing can help avoid drugs that won't work, or doses that are dangerous.
- **Cancer genomics.** Sequencing a tumor can reveal mutations that specific drugs target. Many cancer treatments are now chosen by the tumor's molecular profile rather than only by the organ where it started.
- **Rare disease diagnosis.** For children with unexplained illnesses, whole-genome sequencing can end a "diagnostic odyssey" that might otherwise last years.

> **Running case: A CRISPR cure.** In late 2023, regulators in the United Kingdom and then the United States approved Casgevy, a therapy for sickle cell disease and transfusion-dependent beta-thalassemia. Doctors remove a patient's blood stem cells, edit them with CRISPR so they produce a form of hemoglobin normally made only before birth, and return them to the body. For many patients in the trials, painful crises and transfusions stopped. It was a genuine scientific milestone. But the U.S. list price was about $2.2 million per patient, and treatment requires chemotherapy to clear space in the bone marrow, weeks in a specialized hospital, and a center equipped to do it. Sickle cell disease is most common in sub-Saharan Africa, India and among people of African descent, populations who often have the least access to such centers. The cure exists. Who can actually get it is a separate question.

### 7.2.2 Prediction: what genomes can and cannot tell us

A common public misunderstanding is that a genome is a crystal ball. For a small number of conditions, a single gene variant strongly predicts disease: Huntington's disease is the classic example. For most common conditions, such as heart disease, type 2 diabetes or depression, risk is shaped by thousands of small genetic effects combined with environment, behavior and chance.

**Polygenic risk scores (PRS)** add up these small effects into a single number. They can be useful for identifying people at higher-than-average risk for, say, coronary artery disease. But they have important limits:

- They estimate **probability, not destiny**. A high score raises risk; it does not guarantee disease.
- They often explain only a modest share of the variation in a trait.
- They work **best in populations similar to the people whose data built them**, which leads to one of the most important equity problems in the field.

### 7.2.3 The diversity gap

The large majority of participants in genome-wide association studies, the research that underpins polygenic scores and many genetic discoveries, have been of European ancestry. People of African, Indigenous, Latin American, South Asian and Pacific Islander ancestry are badly underrepresented.

This matters medically. A risk score that performs well in one population may be far less accurate in another. Variants common in under-studied groups may be misclassified as "of uncertain significance," or worse, wrongly labeled as harmful or harmless. If digital medicine is built on unrepresentative data, it risks widening existing health inequalities rather than narrowing them.

Efforts to address this include national programs that deliberately recruit diverse participants (such as the U.S. *All of Us* Research Program) and research consortia led from within Africa, Asia and Latin America (such as H3Africa). But diversity in datasets raises its own questions about trust, consent and benefit, which we return to in Section 7.3.

### 7.2.4 AI in diagnostics and drug discovery

Machine learning now helps read medical images, flag possible disease in pathology slides, interpret genetic variants, and search enormous chemical and biological spaces for drug candidates. Protein structure prediction and design tools have changed how researchers approach drug targets.

Two cautions are worth stating clearly:

1. **The gap between benchmark and bedside.** An algorithm that performs well on a research dataset may perform worse in a different hospital, on different equipment, or with different patients. Real-world validation, monitoring after deployment, and clear accountability are essential.
2. **Discovery is not delivery.** AI can speed up early stages of drug discovery. Clinical trials, manufacturing, regulation and pricing still determine whether a medicine reaches patients, and those stages remain slow and expensive.

### 7.2.5 The changing doctor–patient relationship

Digital biology shifts information and authority in medicine. Patients may arrive with consumer genetic results their doctor did not order and may not be trained to interpret. Algorithms may offer recommendations that clinicians must accept, override or explain. Genetic counselors, a profession that grew in response to earlier genetic testing, are in short supply in many countries.

Key questions for health systems include: Who is responsible when an algorithm is wrong? How should incidental findings be handled, for example a cancer-risk variant found during testing for something else? Should patients have a "right not to know"?

---

## 7.3 Data, Privacy and Ownership

If digital biology runs on data, then questions about who collects, controls and profits from that data sit at its heart.

### 7.3.1 Why genetic data is different

Genetic data has a combination of features that makes it unlike most other personal information:

- **It is permanent.** You cannot reset your genome after a breach.
- **It is shared.** Your DNA reveals information about blood relatives who never consented.
- **It is identifying.** Even "anonymized" genetic data can often be re-identified by matching it against other databases, including public genealogy sites.
- **Its meaning changes over time.** Data that reveals little today may reveal much more as science advances. Consent given in 2015 was given without knowledge of what could be inferred in 2035.
- **It can reveal unexpected information**, such as unknown relatives, misattributed parentage, or disease risk.

### 7.3.2 Consumer genetics

> **Running case: The home DNA test.** Tens of millions of people have bought direct-to-consumer genetic tests for ancestry or health insights. The process feels simple: spit in a tube, mail it, read the results online. But the customer has also handed a company a permanent biological record, often with agreements allowing research use. In 2025, 23andMe, one of the best-known companies in the field, filed for bankruptcy after a major data breach and years of financial losses. Suddenly, the genetic data of millions of customers was among the assets of a company being sold. Several U.S. state attorneys general urged customers to delete their data, and the eventual sale went to a nonprofit research institute linked to the company's co-founder. The episode made a once-abstract question concrete: **what happens to your genome when the company holding it changes hands?**

Consumer genetics also raises questions about accuracy and interpretation. Ancestry estimates are statistical comparisons with reference groups, not precise histories. Health reports may test only a few variants in a gene, giving false reassurance to someone whose risk variant was not tested.

### 7.3.3 Forensic genealogy

In 2018, investigators in California identified a suspect in the decades-old "Golden State Killer" case by uploading crime-scene DNA to a public genealogy database, finding distant relatives, and building a family tree. The suspect had never used the database himself. His relatives had.

The technique, called **investigative genetic genealogy**, has since been used to solve hundreds of cold cases and identify unknown human remains. Supporters see it as a powerful tool for justice and for families seeking answers. Critics point out that it creates a form of genetic surveillance in which people can be found through choices made by relatives, often without meaningful notice or consent. Some genealogy services now require users to opt in before their data can be searched by law enforcement, and some jurisdictions have introduced rules for when the technique can be used. The debate continues.

### 7.3.4 Legal protections, and their gaps

Many countries have laws against genetic discrimination, but they vary widely. In the United States, the Genetic Information Nondiscrimination Act (GINA, 2008) prohibits genetic discrimination in health insurance and employment, but it does **not** cover life insurance, disability insurance or long-term care insurance. In the European Union, the General Data Protection Regulation (GDPR) treats genetic data as a special category requiring extra protection. Other countries have patchier rules or none.

### 7.3.5 Models of consent

Traditional research consent was designed for a single study with a defined purpose. Digital biology often involves data reused for many future studies that cannot be described in advance. Several models have emerged:

| Model | How it works | Strength | Weakness |
|---|---|---|---|
| **Specific consent** | Consent for one defined study | Clear and informed | Impractical for long-term data reuse |
| **Broad consent** | Consent for a range of future research, usually under ethics oversight | Enables large biobanks | Participants may not foresee all uses |
| **Dynamic consent** | Ongoing digital platform where participants can update choices | Respects autonomy over time | Demanding for participants and institutions |
| **Community consent** | Consultation and agreement with a community, in addition to individuals | Recognizes shared interests | Raises questions about who speaks for a community |

### 7.3.6 Indigenous data sovereignty and benefit-sharing

Some of the sharpest debates concern Indigenous peoples, whose communities have a history of being studied without benefit and sometimes without real consent. A widely discussed example is the Havasupai Tribe in Arizona, whose members gave blood samples for diabetes research in the 1990s and later learned the samples had been used for studies of other topics, including migration and inbreeding, that they had not agreed to and found harmful. The case ended in a settlement in 2010 and the return of samples.

In response to histories like this, Indigenous scholars and organizations developed the **CARE Principles for Indigenous Data Governance**: **C**ollective benefit, **A**uthority to control, **R**esponsibility and **E**thics. They complement the widely used **FAIR** principles (data should be Findable, Accessible, Interoperable and Reusable), with a reminder that "open" is not automatically "fair."

At the international level, a related debate concerns **digital sequence information (DSI)**. Under the Convention on Biological Diversity and the Nagoya Protocol, countries have rights over their genetic resources, and those who use them are expected to share benefits. But if a researcher can download a sequence from a database instead of collecting a physical sample, does benefit-sharing still apply? Countries rich in biodiversity, many in the Global South, have argued strongly that it must. In 2024, parties to the Convention agreed to set up a global fund (the "Cali Fund") into which companies benefiting from DSI are expected to contribute. How well that system works in practice is still being tested.

---

## 7.4 Biosecurity and Dual Use

Almost every capability in digital biology is **dual use**: the same knowledge and tools that can produce vaccines, therapies and sustainable materials could, in principle, be misused to cause harm. This is not a new problem. Chemistry and nuclear physics faced it in the twentieth century. But digital biology raises it in new ways.

### 7.4.1 What has changed

- **Information travels instantly.** As the COVID-19 vaccine story shows, a sequence can be shared globally in seconds.
- **Synthesis is cheaper and more accessible.** Companies can manufacture DNA to order, and benchtop synthesizers are bringing that capability into individual labs.
- **AI lowers some barriers.** Machine learning models can design proteins and other biological sequences, and general-purpose AI systems can summarize technical literature. This brings enormous benefits for research but raises concerns about who else might use the same tools.

> **Running case: An AI-designed protein.** Researchers can now ask a computer to design a protein with a particular shape or function, for instance to bind a virus and block infection, and then make it in the lab. Some of these designs have no close relative in nature. The 2024 Nobel Prize in Chemistry recognized both computational protein design and AI structure prediction. The same capabilities that let a lab design a new antiviral could, in principle, help someone design something harmful, or something that slips past screening systems built to recognize known dangerous sequences. Leading protein design researchers have themselves published voluntary commitments on responsible development, including support for screening of DNA synthesis.

### 7.4.2 Governance responses

Several layers of safeguards are emerging, none of them sufficient alone:

1. **Screening DNA synthesis orders.** Many providers check orders against databases of sequences of concern and verify customers. Industry groups such as the International Gene Synthesis Consortium have promoted common standards, and governments have begun to encourage or require screening, particularly for federally funded research.
2. **Governance of AI models.** Developers of biological and general-purpose AI models are testing for dangerous capabilities, limiting some functions, and working with governments on evaluation.
3. **Norms for publication.** The scientific community continues to debate when research findings are too risky to publish in full detail, a debate sharpened by controversial "gain-of-function" experiments on influenza viruses in the early 2010s.
4. **International agreements.** The Biological Weapons Convention (1975) bans biological weapons, but it has no formal verification system and was written long before modern biotechnology.

### 7.4.3 The openness dilemma

Science advances through sharing. Open databases, open-source software and preprints made the rapid COVID-19 response possible. Yet complete openness can conflict with security. Societies must decide, case by case, how to keep the benefits of openness while managing the small fraction of information and tools that carry serious risk. Reasonable experts disagree about where those lines should fall, and the lines will move as technology changes.

---

## 7.5 Economy, Industry and Labor

Digital biology is not only a scientific and ethical story. It is also an economic one.

### 7.5.1 The bioeconomy

The **bioeconomy** refers to economic activity built on biological resources and processes. Digital tools are expanding it in several directions:

- **Biomanufacturing:** using engineered microbes or cells to produce chemicals, fuels, materials and medicines.
- **Food and agriculture:** gene-edited crops with traits such as disease resistance; **precision fermentation**, in which microbes produce specific proteins such as dairy proteins without animals; and cultivated meat.
- **Materials:** engineered spider silk, biodegradable plastics, and biologically produced dyes and fibers.
- **Data storage:** DNA can store digital information extremely densely, and companies and researchers are exploring it as a long-term archive.

Governments in the United States, China, the European Union, the United Kingdom, India and elsewhere have published national bioeconomy strategies, treating biotechnology as a matter of economic competitiveness and national security.

### 7.5.2 Intellectual property

Who can own biological information? This question has produced landmark legal battles.

- **Gene patents.** In *Association for Molecular Pathology v. Myriad Genetics* (2013), the U.S. Supreme Court ruled that naturally occurring DNA sequences cannot be patented simply because they have been isolated, although synthetic DNA (cDNA) can be. Before the ruling, Myriad's patents on the *BRCA1* and *BRCA2* genes gave it effective control over testing for these breast and ovarian cancer risk genes in the U.S.
- **CRISPR patents.** The University of California and the Broad Institute fought a long legal dispute over who invented CRISPR gene editing in eukaryotic cells, with the outcome affecting licensing fees for therapies and agriculture worldwide.
- **AI-generated inventions.** Courts and patent offices are wrestling with whether, and how, an invention designed with significant help from AI can be patented, and who counts as the inventor.

Alongside patents, an **open-source biology** movement promotes shared standards, open-licensed genetic parts and freely available tools, arguing that openness speeds innovation and widens access.

### 7.5.3 Jobs and skills

Digital biology is creating demand for people who combine biology with computing, data science, engineering and ethics. Roles such as bioinformatician, computational biologist, genetic counselor, biofoundry engineer and biosecurity specialist have grown quickly. Automation and AI may also change traditional lab work, shifting effort from manual experiments to experimental design, data interpretation and oversight. Education systems face the challenge of preparing students for careers that cross disciplines that used to be taught separately.

### 7.5.4 Geography and geopolitics

The capacity to sequence, synthesize, compute and manufacture is concentrated in a small number of countries and companies. This concentration raises concerns about:

- **Supply-chain security**, for example dependence on a few suppliers for sequencing instruments, reagents or drug ingredients.
- **Strategic competition**, especially between the United States and China, reflected in export controls, investment restrictions and scrutiny of genetic data flows.
- **Global equity**, since countries without domestic capacity may be left as sources of data and samples rather than partners in innovation.

---

## 7.6 Environment and Agriculture

Digital biology increasingly reaches beyond the lab and the clinic into fields, forests, oceans and wild populations. Here the "patient" is an ecosystem, and decisions may affect people who never chose to be involved.

### 7.6.1 Gene drives

A **gene drive** is a genetic system designed to spread a trait through a population faster than normal inheritance would allow. In principle, a gene drive could reduce populations of malaria-carrying mosquitoes, protect endangered birds from invasive species, or control agricultural pests.

The potential benefit is large: malaria still kills hundreds of thousands of people a year, most of them young children in Africa. But gene drives are designed to spread, potentially across borders, and may be difficult or impossible to recall. This raises distinctive questions:

- Who has the right to approve the release of a technology that could affect an entire species across many countries?
- How should communities living where releases are planned be involved in decisions?
- How can ecological risks be studied before release when the effects only fully appear after release?

Projects such as Target Malaria have emphasized step-by-step testing and community engagement in African countries, but debate over whether and how to proceed remains active.

### 7.6.2 Engineered microbes and climate applications

Researchers are engineering microbes to fix nitrogen for crops (reducing fertilizer use), capture carbon, break down plastics, and clean up pollution. These applications could help address environmental problems, but releasing engineered organisms into open environments requires careful assessment of how they might spread, persist or interact with other species.

### 7.6.3 De-extinction and conservation genomics

Companies and researchers have proposed using genome editing to bring back traits of extinct species, such as the woolly mammoth or the thylacine, by editing the genomes of living relatives. Supporters argue the work advances conservation technology and public interest. Critics question whether the resulting animals are truly the "extinct" species, and whether resources would be better spent protecting species that still exist. Meanwhile, less dramatic genomic tools, such as environmental DNA (eDNA) sampling and genetic rescue of inbred populations, are already helping conservation.

### 7.6.4 Gene-edited crops and regulation

Countries regulate gene-edited crops very differently. Some, such as the United States, Argentina, Japan and England, treat certain gene-edited crops without foreign DNA more like conventionally bred plants. The European Union has historically regulated them under strict genetically modified organism rules, though it has been moving to relax rules for some categories. These differences affect trade, research investment and farmers' choices, and they reflect deeper disagreements about risk, nature and trust in institutions.

---

## 7.7 Ethics of Enhancement and Human Identity

Some of the deepest questions raised by digital biology concern what it means to be human, and how much we should shape future generations.

### 7.7.1 Somatic and germline editing

An important distinction:

- **Somatic editing** changes cells in an individual's body (such as blood stem cells in Casgevy). The changes are not passed to children. It is broadly accepted, subject to safety and regulatory approval.
- **Germline editing** changes embryos, eggs or sperm, so the changes are inherited by future generations. It is prohibited or tightly restricted in most countries.

In November 2018, Chinese scientist He Jiankui announced that twin girls had been born from embryos he had edited to try to make them resistant to HIV. The announcement shocked the scientific community. The work was medically unnecessary, poorly justified, conducted with questionable consent, and its effects on the children remain uncertain. He was sentenced to three years in prison in 2019. The case prompted international reviews and calls for stronger oversight, and it remains the defining cautionary tale of human germline editing.

The debate is not settled. Some argue germline editing could one day prevent serious inherited diseases when no other option exists. Others argue that alternatives such as embryo screening already address most such cases, that the risks to future generations cannot be consented to, and that permitting germline editing for disease would open the door to enhancement.

### 7.7.2 Embryo screening and polygenic selection

Preimplantation genetic testing, which screens IVF embryos for specific serious genetic conditions, has been used for decades. Newer companies now offer **polygenic embryo screening**, ranking embryos by estimated risk of common diseases and, controversially, sometimes by traits such as predicted height or educational attainment.

Critics, including many geneticists, point out that:

- The predictive power of such scores between sibling embryos is small.
- Scores developed mainly in European-ancestry populations work less well for others.
- Selecting for one trait may unknowingly affect others.
- The practice raises concerns about a slide toward "designer babies" and new forms of inequality between those who can afford such services and those who cannot.

Supporters argue that parents already make many choices to benefit their children and should be free to use available information.

### 7.7.3 Disability perspectives

Disability-rights advocates have raised important concerns about genetic technologies aimed at preventing conditions such as deafness, Down syndrome or dwarfism. They argue that some framings imply certain lives are not worth living, that social barriers rather than biology cause much of the disadvantage disabled people face, and that disabled people should be central to decisions about these technologies. Others respond that preventing serious suffering is a legitimate goal and that individual reproductive choice should be respected. Engaging seriously with both views is essential to responsible policy.

### 7.7.4 Genetic determinism and identity

As genetic information becomes more visible in daily life, there is a risk of **genetic determinism**: the belief that genes fix who we are and what we can become. History warns against this. The eugenics movements of the late nineteenth and twentieth centuries, which led to forced sterilizations in many countries and contributed to Nazi atrocities, were built on crude ideas about heredity used to justify discrimination.

Modern science shows that genes and environment interact in complex ways, and that population-level statistics say little about any individual. Yet genetic findings can still be misused, for instance to make claims about group differences in behavior or intelligence. Scientists, educators and writers have a responsibility to communicate findings carefully.

Genetic information also affects personal identity in more everyday ways. Ancestry tests can reshape how people see their heritage. Genetic testing can reveal unknown siblings, donor-conceived origins, or misattributed parentage, sometimes with profound effects on families.

---

## 7.8 Governance and Regulation

How should societies govern technologies that change faster than laws can be written?

### 7.8.1 Different national approaches

Countries take markedly different approaches:

| Region | General tendencies |
|---|---|
| **United States** | Regulation largely by product type through existing agencies (FDA for medicines, USDA and EPA for agriculture and environment); strong role for courts and market forces; patchwork of state privacy laws |
| **European Union** | Greater emphasis on the **precautionary principle**; comprehensive data protection (GDPR); the AI Act regulating high-risk AI uses; historically strict GMO rules |
| **China** | Rapid state-led investment in biotechnology; tightened rules on human genetic resources and research ethics after the He Jiankui case; strong state control of data |
| **United Kingdom** | Long-standing regulator for embryo research and fertility treatment (HFEA); post-Brexit moves toward more permissive rules for gene-edited crops |
| **International bodies** | WHO guidance on human genome editing; Convention on Biological Diversity; Biological Weapons Convention; no single global regulator |

### 7.8.2 Product versus process

A recurring debate is whether to regulate **what a product is** (its properties and risks) or **how it was made** (for example, whether gene editing was used). Product-based regulation argues that a disease-resistant crop is equally safe or risky whether bred conventionally or edited. Process-based regulation argues that new techniques deserve specific scrutiny because their effects are less well understood. Most real systems mix the two.

### 7.8.3 Self-governance and its limits

In 1975, scientists gathered at the Asilomar conference in California to agree on safety guidelines for the then-new technology of recombinant DNA. Asilomar is often held up as a model of scientists governing themselves responsibly. It is also criticized for having included few non-scientists and for focusing narrowly on laboratory safety rather than broader social questions.

Self-governance remains important today, through professional codes, journal policies, institutional biosafety committees, and voluntary commitments by companies and researchers. But many argue that decisions with society-wide effects should not be left to scientists and companies alone.

### 7.8.4 Why governance is hard

Several features make digital biology especially difficult to govern:

- **Speed:** rules risk being outdated by the time they take effect.
- **Convergence:** digital biology blends medicine, agriculture, computing and security, which fall under different regulators.
- **Global reach:** data, sequences and expertise cross borders easily, while laws do not.
- **Uncertainty:** many risks and benefits cannot be known until a technology is in use.
- **Diffusion:** tools once limited to elite labs are spreading to startups, community labs and individuals.

Approaches suggested to address these challenges include **adaptive regulation** (rules designed to be revised as evidence accumulates), **regulatory sandboxes** (controlled environments to test new products), **anticipatory governance** (building foresight and public deliberation into early research), and stronger **international coordination**.

---

## 7.9 Public Understanding, Trust and Participation

No governance system works without public trust, and trust depends on understanding, transparency and a genuine voice for the public.

### 7.9.1 Communication, hype and misinformation

Digital biology suffers from two opposite communication failures. On one side is **hype**: exaggerated promises of cures, "personalized everything," and revolutionary breakthroughs that turn out to be distant or modest. Hype can mislead patients, distort investment and erode trust when promises go unmet. On the other side is **misinformation**: false claims, such as the widely circulated myth that mRNA vaccines alter human DNA, that can damage public health.

Good science communication explains uncertainty honestly, distinguishes early research from proven applications, and treats audiences as capable of understanding complexity.

### 7.9.2 Trust and history

Trust is not evenly distributed. Communities that have experienced medical abuse or exploitation, such as the U.S. Public Health Service's Tuskegee syphilis study, in which Black men were denied treatment for decades, or the use of Henrietta Lacks's cells without her knowledge, may reasonably approach new genetic research with skepticism. Building trust requires more than better messaging. It requires changes in how research is conducted, who leads it, and who benefits.

### 7.9.3 DIY biology and citizen science

Digital biology is not only practiced in universities and corporations. **Community labs** and the **DIY biology** movement give members of the public hands-on access to tools such as PCR, sequencing and basic genetic engineering. Many community labs have adopted safety codes and work with authorities. Supporters see them as democratizing science and building public literacy. Some observers worry about oversight as tools become more powerful.

**Citizen science** projects, such as the online protein-folding game Foldit, have shown that non-specialists can contribute meaningfully to research.

### 7.9.4 Public deliberation

Beyond communication, there is growing interest in giving the public a real role in decisions. Methods include:

- **Citizens' juries and assemblies**, where a representative group of people hears evidence and makes recommendations.
- **Deliberative polling**, measuring how views change after informed discussion.
- **Community engagement** in specific projects, such as proposed gene-drive releases.

National bioethics councils in several countries have used such methods on questions like genome editing. The aim is not to replace expertise, but to ensure that decisions about values, such as what risks are acceptable and for what benefits, reflect the views of those who will live with the consequences.

---

## 7.10 Looking Ahead

What might digital biology look like in ten or twenty years? Predictions in this field have a poor track record, so instead of forecasts, consider a few **scenarios** that are being actively pursued:

- **Digital twins of patients.** Computational models combining a person's genome, medical history and real-time data from wearable devices to simulate how they would respond to treatments before they receive them.
- **Virtual cells.** AI models that can simulate the behavior of whole cells, potentially transforming how biology experiments and drug development are done.
- **Routine genome sequencing at birth.** Several countries are piloting newborn genome sequencing, raising questions about what should be reported, to whom, and when.
- **Biological design at scale.** AI systems that design proteins, pathways and even organisms on demand, with biofoundries automating their construction.
- **DNA as a storage medium.** Archives of human knowledge stored in molecules that can last thousands of years.
- **Convergence.** Digital biology increasingly merging with AI, robotics, materials science and neuroscience.

Each of these scenarios revisits the questions raised in this chapter: Who benefits? Who decides? What data is used, and with whose consent? What risks are acceptable? How will the gains be shared?

### Returning to our running cases

- **The home DNA test** reminds us that personal choices about data have collective consequences, and that our data may outlive the companies that hold it.
- **The CRISPR cure** reminds us that scientific breakthroughs are only the beginning; access, cost and infrastructure determine who benefits.
- **The AI-designed protein** reminds us that the same capability can serve healing or harm, and that governing it requires cooperation among scientists, companies, governments and the public.

Digital biology gives humanity remarkable new abilities to read, write and design life. The technology will not decide how those abilities are used. People will. That is why society is not a side chapter in the story of digital biology. It is where the story is decided.

---

## Key Terms

- **Bioeconomy:** Economic activity based on biological resources, processes and technologies.
- **CARE Principles:** Principles for Indigenous data governance: Collective benefit, Authority to control, Responsibility, Ethics.
- **Digital sequence information (DSI):** Genetic sequence data, as opposed to physical biological samples; central to international benefit-sharing debates.
- **Dual use:** Research or technology that can be used for both beneficial and harmful purposes.
- **Gene drive:** A genetic system that spreads a trait through a population faster than ordinary inheritance.
- **Germline editing:** Genetic changes to embryos, eggs or sperm that are inherited by future generations.
- **Investigative genetic genealogy:** Using genealogy databases and family trees to identify individuals from DNA.
- **Pharmacogenomics:** The study of how genes affect a person's response to drugs.
- **Polygenic risk score (PRS):** A score combining the small effects of many genetic variants to estimate risk of a trait or disease.
- **Precautionary principle:** The idea that when an activity may cause serious harm, precautionary measures may be taken even before the risk is fully established.
- **Somatic editing:** Genetic changes to body cells that are not passed to offspring.

---

## Discussion Questions

1. You are considering a home DNA test. Your sibling objects, saying your results would reveal information about them too. Whose interests should prevail, and why?
2. Casgevy costs millions of dollars per patient. Should health systems pay for one-time cures at this price? What alternative models of pricing or access could work?
3. Should law enforcement be allowed to search consumer genealogy databases? Under what conditions?
4. Should researchers publish AI tools that can design novel proteins openly? What safeguards, if any, should accompany them?
5. A gene drive could greatly reduce malaria in one region but would likely spread across national borders. Who should have the authority to approve its release?
6. Is there a meaningful moral difference between selecting embryos and editing them? Between preventing disease and enhancing traits?
7. Which governance approach (precautionary, product-based, adaptive, self-governance) do you find most convincing for digital biology, and why?
8. How might the benefits of digital biology be shared more fairly between countries that generate biological data and countries that build commercial products from it?

---

## References

All of Us Research Program Investigators, Denny, J. C., Rutter, J. L., Goldstein, D. B., Philippakis, A., Smoller, J. W., Jenkins, G., & Dishman, E. (2019). The "All of Us" Research Program. *New England Journal of Medicine, 381*(7), 668–676. https://doi.org/10.1056/NEJMsr1809937

*Association for Molecular Pathology v. Myriad Genetics, Inc.*, 569 U.S. 576 (2013).

Baker, D., & Church, G. (2024). Protein design meets biosecurity. *Science, 383*(6681), 349. https://doi.org/10.1126/science.ado1671

Berg, P., Baltimore, D., Brenner, S., Roblin, R. O., & Singer, M. F. (1975). Summary statement of the Asilomar conference on recombinant DNA molecules. *Proceedings of the National Academy of Sciences of the United States of America, 72*(6), 1981–1984. https://doi.org/10.1073/pnas.72.6.1981

Carroll, S. R., Garba, I., Figueroa-Rodríguez, O. L., Holbrook, J., Lovett, R., Materechera, S., Parsons, M., Raseroka, K., Rodriguez-Lonebear, D., Rowe, R., Sara, R., Walker, J. D., Anderson, J., & Hudson, M. (2020). The CARE principles for Indigenous data governance. *Data Science Journal, 19*(1), Article 43. https://doi.org/10.5334/dsj-2020-043

Church, G. M., Gao, Y., & Kosuri, S. (2012). Next-generation digital information storage in DNA. *Science, 337*(6102), 1628. https://doi.org/10.1126/science.1226355

Conference of the Parties to the Convention on Biological Diversity. (2024). *Decision 16/2: Digital sequence information on genetic resources* (CBD/COP/DEC/16/2). Secretariat of the Convention on Biological Diversity. https://www.cbd.int/decisions/cop/16/2

Corbett, K. S., Edwards, D. K., Leist, S. R., Abiona, O. M., Boyoglu-Barnum, S., Gillespie, R. A., Himansu, S., Schäfer, A., Ziwawo, C. T., DiPiazza, A. T., Dinnon, K. H., Elbashir, S. M., Shaw, C. A., Woods, A., Fritch, E. J., Martinez, D. R., Bock, K. W., Minai, M., Nagata, B. M., . . . Graham, B. S. (2020). SARS-CoV-2 mRNA vaccine design enabled by prototype pathogen preparedness. *Nature, 586*(7830), 567–571. https://doi.org/10.1038/s41586-020-2622-0

Cyranoski, D. (2020). What CRISPR-baby prison sentences mean for research. *Nature, 577*(7789), 154–155. https://doi.org/10.1038/d41586-020-00001-y

Cyranoski, D., & Ledford, H. (2018). Genome-edited baby claim provokes international outcry. *Nature, 563*(7733), 607–608. https://doi.org/10.1038/d41586-018-07545-0

Doudna, J. A., & Sternberg, S. H. (2017). *A crack in creation: Gene editing and the unthinkable power to control evolution*. Houghton Mifflin Harcourt.

Erlich, Y., Shor, T., Pe'er, I., & Carmi, S. (2018). Identity inference of genomic data using long-range familial searches. *Science, 362*(6415), 690–694. https://doi.org/10.1126/science.aau4832

Esvelt, K. M., Smidler, A. L., Catteruccia, F., & Church, G. M. (2014). Concerning RNA-guided gene drives for the alteration of wild populations. *eLife, 3*, Article e03401. https://doi.org/10.7554/eLife.03401

Fatumo, S., Chikowore, T., Choudhury, A., Ayub, M., Martin, A. R., & Kuchenbaecker, K. (2022). A roadmap to increase diversity in genomic studies. *Nature Medicine, 28*(2), 243–250. https://doi.org/10.1038/s41591-021-01672-4

Frangoul, H., Altshuler, D., Cappellini, M. D., Chen, Y. S., Domm, J., Eustace, B. K., Foell, J., de la Fuente, J., Grupp, S., Handgretinger, R., Ho, T. W., Kattamis, A., Kernytsky, A., Lekstrom-Himes, J., Li, A. M., Locatelli, F., Mapara, M. Y., de Montalembert, M., Rondelli, D., . . . Corbacioglu, S. (2021). CRISPR-Cas9 gene editing for sickle cell disease and β-thalassemia. *New England Journal of Medicine, 384*(3), 252–260. https://doi.org/10.1056/NEJMoa2031054

Genetic Information Nondiscrimination Act of 2008, Pub. L. No. 110-233, 122 Stat. 881 (2008).

Gymrek, M., McGuire, A. L., Golan, D., Halperin, E., & Erlich, Y. (2013). Identifying personal genomes by surname inference. *Science, 339*(6117), 321–324. https://doi.org/10.1126/science.1229566

H3Africa Consortium. (2014). Enabling the genomic revolution in Africa. *Science, 344*(6190), 1346–1348. https://doi.org/10.1126/science.1251546

Herfst, S., Schrauwen, E. J., Linster, M., Chutinimitkul, S., de Wit, E., Munster, V. J., Sorrell, E. M., Bestebroer, T. M., Burke, D. F., Smith, D. J., Rimmelzwaan, G. F., Osterhaus, A. D., & Fouchier, R. A. (2012). Airborne transmission of influenza A/H5N1 virus between ferrets. *Science, 336*(6088), 1534–1541. https://doi.org/10.1126/science.1213362

Imai, M., Watanabe, T., Hatta, M., Das, S. C., Ozawa, M., Shinya, K., Zhong, G., Hanson, A., Katsura, H., Watanabe, S., Li, C., Kawakami, E., Yamada, S., Kiso, M., Suzuki, Y., Maher, E. A., Neumann, G., & Kawaoka, Y. (2012). Experimental adaptation of an influenza H5 HA confers respiratory droplet transmission to a reassortant H5 HA/H1N1 virus in ferrets. *Nature, 486*(7403), 420–428. https://doi.org/10.1038/nature10831

Isaacson, W. (2021). *The code breaker: Jennifer Doudna, gene editing, and the future of the human race*. Simon & Schuster.

Jasanoff, S. (2019). *Can science make sense of life?* Polity Press.

Jumper, J., Evans, R., Pritzel, A., Green, T., Figurnov, M., Ronneberger, O., Tunyasuvunakool, K., Bates, R., Žídek, A., Potapenko, A., Bridgland, A., Meyer, C., Kohl, S. A. A., Ballard, A. J., Cowie, A., Romera-Paredes, B., Nikolov, S., Jain, R., Adler, J., . . . Hassabis, D. (2021). Highly accurate protein structure prediction with AlphaFold. *Nature, 596*(7873), 583–589. https://doi.org/10.1038/s41586-021-03819-2

Karavani, E., Zuk, O., Zeevi, D., Barzilai, N., Stefanis, N. C., Hatzimanolis, A., Smyrnis, N., Avramopoulos, D., Kruglyak, L., Atzmon, G., Lam, M., Lencz, T., & Carmi, S. (2019). Screening human embryos for polygenic traits has limited utility. *Cell, 179*(6), 1424–1435.e8. https://doi.org/10.1016/j.cell.2019.10.033

Khatib, F., DiMaio, F., Foldit Contenders Group, Foldit Void Crushers Group, Cooper, S., Kazmierczyk, M., Gilski, M., Krzywda, S., Zabranska, H., Pichova, I., Thompson, J., Popović, Z., Jaskolski, M., & Baker, D. (2011). Crystal structure of a monomeric retroviral protease solved by protein folding game players. *Nature Structural & Molecular Biology, 18*(10), 1175–1177. https://doi.org/10.1038/nsmb.2119

Khera, A. V., Chaffin, M., Aragam, K. G., Haas, M. E., Roselli, C., Choi, S. H., Natarajan, P., Lander, E. S., Lubitz, S. A., Ellinor, P. T., & Kathiresan, S. (2018). Genome-wide polygenic scores for common diseases identify individuals with risk equivalent to monogenic mutations. *Nature Genetics, 50*(9), 1219–1224. https://doi.org/10.1038/s41588-018-0183-z

Kyrou, K., Hammond, A. M., Galizi, R., Kranjc, N., Burt, A., Beaghton, A. K., Nolan, T., & Crisanti, A. (2018). A CRISPR–Cas9 gene drive targeting *doublesex* causes complete population suppression in caged *Anopheles gambiae* mosquitoes. *Nature Biotechnology, 36*(11), 1062–1066. https://doi.org/10.1038/nbt.4245

Martin, A. R., Kanai, M., Kamatani, Y., Okada, Y., Neale, B. M., & Daly, M. J. (2019). Clinical use of current polygenic risk scores may exacerbate health disparities. *Nature Genetics, 51*(4), 584–591. https://doi.org/10.1038/s41588-019-0379-x

Mello, M. M., & Wolf, L. E. (2010). The Havasupai Indian tribe case—Lessons for research involving stored biologic samples. *New England Journal of Medicine, 363*(3), 204–207. https://doi.org/10.1056/NEJMp1005203

National Academies of Sciences, Engineering, and Medicine. (2016). *Gene drives on the horizon: Advancing science, navigating uncertainty, and aligning research with public values*. The National Academies Press. https://doi.org/10.17226/23405

National Academy of Medicine, National Academy of Sciences, & The Royal Society. (2020). *Heritable human genome editing*. The National Academies Press. https://doi.org/10.17226/25665

Popejoy, A. B., & Fullerton, S. M. (2016). Genomics is failing on diversity. *Nature, 538*(7624), 161–164. https://doi.org/10.1038/538161a

Regulation (EU) 2016/679 of the European Parliament and of the Council of 27 April 2016 on the protection of natural persons with regard to the processing of personal data and on the free movement of such data (General Data Protection Regulation). (2016). *Official Journal of the European Union, L 119*, 1–88. https://eur-lex.europa.eu/eli/reg/2016/679/oj

Regulation (EU) 2024/1689 of the European Parliament and of the Council of 13 June 2024 laying down harmonised rules on artificial intelligence (Artificial Intelligence Act). (2024). *Official Journal of the European Union*. https://eur-lex.europa.eu/eli/reg/2024/1689/oj

Relling, M. V., & Klein, T. E. (2011). CPIC: Clinical Pharmacogenetics Implementation Consortium of the Pharmacogenomics Research Network. *Clinical Pharmacology & Therapeutics, 89*(3), 464–467. https://doi.org/10.1038/clpt.2010.279

Responsible AI x Biodesign. (2024). *Community values, guiding principles, and commitments for the responsible development of AI for protein design*. https://responsiblebiodesign.ai/

Royal Swedish Academy of Sciences. (2024, October 9). *The Nobel Prize in Chemistry 2024* [Press release]. https://www.nobelprize.org/prizes/chemistry/2024/press-release/

Skloot, R. (2010). *The immortal life of Henrietta Lacks*. Crown.

Turley, P., Meyer, M. N., Wang, N., Cesarini, D., Hammonds, E., Martin, A. R., Neale, B. M., Rehm, H. L., Wilkins-Haug, L., Benjamin, D. J., Hyman, S., Laibson, D., & Visscher, P. M. (2021). Problems with using polygenic scores to select embryos. *New England Journal of Medicine, 385*(1), 78–86. https://doi.org/10.1056/NEJMsr2105065

U.S. Food and Drug Administration. (2023, December 8). *FDA approves first gene therapies to treat patients with sickle cell disease* [Press release]. https://www.fda.gov/news-events/press-announcements/fda-approves-first-gene-therapies-treat-patients-sickle-cell-disease

Wetterstrand, K. A. (n.d.). *DNA sequencing costs: Data from the NHGRI Genome Sequencing Program (GSP)*. National Human Genome Research Institute. Retrieved December 21, 2026, from https://www.genome.gov/sequencingcostsdata

Wilkinson, M. D., Dumontier, M., Aalbersberg, I. J., Appleton, G., Axton, M., Baak, A., Blomberg, N., Boiten, J. W., da Silva Santos, L. B., Bourne, P. E., Bouwman, J., Brookes, A. J., Clark, T., Crosas, M., Dillo, I., Dumon, O., Edmunds, S., Evelo, C. T., Finkers, R., . . . Mons, B. (2016). The FAIR Guiding Principles for scientific data management and stewardship. *Scientific Data, 3*, Article 160018. https://doi.org/10.1038/sdata.2016.18

World Health Organization. (2021). *Human genome editing: A framework for governance*. https://www.who.int/publications/i/item/9789240030060

Wu, F., Zhao, S., Yu, B., Chen, Y. M., Wang, W., Song, Z. G., Hu, Y., Tao, Z. W., Tian, J. H., Pei, Y. Y., Yuan, M. L., Zhang, Y. L., Dai, F. H., Liu, Y., Wang, Q. M., Zheng, J. J., Xu, L., Holmes, E. C., & Zhang, Y. Z. (2020). A new coronavirus associated with human respiratory disease in China. *Nature, 579*(7798), 265–269. https://doi.org/10.1038/s41586-020-2008-3

Zahn, M. (2025). Court approves sale of 23andMe to nonprofit led by former CEO Anne Wojcicki. *ABC News*. https://abcnews.com/Business/court-approves-sale-23andme-nonprofit-led-former-ceo/story?id=123369272
