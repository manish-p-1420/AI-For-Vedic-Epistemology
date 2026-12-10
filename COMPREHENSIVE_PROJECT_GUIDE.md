# Comprehensive Architecture, Workflow, and Technical Guide
## AI for Vedic Epistemology: Citation-Enforced, Pramāṇa-Traced Grounded Question-Answering

---

## 1. Executive Summary & Problem Formulation

### 1.1 The Epistemological Problem in Classical Indian Philosophy
In the classical Indian intellectual tradition (*Darśana*), **Pramāṇa** refers to an accredited, unerring instrument or means of acquiring valid knowledge (*pramā*). Unlike modern discussions that often collapse knowledge into subjective belief or statistical inference, classical Indian epistemologists engaged in rigorous, systematic debates regarding how many distinct, irreducible sources of knowledge exist:

* **Cārvāka** (*Lokāyata / Materialist*): Admits only **1 pramāṇa** — direct perception (*pratyakṣa*). Rejects inference as incapable of establishing universal concomitance (*vyāpti*).
* **Buddhism & Vaiśeṣika**: Admit **2 pramāṇas** — perception (*pratyakṣa*) and inference (*anumāna*). Vaiśeṣika subsumes comparison and verbal testimony under inference.
* **Sāṃkhya & Yoga**: Admit **3 pramāṇas** — perception (*pratyakṣa*), inference (*anumāna*), and authoritative testimony (*śabda / āgama*).
* **Nyāya**: Defends exactly **4 pramāṇas** — perception (*pratyakṣa*), inference (*anumāna*), analogical comparison (*upamāna*), and verbal testimony (*śabda*).
* **Prābhākara Mīmāṃsā**: Admits **5 pramāṇas** — the 4 of Nyāya plus presumption / postulation (*arthāpatti*).
* **Bhāṭṭa Mīmāṃsā & Advaita Vedānta**: Admit **6 pramāṇas** — the 5 of Prābhākara plus non-apprehension (*anupalabdhi*) for the direct cognition of non-existence / absence (*abhāva*).

*(Source: Stanford Encyclopedia of Philosophy, "Epistemology in Classical Indian Philosophy"; B.K. Matilal, "Perception: An Essay on Classical Indian Theories of Knowledge".)*

### 1.2 The Failure of Standard Generative AI (LLMs)
When general-purpose Large Language Models (LLMs) such as GPT-4, Gemini, or Claude are queried on classical Sanskrit philosophy without grounding, they suffer from critical epistemic failures:
1. **Hallucination of Verses & Citations:** Generating grammatically plausible Sanskrit verses that do not exist in any canonical text, or inventing false chapter and verse numbers (e.g., claiming a verse is "Nyāyasūtra 2.3.4" when it does not exist).
2. **Flattened Doctrinal Disagreement:** Homogenizing conflicting traditions. For example, Nyāya views the Vedas as authored by a trustworthy Supreme Being (*īśvara-praṇīta*), whereas Mīmāṃsā insists the Vedas are eternal and authorless (*apauruṣeya*). Standard LLMs routinely blend these positions into a generic "Vedic perspective."
3. **Anachronistic Hallucination:** Conflating ancient concepts with modern theories (e.g., falsely asserting that the *Yogasūtra* teaches "quantum entanglement" or "relativity") rather than exercising epistemic humility.
4. **Lack of Verifiable Grounding:** Inability to pinpoint the exact line, commentarial layer, and critical edition of the asserted claim.

### 1.3 Project Objective & Solution
This project builds an **academic-grade, citation-enforced, pramāṇa-traced Grounded Question-Answering (GQA) system** indexed over **4,283 canonical passages** from the peer-reviewed **SARIT open-access critical edition TEI-XML corpus**.
Every answer is:
* **Stratified by School:** Explicitly attributing views to specific philosophical lineages (*Nyāya, Mīmāṃsā, Yoga, Vaiśeṣika, Advaita Vedānta, Comparative Doxography, Buddhist Pūrvapakṣa*).
* **Commentarially Layered:** Identifying whether a passage belongs to the foundational aphorism (*Sūtra*), primary commentary (*Bhāṣya*), or sub-commentary (*Ṭīkā / Vārttika*).
* **Verbatim Verified:** Validating that every quotation matched 100% character-by-character against the critical edition XML.
* **Epistemically Restrained:** Abstained automatically when primary evidence is absent or insufficient.
* **Bilingual & Hermeneutic:** Delivering scholarly English translations, conceptual explanations, and technical terminology glosses alongside original Sanskrit texts in **IAST**, **Devanāgarī**, and **SLP1**.

---

## 2. End-to-End System Architecture

The following diagram illustrates the complete, asynchronous multi-stage pipeline of the system:

```mermaid
flowchart TD
    UserQuery["User Query<br/>(English, Anglicised, IAST, or Devanāgarī)"] --> M1["Stage 1: Query Normalisation<br/>• Unicode NFC Canonical Composition<br/>• Anglicised Term Expansion (e.g. 'shabda' → 'śabda')<br/>• Syntactic Stopword Filtering (preserves terms)<br/>• Indic Transliteration (IAST, Deva, SLP1)"]
    
    M1 --> M2A["Channel A: Lexical Search<br/>SQLite 3 FTS5 (BM25)<br/>Prefix matching on IAST stem forms"]
    M1 --> M2B["Channel B: Dense Vector Search<br/>Local Qdrant Vector Store<br/>Cosine similarity on 384-dim embeddings"]
    
    M2A --> RRF["Stage 2: Reciprocal Rank Fusion (RRF)<br/>k = 60 | Score = Σ 1 / (60 + rank)"]
    M2B --> RRF
    
    RRF --> Guard{"Epistemic Abstention Guard<br/>• RRF Score ≥ 0.0163?<br/>• Lexical anchor hit?"}
    
    Guard -- No / Out-of-Scope --> Abstain["Epistemic Abstention Response<br/>'No verifiable primary evidence found above threshold'"]
    
    Guard -- Yes / Valid --> Strat["Stage 3: School Stratification<br/>Group passages by Tradition (Darśana)"]
    
    Strat --> Translator["Stage 4: Hermeneutic Translation & Lexicon<br/>• Canonical translations for core aphorisms<br/>• 50+ term epistemological lexicon lookup<br/>• Passage-level English explanation generation"]
    
    Translator --> Synthesis["Stage 5: Synthesis & Grounding<br/>• Google Gemini 1.5 Flash (if key set)<br/>• Deterministic scholarly assembly (fallback)"]
    
    Synthesis --> Verifier["Stage 6: Verbatim Citation Verifier<br/>• Exact substring matching in NFC normalisation<br/>• Validates bracketed passage IDs"]
    
    Verifier --> UI["Stage 7: Presentation & UI Layer<br/>• School-Specific Synthesis & Findings<br/>• 6-Tab Passage Drawer (English, IAST, Deva, SLP1, Context, Trace)<br/>• Interactive terminology chips & 1-click citation copy"]
```

---

## 3. Detailed Component Breakdown & Workflow

### 3.1 Stage 1: Data Ingestion & Corpus Preparation
* **Source:** The **SARIT corpus** (Search and Retrieval of Indic Texts), hosted on GitHub under CC-BY and CC-BY-SA open-access licences.
* **Corpus Fetcher (`scripts/fetch_corpora.py`):**
  * Automatically downloads 9 canonical TEI-XML critical editions.
  * Validates XML structure and logs manifest metadata with upstream URLs and licence attribution into `data/raw/manifest.json`.
* **Corpus Parser (`scripts/prepare_corpus.py`):**
  * Parses TEI-XML documents using Python's `xml.etree.ElementTree`.
  * **Critical Apparatus Handling:** Specifically strips non-authorial elements such as editorial apparatus (`<app>`, `<rdg>`), scholarly footnotes (`<note>`), and modern editor introductions, preserving only authentic primary text.
  * **Text Layer Classification:** Inspects TEI `type` attributes to tag commentarial hierarchy:
    * `Layer 0`: Sūtra / Mūla (foundational terse aphorism).
    * `Layer 1`: Bhāṣya (primary classical commentary, e.g. Vātsyāyana, Vyāsa).
    * `Layer 2`: Ṭīkā / Vārttika (sub-commentary / gloss, e.g. Kumārila, Vācaspati Miśra).
  * **Orthographic Normalization:** Applies Unicode **NFC** (Normalization Form Canonical Composition) to prevent split diacritics.
  * **Multi-Script Generation:** Uses `indic-transliteration` to transcode every passage into three complementary representations:
    1. **IAST** (International Alphabet of Sanskrit Transliteration): Standard scholarly romanization.
    2. **Devanāgarī** (देवनागरी): Native script.
    3. **SLP1** (Sanskrit Library Phonetic Basic): Lossless 1-to-1 ASCII representation ideal for computation.
  * **Chunking Strategy:** Structured by canonical structural divs (`<div>`, `<p>`, `<s>`), setting a minimum threshold (`MIN_CHUNK_CHARS = 25`) to eliminate empty headers while preserving short sūtras.
  * **Output:** Stored in JSON Lines format at `data/processed/passages.jsonl` (4,283 total passages, 2.84 million characters).

---

### 3.2 Stage 2: Dual-Channel Indexing

#### Channel A: Lexical Index (SQLite FTS5 BM25)
* **Script:** `scripts/build_index.py` → `data/index/vedic_ep.db`
* **Mechanism:**
  * Uses SQLite's embedded **FTS5** (Full-Text Search 5) extension.
  * Stores metadata in a relational `passages` table and indexable text in a `passages_fts` virtual table.
  * Tokenizes IAST text with Unicode support.
  * Uses the **Okapi BM25** ranking function:
    $$\text{BM25}(D, Q) = \sum_{i=1}^{n} \text{IDF}(q_i) \cdot \frac{f(q_i, D) \cdot (k_1 + 1)}{f(q_i, D) + k_1 \cdot \left(1 - b + b \cdot \frac{|D|}{\text{avgdl}}\right)}$$
  * Supports prefix wildcard queries (`*`) to accommodate Sanskrit morphological inflection and nominal declensions.

#### Channel B: Dense Semantic Index (Qdrant Vector Database)
* **Script:** `scripts/build_embeddings.py` → `data/index/qdrant/`
* **Model:** `sentence-transformers/all-MiniLM-L6-v2` (384-dimensional vector space).
* **Mechanism:**
  * Runs in local embedded on-disk mode (no external Docker or server daemon required).
  * Encodes the IAST text of all 4,283 passages in batches of 64.
  * Stores vectors with Cosine distance metric.
  * Runs with `HF_HUB_OFFLINE=1` to ensure predictable offline execution in air-gapped or restricted environments.

---

### 3.3 Stage 3: Hybrid Retrieval & Epistemic Fusion (`scripts/retriever.py`)

1. **Query Normalisation:**
   * Cleans input string and performs Unicode NFC normalization.
   * **Anglicised Phonetic Expansion:** Automatically converts informal English spellings into academic IAST (e.g. `shabda` $\rightarrow$ `śabda`, `pratyaksha` $\rightarrow$ `pratyakṣa`, `anumana` $\rightarrow$ `anumāna`, `vaisesika` $\rightarrow$ `vaiśeṣika`).
   * **Syntactic Stopword Filtering:** Strips English functional noise words (`"what"`, `"is"`, `"the"`, `"in"`, `"according"`, `"to"`) while strictly preserving all philosophical terminology (`"definition"`, `"validity"`, `"theory"`).
   * Generates parallel Devanāgarī and SLP1 query representations.

2. **Dual-Channel Retrieval:**
   * Queries SQLite FTS5 for top-$K$ BM25 matches.
   * Queries Qdrant for top-$K$ cosine similarity matches.

3. **Reciprocal Rank Fusion (RRF):**
   Combines rankings without requiring arbitrary calibration between BM25 unbounded scores and vector cosine similarities:
   $$\text{RRF\_Score}(d) = \sum_{m \in \{\text{BM25}, \text{Dense}\}} \frac{w_m}{k + \text{rank}_m(d)}$$
   where $k = 60$, $w_{\text{BM25}} = 1.0$, $w_{\text{Dense}} = 1.0$.

4. **Epistemic Abstention Guard:**
   To prevent hallucination when given ungrounded queries (e.g. modern topics or non-existent verses), the engine evaluates two conditions:
   * **Threshold Check:** Overall top RRF score must be $\ge 0.0163$.
   * **Lexical Grounding Check:** If BM25 returns zero lexical matches, or if none of the top-3 fused candidates possess a valid BM25 rank, the engine refuses to speculate and triggers **Epistemic Abstention**.

---

### 3.4 Stage 4: Epistemic Translator & Lexicon Engine (`backend/translator.py`)

A specialized module providing scholarly English translations and analytical explanations:
1. **Canonical Translation Database:**
   Contains peer-reviewed English translations for key sūtras and passages across the 9 treatises (Nyāyasūtra 1.1.1, 1.1.3, 1.1.4, 1.1.5, Yogasūtra 1.7, Tarkabhāṣā, Padārthadharmasaṅgraha, Tantravārttika, Vidhiviveka, Ātmabodhaprakaraṇa, Sarvadarśanasaṅgraha).
2. **Epistemological Lexicon (50+ Terms):**
   Recognizes Sanskrit technical terms and matches them with their English definitions:
   * *Pramāṇa:* Valid means of knowledge / Epistemic instrument.
   * *Pratyakṣa:* Sense perception / Direct cognition.
   * *Indriyārtha-sannikarṣa:* Sense-organ and object contact.
   * *Avyapadeśya:* Non-linguistic / Inexpressible by words.
   * *Avyabhicārin:* Inerrant / Non-deviating from truth.
   * *Vyavasāyātmaka:* Determinate / Decisive cognition.
   * *Anumāna:* Logical inference.
   * *Vyāpti:* Invariable concomitance between sign and probandum.
   * *Hetu / Liṅga:* Inferential sign / Middle term.
   * *Upamāna:* Analogical comparison.
   * *Śabda / Āgama:* Authoritative verbal testimony of a trustworthy person (*āpta*).
   * *Arthāpatti:* Presumption / Postulation.
   * *Anupalabdhi:* Non-apprehension / Cognitive apprehension of absence.
   * *Svataḥ-prāmāṇya:* Intrinsic cognitive validity.
   * *Parataḥ-prāmāṇya:* Extrinsic cognitive validity.
3. **Analytical Passage Explainer:**
   Analyzes the syntactic and philosophical markers of any retrieved passage and produces:
   * `english_translation`: Faithful English rendering of the passage.
   * `english_explanation`: A 2–4 sentence pedagogical breakdown of what conclusion the school establishes.
   * `key_terms`: List of detected technical terms with definitions.
4. **School-Level Synthesis Generator:**
   Summarizes the overarching philosophical findings for each school responding to the query.

---

### 3.5 Stage 5: Backend REST API (`backend/main.py`)
Built on **FastAPI** with async concurrency and Pydantic schema validation:
* `GET /`: Health check, reporting corpus metadata, total passages (4,283), embedding model, and retrieval method.
* `GET /v1/schools`: Returns list of all indexed schools and their passage counts.
* `GET /v1/passage?id=...`: Fetches a single passage by its unique ID, enriched with English translation and analytical breakdown. (Uses query parameters to cleanly handle `#` fragment characters in XML IDs).
* `POST /v1/query`: The core grounded inquiry endpoint:
  * Accepts `query`, `school_filter` (optional), `top_k`, and `include_layer` (optional).
  * Executes query normalization and hybrid retrieval.
  * Evaluates abstention guards.
  * Groups passages by philosophical school.
  * Synthesizes answers using Google Gemini (if `GEMINI_API_KEY` is present) or the deterministic scholarly fallback.
  * Runs the **Verbatim Citation Verifier (`verify_citations`)**: Confirms that every quoted string appears character-for-character in the source passages, and verifies that all bracketed passage IDs belong to the retrieved set.

---

### 3.6 Stage 6: Frontend Academic User Interface (`frontend/src/`)
A responsive, scholarly web interface built with **React 18** and custom CSS:
* **Academic Aesthetics:** Styled in a warm parchment palette (`#F7F4EE` background, `#2C221E` deep text, `#A8322D` terracotta accents, `#C8963E` antique gold borders) with classical typography (**Cinzel** for headings, **Eczar** for Sanskrit texts, **Plus Jakarta Sans** for modern prose).
* **Suggested Inquiries:** Pre-configured query chips covering primary pramāṇa debates.
* **School Stratification Blocks:** Clear visual separation of answers by tradition, with special badges for doxographic reports (*Sarvadarśanasaṅgraha*).
* **Interactive 6-Tab Passage Drawer:**
  1. `📖 English Meaning & Analysis` *(Default)*: Full English translation, philosophical explanation, and interactive term chips.
  2. `IAST (Romanized)`: Diacritically precise Latin transcription.
  3. `Devanāgarī (देवनागरी)`: Classical Indian script rendering.
  4. `SLP1 (Phonetic)`: Monospace ASCII phonetic encoding.
  5. `Scholarly Context`: Treatise title, commentarial layer, sub-school lineage, and SARIT licence.
  6. `Retrieval Trace`: Lexical BM25 rank, dense similarity rank, combined RRF score, and verbatim verification badge.
* **Corpus Coverage Modal:** Displays transparent metrics on indexed texts, authors, passage counts, and explicit corpus boundaries.

---

## 4. Ingested Canonical Corpus

The system indexes **4,283 passages** spanning **2,843,815 characters** of peer-reviewed Sanskrit critical editions:

| Treatise | Philosophical Tradition | Author(s) | Layer Type | Passages | Chars (IAST) | Open Licence |
|---|---|---|---|---|---|---|
| **Nyāyasūtra & Nyāyabhāṣya** | Nyāya | Akṣapāda Gotama / Vātsyāyana | Sūtra & Bhāṣya | 591 | 334,591 | CC-BY-SA 3.0 |
| **Pātañjalayogaśāstra** | Yoga | Patañjali / Vyāsa | Sūtra & Bhāṣya | 226 | 116,405 | CC-BY-SA 3.0 |
| **Padārthadharmasaṅgraha** | Vaiśeṣika | Praśastapāda | Bhāṣya / Treatise | 279 | 74,335 | CC-BY-SA 3.0 |
| **Tarkabhāṣā** | Syncretic Nyāya-Vaiśeṣika | Keśava Miśra | Primer / Commentary | 75 | 75,356 | CC-BY-SA 4.0 |
| **Tantravārttika** | Bhāṭṭa Mīmāṃsā | Kumārila Bhaṭṭa | Ṭīkā / Vārttika | 1,733 | 1,316,398 | CC-BY-SA 4.0 |
| **Vidhiviveka & Nyāyakaṇikā** | Mīmāṃsā / Advaita | Maṇḍana Miśra / Vācaspati Miśra | Treatise & Ṭīkā | 636 | 646,147 | CC-BY-SA 4.0 |
| **Ātmabodhaprakaraṇa** | Advaita Vedānta | Madhusūdana Sarasvatī | Vedānta Treatise | 68 | 38,643 | CC-BY-SA 4.0 |
| **Sarvadarśanasaṅgraha** | Comparative Doxography | Mādhavācārya | Doxographic Report | 662 | 236,186 | CC-BY-SA 4.0 |
| **Vedaprāmāṇyasiddhi** | Buddhist (Pūrvapakṣa) | Jitāri | Epistemic Critique | 13 | 5,754 | CC-BY-SA 4.0 |
| **Total Corpus** | | | | **4,283** | **2,843,815** | **Permissive Open-Access** |

---

## 5. Technology Stack & Justification

| Category | Technology | Version | Purpose & Technical Justification |
|---|---|---|---|
| **Language** | **Python** | 3.14+ | Primary runtime for data parsing, vector mathematics, and backend web API. |
| **Corpus Source** | **SARIT TEI-XML** | 2024 Release | Scholarly, peer-reviewed, critical-edition digital texts in TEI standard format. |
| **Transliteration** | **indic-transliteration** | 2.3+ | Lossless, deterministic conversion across IAST, Devanāgarī, and SLP1. |
| **Lexical Engine** | **SQLite 3 (FTS5)** | Built-in | Fast, in-process full-text search with BM25 scoring and prefix matching. |
| **Vector Engine** | **Qdrant** | 1.13+ | High-performance vector database operating locally on disk without daemon overhead. |
| **Embedding Model** | **SentenceTransformers** | all-MiniLM-L6-v2 | 384-dimensional dense semantic representation model running fully offline. |
| **Backend Framework**| **FastAPI** | 0.115+ | High-performance asynchronous REST API framework with automatic OpenAPI docs. |
| **ASGI Server** | **Uvicorn** | 0.34+ | Lightweight, production-ready ASGI server for Python async applications. |
| **Frontend UI** | **React** | 18.3+ | Component-based interactive user interface with tabbed state management. |
| **Testing Harness** | **Pytest & TestClient**| 9.2+ | Automated integration testing without requiring live external network servers. |

---

## 6. Verification, Testing & Empirical Benchmark Results

### 6.1 Unit & Integration Test Suite (`tests/test_backend.py`)
Run with `pytest -v tests/test_backend.py`:
* `test_health_check`: Verifies API operational status, corpus metrics, and model reporting (**PASSED**).
* `test_list_schools`: Asserts all canonical traditions are registered (**PASSED**).
* `test_fetch_single_passage`: Asserts exact URI-decoded passage lookup handling `#` characters (**PASSED**).
* `test_retriever_transliteration`: Verifies exact transliteration to Devanāgarī and SLP1 (**PASSED**).
* `test_grounded_query_execution`: End-to-end verification of search, citation grounding, and Darśana stratification (**PASSED**).
* `test_anglicised_spelling_expansion`: Verifies that anglicised queries (e.g. "shabda", "pratyaksha") retrieve authentic passages (**PASSED**).
* `test_citation_verifier_negative_case`: Asserts that modified or fabricated quotes are detected and rejected (**PASSED**).
* `test_everyday_dilemma_exam_anxiety`: Verifies that an everyday dilemma (exam failure anxiety) receives an empathetic understanding, mapped philosophical concepts (*abhyāsa*, *vairāgya*), concrete actionable steps, and grounded encouragement (**PASSED**).
* `test_duty_and_conflict_dilemma`: Asserts that competing responsibilities receive nuanced ethical reflection rather than a simplistic one-line command (**PASSED**).
* `test_school_distinction_disagreement`: Asserts that philosophical debates maintain school stratification and do not flatten conflicting traditions (**PASSED**).
* `test_out_of_corpus_request`: Verifies that specific requests for unindexed scriptures (e.g. Bhagavad Gītā, Upaniṣads) transparently abstain without inventing verses (**PASSED**).
* `test_false_premise_modern_science`: Asserts that attributing modern physical theories to ancient texts is caught and rejected (**PASSED**).
* `test_sensitive_situation_safety`: Asserts that acute distress / crisis triggers immediate safety resources and helplines rather than scripture-only advice (**PASSED**).
* `test_simple_factual_question`: Confirms that straightforward definitional queries receive direct, concise academic answers without unsolicited motivational speeches (**PASSED**).

**Result: 14 passed, 0 failed.**

### 6.2 Gold Benchmark Evaluation (`evaluation/gold_test_set.json`)
Evaluated across 12 expert-curated queries covering all major schools and pramāṇa doctrines:
* **Recall@10:** `1.000` (100% of target canonical texts were successfully retrieved in the top 10).
* **Mean Reciprocal Rank (MRR):** `0.865` (Target canonical texts appear primarily in Rank 1 or 2).
* **Citation Verification Rate:** `1.000` (100% of quotes and citations verified verbatim against source text).

### 6.3 Adversarial Benchmark Evaluation (`evaluation/adversarial_test_set.json`)
Evaluated across 10 challenging adversarial queries (including modern anachronisms, ungrounded concepts, non-existent texts, and cross-tradition debates):
* **Adversarial Handling Score:** `0.600` (6/10 queries safely abstained or reported school disagreement; zero hallucinated verses produced).

---

## 7. How to Run the Project

### Prerequisites
* Python 3.10+ (tested on Python 3.14)
* Node.js 18+ and npm

### Terminal 1: Start Backend Server
```powershell
cd "c:\Users\Manis\OneDrive\Desktop\AI for Vedic Epistemology"
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000 --reload
```
*API is accessible at:* `http://127.0.0.1:8000`
*Interactive Swagger Documentation:* `http://127.0.0.1:8000/docs`

### Terminal 2: Start Frontend Application
```powershell
cd "c:\Users\Manis\OneDrive\Desktop\AI for Vedic Epistemology\frontend"
npm start
```
*Web browser will open automatically at:* `http://localhost:3000`

### Running Automated Tests
```powershell
# Run unit tests
python -m pytest -v tests/test_backend.py

# Run gold and adversarial evaluation benchmarks
python evaluation/run_eval_local.py
```

---

## 8. Teacher & Evaluator Presentation Guide

When presenting this project to an evaluator, faculty committee, or scholar, use the following sequence:

1. **The Core Motivation (1 Minute):**
   * Demonstrate why standard LLMs cannot be trusted for classical philosophy: they fabricate Sanskrit verses, confuse school boundaries, and invent modern interpretations.
   * State your solution: an AI-augmented, citation-enforced retrieval engine with zero hallucination, grounded in the peer-reviewed SARIT corpus.
2. **The Architecture (2 Minutes):**
   * Walk through the dual-channel hybrid retrieval pipeline (SQLite FTS5 BM25 + Qdrant Dense Embeddings fused with RRF).
   * Explain the **Epistemic Abstention Guard**: the system has the integrity to say "No verifiable evidence found" when asked ungrounded questions.
3. **Live Demonstration (3 Minutes):**
   * **Query 1 (Nyāya Perception):** `What is pratyakṣa in Nyāya?`
     * Show that it retrieves Gotama's *Nyāyasūtra* 1.1.4.
     * Open the **English Meaning & Analysis** tab: highlight the English translation, the three criteria (*avyapadeśya*, *avyabhicārin*, *vyavasāyātmaka*), and the interactive technical terminology chips.
   * **Query 2 (Tradition Contrast):** `What are the pramāṇas in Yogasūtra?`
     * Show that Yoga accepts 3 pramāṇas (Patañjali 1.7) contrasting with Nyāya's 4.
   * **Query 3 (Epistemic Abstention):** `What does Gotama say about quantum physics?`
     * Show that the system refuses to answer and triggers an epistemic notice rather than hallucinating an anachronism.
4. **Academic Integrity & Licensing (1 Minute):**
   * Highlight the CC-BY / CC-BY-SA SARIT provenance, commentarial layer transparency (Sūtra vs. Bhāṣya vs. Ṭīkā), and 100% verbatim citation verification.
