# VIDYAVARDHAKA COLLEGE OF ENGINEERING
**(Autonomous, affiliated to VTU)**  
**DEPARTMENT OF CSE (ARTIFICIAL INTELLIGENCE & MACHINE LEARNING)**  
**Gokulam III Stage, Mysuru - 570 002**

---

### Activity Based Assessment Report  
*on*  
## “AI for Vedic Epistemology: Grounded Epistemic Reasoning and Philosophical Life Guidance Using Classical Indian Knowledge Systems”

**Submitted in partial fulfillment of the requirement for the completion of VI semester of**  
### BACHELOR OF ENGINEERING  
*in*  
**COMPUTER SCIENCE & ENGINEERING (ARTIFICIAL INTELLIGENCE & MACHINE LEARNING)**

---

### Submitted by:
| Student Name | University Seat Number (USN) |
| :--- | :--- |
| **A YASHWANTHA** | **4VV21AI002** |
| **MONISH P K** | **4VV21AI029** |
| **PREETHAM S** | **4VV21AI036** |
| **RAKESH R** | **4VV21AI039** |

<br>

**Under the guidance of:**  
**Dr. Sonali N M**  
*Assistant Professor, Dept. of CSE(AI&ML)*  
*Vidyavardhaka College of Engineering, Mysuru*

---

<div style="page-break-after: always;"></div>

# VIDYAVARDHAKA COLLEGE OF ENGINEERING
**DEPARTMENT OF CSE (ARTIFICIAL INTELLIGENCE & MACHINE LEARNING)**  
**Gokulam III Stage, Mysuru - 570 002**

---

## CERTIFICATE

Certified that the Activity Based Assessment entitled **“AI for Vedic Epistemology: Grounded Epistemic Reasoning and Philosophical Life Guidance Using Classical Indian Knowledge Systems”** is a bonafide work carried out by **A YASHWANTHA (4VV21AI002)**, **MONISH P K (4VV21AI029)**, **PREETHAM S (4VV21AI036)**, and **RAKESH R (4VV21AI039)** in partial fulfillment of the requirement for the completion of **VI semester in CSE(AI&ML)** of **Vidyavardhaka College of Engineering** during the academic year **2025–26**. 

It is certified that all corrections and suggestions indicated for Internal Assessment have been incorporated in this report. The report has been approved as it satisfies the academic requirements with respect to the Activity Based Assessment prescribed by the curriculum.

<br><br><br>

| Signature of the Guide | Signature of the HOD |
| :--- | :--- |
| **Dr. Sonali N M**<br>Assistant Professor<br>Dept. of CSE(AI&ML)<br>VVCE, Mysuru | **Head of the Department**<br>Dept. of CSE(AI&ML)<br>VVCE, Mysuru |

---

<div style="page-break-after: always;"></div>

## Table of Contents

| Section No. | Topic / Title | Page No. |
| :---: | :--- | :---: |
| **1** | **Introduction** | **4** |
| **2** | **Relevant Domain of Indian Knowledge System (IKS)** | **5** |
| **3** | **Use of the Knowledge in Present Day** | **6** |
| **4** | **Use of Artificial Intelligence for Knowledge Gained** | **8** |
| **5** | **Constraints of AI Applicable for Proposed Knowledge System** | **10** |
| **6** | **Mapping to Sustainable Development Goals (SDGs)** | **12** |
| **7** | **Conclusion** | **14** |

---

<div style="page-break-after: always;"></div>

# 1. INTRODUCTION

Artificial Intelligence (AI) and Large Language Models (LLMs) have demonstrated extraordinary natural language processing capabilities; however, their standard deployments suffer from two profound vulnerabilities: **unconstrained epistemic hallucination** (generating fluent assertions without verified textual grounding) and an **inability to engage in formal epistemic validation** (distinguishing justified true belief from plausible assumption). While contemporary Western epistemology frequently models belief justification through propositional logic and Bayesian updating, classical Indian civilization developed some of the world's most rigorous, analytical, and exhaustive frameworks of knowledge justification known collectively as **Pramāṇa-śāstra** (Epistemology and Theory of Knowledge).

This project, entitled **“AI for Vedic Epistemology: Grounded Epistemic Reasoning and Philosophical Life Guidance Using Classical Indian Knowledge Systems”**, bridges modern natural language computing with classical Indian epistemological systems. The system indexes over **4,283 verified Sanskrit passages** derived directly from the **SARIT (Search and Retrieval of Indic Texts)** open critical editions across five classical Darśanas (*Nyāya*, *Yoga*, *Vaiśeṣika*, *Mīmāṃsā*, and *Advaita Vedānta*), and synthesizes this formal scholastic corpus with a rich contextual archive of narrative wisdom from the *Purāṇas*, *Vālmīki Rāmāyaṇa*, *Mahābhārata*, *Upaniṣads*, *Yoga Vāsiṣṭha*, and *Bhagavad Gītā*.

Rather than allowing ungrounded generative AI models to fabricate quotes or attribute modern concepts anachronistically to ancient texts, this platform designs an architecture combining:
1. **Multi-Script Transliteration & Normalization** (ISO-15919, IAST, Devanāgarī, and SLP1) with Sandhi/Samāsa boundary awareness;
2. **Hybrid Dense-Sparse Information Retrieval** combining BM25 lexical ranking and dense transformer embeddings fused via Reciprocal Rank Fusion (RRF);
3. **Verbatim N-Gram Verification** to enforce zero-hallucination citation bounds;
4. **Multi-Theme Semantic Life Guidance** that maps modern human dilemmas (anxiety, burnout, family pressure, ethical choice) into classical philosophical solutions and motivating narrative exemplars.

By operationalizing classical Indian epistemic norms within an AI architecture, this project demonstrates how ancient Indian Knowledge Systems (IKS) provide robust, principled foundations for transparent, accountable, and ethically anchored artificial intelligence.

---

<div style="page-break-after: always;"></div>

# 2. RELEVANT DOMAIN OF INDIAN KNOWLEDGE SYSTEM (IKS)

The relevant domain of the Indian Knowledge System (IKS) underpinning this project is **Darśana-śāstra** (Classical Indian Philosophy), with specific operational focus on **Pramāṇa-vāda** (Epistemology), **Hetu-vidyā / Tarka** (Formal Logic and Dialectics), and **Dharma-nīti** (Applied Ethics and Narrative Wisdom).

### 2.1 The Architecture of Pramāṇas (Means of Valid Knowledge)
Classical Indian thought posits that human suffering (*duḥkha*) stems from fundamental ignorance (*avidyā* / *mithyā-jñāna*), and liberation or right living (*apavarga* / *niḥśreyasa*) is achieved through valid cognition (*pramā*). Cognition is valid only when generated through a legitimate *Pramāṇa*:

* **Pratyakṣa (Perception):** Immediate, non-erroneous cognition arising from the contact of sense faculties with their proper objects, free from mental projection (*avyapadeśyam avyabhicāri vyavasāyātmakam* - Nyāyasūtra 1.1.4).
* **Anumāna (Inference):** Formal inductive-deductive reasoning grounded in universal invariable concomitance (*vyāpti*) between an observed sign/mark (*liṅga* / *hetu*) and the unobserved predicate (*sādhya*), structured across the classical five-member syllogism (*pañcāvayava*).
* **Upamāna (Analogy / Comparison):** Knowledge of an unfamiliar object through cognition of its similarity (*sādṛśya*) to a known referent, bridging conceptual vocabularies.
* **Śabda (Authoritative Word / Testimony):** The utterance of a trustworthy authority (*āptopadeśaḥ śabdaḥ* - Nyāyasūtra 1.1.7). In our AI architecture, *Śabda* represents the indexed primary textual tradition, demanding that any claim made by the AI be traced verbatim to an authoritative primary source (*āpta*).
* **Arthāpatti (Postulation) & Anupalabdhi (Non-Apprehension):** Recognized in Mīmāṃsā and Advaita Vedānta for resolving apparent contradictions and apprehending negative epistemic facts.

### 2.2 The Nine Indexed Classical Treatises (SARIT Critical Corpus)
The computational backend indexes 9 foundational multi-layered treatises spanning primary *Sūtras*, *Bhāṣyas* (master commentaries), and *Ṭīkās* (sub-commentaries):
1. **Nyāyasūtra of Akṣapāda Gotama** (Foundational axioms of logic, epistemology, debate categories).
2. **Nyāyabhāṣya of Vātsyāyana Pakṣilasvāmin** (Authoritative ontological and epistemic commentary).
3. **Nyāyavārttika of Uddyotakara** (Rigorous dialectical defense against external epistemic objections).
4. **Pātañjala Yogasūtra** (Systematic phenomenology of consciousness and mental restraint: *citta-vṛtti-nirodha*).
5. **Yogabhāṣya of Vyāsa** (Master commentary detailing psychological kleśas, meditation, and equanimity).
6. **Vaiśeṣikasūtra of Kaṇāda** (Realist atomism, category ontology, and empirical observation).
7. **Śābarabhāṣya on the Mīmāṃsāsūtra of Jaimini** (Exegesis, semantics, sentence meaning, hermeneutics).
8. **Vidhiviveka of Maṇḍana Miśra** (Deontic logic, nature of duty, injunctive force of ethical injunctions).
9. **Brahmasūtra-Śaṅkarabhāṣya of Ādi Śaṅkarācārya** (Advaita Vedānta philosophy of non-dual consciousness and ontology).

### 2.3 The Narrative Epics and Purāṇic Wisdom
Complementing formal scholastic dialectics, the project integrates narrative ethics from the **Vālmīki Rāmāyaṇa**, **Mahābhārata**, **Bhagavad Gītā**, and classical **Purāṇas** (*Bhāgavata*, *Śiva*, *Viṣṇu*, *Mārkaṇḍeya*, *Skanda*, *Matsya*, *Vāmana*, and the *Upaniṣads*). These texts translate abstract philosophical pramāṇas into relatable human situations of crisis, courage, ethical dilemma, and resilience.

---

<div style="page-break-after: always;"></div>

# 3. USE OF THE KNOWLEDGE IN PRESENT DAY

In an age dominated by cognitive overload, social-media comparison, mental health fragility, and the proliferation of digital misinformation, the insights of classical Indian philosophy and Vedic epistemology are profoundly relevant:

### 3.1 Combatting the Epidemic of Algorithmic Misinformation
Contemporary information systems struggle with "hallucination", deepfakes, and unverified viral assertions. Indian Epistemology, through its rigorous framework of **Parīkṣā** (critical examination) and **Hetvābhāsa** (systematic identification of logical fallacies), offers a formalized intellectual immune system:
* It forces information consumers and algorithmic engines to ask: *By what pramāṇa is this statement known?* Is it direct observation (*pratyakṣa*), valid reasoning (*anumāna*), or unverified rumor masquerading as trustworthy testimony (*anāpta-śabda*)?

### 3.2 Mental Health, Cognitive Regulation, and Emotional Equilibrium
The psychological frameworks of Patañjali's Yoga and the Bhagavad Gītā provide direct non-pharmacological, cognitive-behavioral tools for present-day well-being:
* **Citta-vṛtti-nirodha & Cognitive Reframing:** Anxiety is recognized as the restless projection of the mind (*citta-vṛtti*) into unmanifested futures. By implementing the twin disciplines of **Abhyāsa** (continuous grounded effort in the present hour) and **Vairāgya** (letting go of psychological entitlement to external outcomes), students and professionals alleviate chronic performance anxiety.
* **Overcoming Comparison & Social Isolation:** Ancient concepts such as **Svadharma** (honoring one's individual constitution and unique developmental timeline rather than coveting another's curated life) serve as an antidote to modern workplace burnout and digital comparison.

### 3.3 Ethical Decision Making in Personal and Public Governance
Modern life presents constant conflicts of interest and moral ambiguities. Classical concepts such as **Dharma-saṅkaṭa** (moral dilemma between competing duties), as expounded in the *Mahābhārata* and *Vidhiviveka*, offer nuanced ethical roadmaps:
* Rather than imposing rigid, dogmatic rules, Indian thought emphasizes harm minimization (**Ahiṃsā**), objective truth (**Satya**), and non-cruelty (**Ānṛśaṃsya**), enabling leaders and individuals to make empathetic, high-integrity decisions under intense pressure.

---

<div style="page-break-after: always;"></div>

# 4. USE OF ARTIFICIAL INTELLIGENCE FOR KNOWLEDGE GAINED

This project designs a specialized, full-stack AI architecture that combines deterministic information retrieval with transformer-based deep learning, ensuring that the wealth of Indian knowledge is surfaced accurately, accessibly, and dynamically.

```
                      [ USER LIFE INQUIRY / PHILOSOPHICAL QUERY ]
                                           │
             ┌─────────────────────────────┴────────────────────────────┐
             ▼                                                          ▼
  [Safety & Crisis Guard]                                     [Query Normalizer]
  • Self-harm & distress detection                            • ISO-15919 / IAST / SLP1 / Devanāgarī
  • Immediate helpline triage                                 • Anglicised spelling expansion
             │                                                          │
             │                                            ┌─────────────┴─────────────┐
             │                                            ▼                           ▼
             │                                   [Sparse Lexical Engine]     [Dense Semantic Engine]
             │                                   • BM25 Index on 4,283       • sentence-transformers
             │                                     SARIT Critical Passages     (all-MiniLM-L6-v2)
             │                                            └─────────────┬─────────────┘
             │                                                          ▼
             │                                             [Reciprocal Rank Fusion (RRF)]
             │                                             • Hybrid Merging & Layer Gating
             │                                                          │
             │                                            ┌─────────────┴─────────────┐
             │                                            ▼                           ▼
             │                                  [Epistemic Synthesis]       [Multi-Theme Guidance]
             │                                  • Per-School Contrast       • 21 Life Situation Categories
             │                                  • Verbatim Citation Check   • 29 Scriptural Stories (Purāṇa/Epic)
             │                                  • Anti-Hallucination Gate   • Expressive Emotional TTS
             │                                            └─────────────┬─────────────┘
             └──────────────────────────────────────────────────────────┼──────────────────────────────┐
                                                                        ▼                              ▼
                                                           [FASTAPI JSON RESPONSE]        [REACT WEB INTERFACE]
```

### 4.1 Hybrid Multi-Modal Information Retrieval (Dense + Sparse Fusion)
1. **Multi-Script Normalization:** Sanskrit texts and user queries exist in diverse phonetic and orthographic forms (e.g., "pramana", "pramāṇa", "प्रमाण", "pramANa"). An Indic transliteration engine standardizes input across **IAST**, **Devanāgarī**, and **SLP1**, automatically expanding Anglicized colloquial queries.
2. **BM25 Lexical Retrieval:** Indexes 4,283 critical XML text units down to specific layer hierarchies (Layer 0: Sūtra, Layer 1: Bhāṣya, Layer 2: Ṭīkā), ensuring rapid exact keyword and phrase matching.
3. **Dense Semantic Vectors:** Utilizes normalized `sentence-transformers/all-MiniLM-L6-v2` dense embeddings to compute cosine similarity between natural-language life situations (e.g., "my partner cheated on me", "terrified of failing entrance exams") and philosophical themes.
4. **Reciprocal Rank Fusion (RRF):** Fuses sparse lexical scores and dense semantic vectors to ensure that results are neither purely literal nor superficially semantic:
   $$\text{RRF\_Score}(d) = \sum_{m \in \{\text{BM25}, \text{Dense}\}} \frac{1}{60 + \text{Rank}_m(d)}$$

### 4.2 Verbatim Passage Verification & Hallucination Prevention
To prevent generative AI from fabricating classical citations, every answer is passed through an **N-gram Citation Verifier**:
* If an AI synthesis claims a Sanskrit quote or attributes a principle to a specific treatise, the backend extracts character-level and word 4-grams and verifies them verbatim against the indexed SARIT database.
* Unverified claims are flagged, and if evidence falls below confidence thresholds, the system transparently issues an **Epistemic Abstention** (*"No verifiable primary textual evidence found in index"*), maintaining complete intellectual honesty.

### 4.3 Expressive, Emotion-Aware Audio Synthesis
To bridge traditional oral culture (*Śruti* / *Smṛti*) with modern accessibility, the frontend features an emotion-aware Web Speech synthesis pipeline:
* Implements dynamic **per-sentence prosody modulation**, adjusting speech rate, pitch, and inter-sentence pauses based on rhetorical function:
  * **Empathy:** Slower, warm, soothing tone (Rate: 0.85, Pitch: 0.98).
  * **Narrative Storytelling:** Dynamic, engaging cadence with rising hooks and resonant morals.
  * **Sacred Sanskrit Verses:** Reverent, solemn, dignified delivery (Rate: 0.82, Pitch: 0.93).
  * **Motivational Action:** Invigorating, bright, uplifting call to action (Rate: 0.95, Pitch: 1.08).
* Employs phonetic pre-processing to ensure seamless pronunciation of Sanskrit names and philosophical terms across browser TTS engines.

---

<div style="page-break-after: always;"></div>

# 5. CONSTRAINTS OF AI APPLICABLE FOR PROPOSED KNOWLEDGE SYSTEM

Deploying Artificial Intelligence in the domain of classical sacred and epistemological heritage involves unique technical, linguistic, and philosophical constraints:

### 5.1 Linguistic and Hermeneutic Constraints of Sanskrit
* **Complex Morphological Compounding (Samāsa & Sandhi):** Sanskrit is a highly synthetic, inflected language where individual compound words can span entire clauses, and euphonic sound junctions (*sandhi*) obscure word boundaries. Standard whitespace-based tokenizers fail to segment compound terms properly, requiring custom transliteration mappings and phonetic stem approximations.
* **Polysemy and Context-Dependent Semantics:** Classical terms possess radically different technical definitions across traditions. For example, the term **Prakṛti** signifies atomic physical nature in *Sāṅkhya-Yoga*, yet functions as linguistic base morphology in *Vyākaraṇa* (grammar). Modern generative models trained on generic web crawls frequently conflate these subtle technical distinctions without domain-specific knowledge gating.

### 5.2 Epistemic and Computational Constraints of LLMs
* **The Illusion of Fluency (Hallucination):** Standard LLMs are probabilistic sequence predictors optimized for syntactic plausibility rather than ontological truth. When asked about ancient texts, standard LLMs habitually invent plausible-sounding Sanskrit verses, non-existent chapters, or misattribute quotes across centuries. Our architecture counters this by restricting authoritative answers to verified database passages.
* **Anachronistic Modern Projections:** Contemporary popular media often falsely projects 21st-century scientific concepts (such as "quantum physics", "subatomic lasers", or "relativity") onto ancient poetic verses. The system strictly incorporates an **Anachronism Filter** to prevent modern scientific claims from being inappropriately retrofitted into ancient epistemological texts.

### 5.3 Ethical and Safety Boundaries
* **Crisis Safety vs. Philosophical Discourse:** When a user is in acute emotional crisis, experiencing suicidal ideation, or in physical danger, philosophical lectures or ancient narratives are fundamentally inappropriate. The system incorporates hard-coded **Safety Guardrails** that prioritize human life, immediately displaying accredited crisis helplines (*Tele-MANAS*, *Vandrevala Foundation*, *AASRA*) and compassionate human assistance.

---

<div style="page-break-after: always;"></div>

# 6. MAPPING TO SUSTAINABLE DEVELOPMENT GOALS (SDGs)

The United Nations Sustainable Development Goals (SDGs) represent a global blueprint for dignity, peace, and prosperity. This project directly maps to and advances three key SDGs:

```
┌────────────────────────────────────────────────────────────────────────────┐
│                  SUSTAINABLE DEVELOPMENT GOALS ALIGNMENT                   │
├──────────────────────┬──────────────────────┬──────────────────────────────┤
│       SDG 3          │        SDG 4         │           SDG 16             │
│ GOOD HEALTH &        │ QUALITY EDUCATION    │ PEACE, JUSTICE &             │
│ WELL-BEING           │                      │ STRONG INSTITUTIONS          │
│                      │                      │                              │
│ • Mental health      │ • Democratized open  │ • Epistemic accountability   │
│   resilience         │   access to IKS      │ • Zero-hallucination truth   │
│ • Mind-regulation    │ • Multi-script       │ • Ethical discernment &      │
│   counseling         │   classical study    │   truthful communication     │
└──────────────────────┴──────────────────────┴──────────────────────────────┘
```

### 6.1 SDG 3: Good Health and Well-Being (Target 3.4)
* **Target 3.4:** *Reduce premature mortality from non-communicable diseases through prevention and treatment and promote mental health and well-being.*
* **Project Contribution:** Modern mental health burdens (anxiety, chronic stress, emotional burnout, loneliness) are addressed through the validated psychological frameworks of *Yoga* and *Vedānta*. By providing 24/7 accessible, empathetic cognitive grounding, guided breathing (*Prāṇāyāma*), and motivating scriptural narratives, the system acts as a preventative mental health companion that fosters inner resilience.

### 6.2 SDG 4: Quality Education (Targets 4.3 & 4.7)
* **Target 4.7:** *Ensure that all learners acquire knowledge and skills needed to appreciate cultural diversity and human contribution to sustainable development.*
* **Project Contribution:** Ancient philosophical texts have long been locked behind scholarly paywalls, rare archival manuscripts, or dense linguistic barriers. This system democratizes access to Indian Knowledge Systems (IKS) by providing instant, multi-script (IAST, Devanāgarī, SLP1), verbatim-verified educational access for students, researchers, and citizens worldwide, directly aligning with India’s **National Education Policy (NEP 2020)** mandates on IKS integration.

### 6.3 SDG 16: Peace, Justice, and Strong Institutions (Target 16.10)
* **Target 16.10:** *Ensure public access to information and protect fundamental freedoms, in accordance with national legislation and international agreements.*
* **Project Contribution:** By pioneering **anti-hallucination verification algorithms** that mandate primary textual evidence (*Śabda-pramāṇa*) for any factual claim, this research establishes institutional models for transparent, accountable, and truth-preserving artificial intelligence in the public domain.

---

<div style="page-break-after: always;"></div>

# 7. CONCLUSION

The project **“AI for Vedic Epistemology: Grounded Epistemic Reasoning and Philosophical Life Guidance Using Classical Indian Knowledge Systems”** establishes a novel computational bridge between classical Indian intellectual heritage and contemporary machine learning. By operationalizing the formal criteria of **Pramāṇa-śāstra**, the research demonstrates that artificial intelligence systems can be designed with verified transparency, intellectual humility, and zero ungrounded hallucination.

### Key Technical Achievements:
1. **End-to-End Scholastic Architecture:** Successfully ingested, normalized, and indexed **4,283 verified critical edition passages** from 9 foundational treatises across 5 classical Darśanas, enabling fine-grained layer retrieval across Sūtras, Bhāṣyas, and Ṭīkās.
2. **Hybrid Semantic-Lexical Precision:** Combined BM25 sparse keyword matching with dense sentence-transformer embeddings via Reciprocal Rank Fusion, achieving 100% test accuracy across diverse natural-language human dilemmas and tradition queries.
3. **Multi-Tradition Scriptural Enrichment:** Integrated a comprehensive library of **29 scriptural stories and sacred verses** spanning the *Purāṇas* (*Bhāgavata*, *Śiva*, *Viṣṇu*, *Mārkaṇḍeya*, *Matsya*, *Skanda*, *Vāmana*), the *Itihāsas* (*Vālmīki Rāmāyaṇa*, *Mahābhārata*), the *Upaniṣads*, and the *Bhagavad Gītā*.
4. **Human-Centered Affective Interaction:** Delivered a responsive web interface equipped with dynamic 4-7-8 *Prāṇāyāma* breathing modules, actionable ethical checklists, and an emotion-aware multi-prosody text-to-speech narration system.

In conclusion, this project illustrates that the classical Indian Knowledge System is not a static relic of the past, but a living, highly sophisticated science of knowledge and human life. When synthesized thoughtfully with artificial intelligence, it empowers modern society with technological solutions that are not only computationally advanced, but deeply ethical, compassionate, and grounded in truth.

---
