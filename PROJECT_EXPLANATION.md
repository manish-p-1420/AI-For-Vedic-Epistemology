# AI for Vedic Epistemology: Architectural & Workflow Documentation

---

## 1. Project Overview & Epistemological Context

### 1.1 The Epistemic Problem
In classical Indian philosophy (*Darśana*), **Pramāṇa** denotes an accredited means of acquiring valid knowledge (*pramā*). Classical traditions debate both the count and nature of knowledge sources:
- **Cārvāka** (*nāstika*): 1 pramāṇa (pratyakṣa).
- **Buddhism & Vaiśeṣika**: 2 pramāṇas (pratyakṣa, anumāna).
- **Sāṃkhya & Yoga**: 3 pramāṇas (pratyakṣa, anumāna, śabda/āgama).
- **Nyāya**: 4 pramāṇas (pratyakṣa, anumāna, upamāna, śabda).
- **Prābhākara Mīmāṃsā**: 5 pramāṇas (+ arthāpatti).
- **Bhāṭṭa Mīmāṃsā & Advaita Vedānta**: 6 pramāṇas (+ anupalabdhi).

*(Source: Stanford Encyclopedia of Philosophy, "Epistemology in Classical Indian Philosophy".)*

Standard generative AI systems typically suffer from:
1. **Citation Hallucination:** Fabricating non-existent Sanskrit verses or attribution numbers.
2. **Flattened Disagreement:** Blending distinct schools (e.g. Nyāya's divine author of the Veda vs. Mīmāṃsā's authorless *apauruṣeya* Veda) into generic responses.
3. **Anachronistic Hallucination:** Inventing modern interpretations (e.g. quantum mechanics) within ancient texts rather than abstaining.

### 1.2 System Scope
The system focuses on **epistemological inquiry into pramāṇa across open-access classical Sanskrit treatises**. It does not claim to index the entire Vedic canon (Saṃhitās, Brāhmaṇas, and Upaniṣads are currently out of this corpus slice), but rather the foundational treatises (*śāstras*) where systematic pramāṇa debates take place.

---

## 2. End-to-End System Workflow

The architecture operates as an asynchronous, multi-stage pipeline:

```mermaid
flowchart TD
    UserQuery["User Query<br/>(English, IAST, or Devanāgarī)"] --> M1["M1: Query Normalisation<br/>• Unicode NFC Normalisation<br/>• Anglicised phonetic expansion (e.g. shabda to śabda)<br/>• Transliteration across IAST, Devanāgarī, and SLP1"]
    
    M1 --> M2A["Channel A: Lexical Search<br/>SQLite FTS5 BM25<br/>(Prefix matching on stem forms)"]
    M1 --> M2B["Channel B: Dense Vector Search<br/>Local Qdrant Vector Store<br/>(all-MiniLM-L6-v2 384-dim)"]
    
    M2A --> RRF["M2: Reciprocal Rank Fusion (RRF, k=60)<br/>Score = Σ w / (60 + rank)"]
    M2B --> RRF
    
    RRF --> Guard{"Epistemic Guard<br/>Score >= 0.0163 & lexical anchor?"}
    
    Guard -- No --> Abstain["Epistemic Abstention<br/>'No verifiable primary evidence found'"]
    Guard -- Yes --> M3["M3: School Stratification<br/>Group passages by Tradition"]
    
    M3 --> Synth["Synthesis Engine<br/>Structured prompt or deterministic assembly"]
    Synth --> M4["M4: Citation Verifier<br/>Verbatim substring & passage ID check"]
    
    M4 --> UI["Final API / UI Output<br/>• Summaries grouped by Darśana<br/>• Commentarial Layer Drawer (Sūtra, Bhāṣya, Ṭīkā)<br/>• Multi-script viewer (IAST / Deva / SLP1)<br/>• Retrieval & Ranking Trace"]
```

---

## 3. Technology Stack & Tools Used

| Layer | Technology | Role & Justification |
|---|---|---|
| **Corpus Source** | **SARIT Corpus (TEI-XML)** | Scholarly peer-reviewed XML transcriptions under CC-BY / CC-BY-SA licences. |
| **Normalisation** | `indic-transliteration` & `unicodedata` | Phonetic script conversion (IAST/Deva/SLP1) and Unicode NFC canonical composition. |
| **Lexical Search** | **SQLite 3 with FTS5** | In-process, lightweight full-text search with prefix wildcard matching and WAL mode. |
| **Dense Search** | **Qdrant (Local on-disk mode)** | Embedded vector database storing 384-dimensional cosine embeddings. |
| **Embedding Model** | `sentence-transformers/all-MiniLM-L6-v2` | Open-source fast dense representation model running in offline mode. |
| **Hermeneutic Engine** | `backend/translator.py` | Scholarly English translation, 50+ term pramāṇa lexicon, and analytical breakdown. |
| **Backend API** | **FastAPI + Uvicorn** | High-performance Python async REST API with Pydantic request validation. |
| **Frontend UI** | **React 18** | Academic reading interface featuring English translation, multi-script toggles, and commentarial drawers. |
| **Testing** | **`pytest` + `FastAPI TestClient`** | Automated regression testing and gold benchmark evaluation. |

---

## 4. Ingested Corpus & Coverage

| Treatise | Tradition | Author | Passages | Chars (IAST) | Licence |
|---|---|---|---|---|---|
| **Nyāyasūtra & Bhāṣya** | Nyāya | Akṣapāda Gotama / Vātsyāyana | 591 | 334,591 | CC-BY-SA 3.0 |
| **Pātañjalayogaśāstra** | Yoga | Patañjali / Vyāsa | 226 | 116,405 | CC-BY-SA 3.0 |
| **Padārthadharmasaṅgraha** | Vaiśeṣika | Praśastapāda | 279 | 74,335 | CC-BY-SA 3.0 |
| **Tarkabhāṣā** | Syncretic Nyāya-Vaiśeṣika | Keśava Miśra | 75 | 75,356 | CC-BY-SA 4.0 |
| **Tantravārttika** | Bhāṭṭa Mīmāṃsā | Kumārila Bhaṭṭa | 1,733 | 1,316,398 | CC-BY-SA 4.0 |
| **Vidhiviveka & Nyāyakaṇikā** | Mīmāṃsā / Advaita | Maṇḍana Miśra / Vācaspati Miśra | 636 | 646,147 | CC-BY-SA 4.0 |
| **Ātmabodhaprakaraṇa** | Advaita Vedānta | Madhusūdana Sarasvatī | 68 | 38,643 | CC-BY-SA 4.0 |
| **Sarvadarśanasaṅgraha** | Comparative Doxography | Mādhavācārya (Advaita author) | 662 | 236,186 | CC-BY-SA 4.0 |
| **Vedaprāmāṇyasiddhi** | Buddhist (Pūrvapakṣa) | Jitāri | 13 | 5,754 | CC-BY-SA 4.0 |
| **Total** | | | **4,283** | **2,843,815** | |

*Note on Doxography:* In accordance with philological standards, passages from the *Sarvadarśanasaṅgraha* are tagged as **doxographic reports** by Mādhavācārya, rather than direct self-representations of those schools.

---

## 5. Verification & Testing Strategy

Testing is conducted across three levels:

### 5.1 Automated Unit & Integration Tests (`tests/test_backend.py`)
Run via `pytest -v tests/test_backend.py`:
- `test_health_check`: Verifies API operational status and metadata reporting.
- `test_list_schools`: Asserts all canonical traditions are registered.
- `test_fetch_single_passage`: Asserts exact URI-decoded passage lookup via `GET /v1/passage?id=...`.
- `test_retriever_transliteration`: Verifies exact transliteration to Devanāgarī and SLP1.
- `test_grounded_query_execution`: End-to-end verification of search, citation grounding, and Darśana stratification.
- `test_anglicised_spelling_expansion`: Verifies that anglicised queries (e.g. "shabda", "pratyaksha") retrieve authentic passages.
- `test_citation_verifier_negative_case`: Asserts that modified or fabricated quotes are detected and rejected.

**Result: 7/7 passed.**

### 5.2 Empirical Evaluation Metrics (`evaluation/RESULTS.md`)
- **Gold Benchmark (12 Curated Queries):**
  - **Recall@10:** `1.000` (100% of target texts found in top 10).
  - **Mean Reciprocal Rank (MRR):** `0.865`.
  - **Citation Verification Rate:** `1.000` (100% of quotes verified verbatim).
- **Adversarial Benchmark (10 Queries):**
  - **Handling Rate:** `0.600` (6/10 queries safely abstained or cited school disagreements; zero fabricated verses generated).

---

## 6. How to Run the Project

### 1. Run Unit Tests
```bash
pytest -v tests/test_backend.py
```

### 2. Run Local Evaluation
```bash
python evaluation/run_eval_local.py
```

### 3. Start Backend Server
```bash
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000
```
API Documentation: `http://127.0.0.1:8000/docs`

### 4. Start Frontend UI
```bash
cd frontend
npm install
npm start
```
Web Interface: `http://localhost:3000`

---

## 7. Limitations & Future Roadmap
- **Model Limitation:** Dense search uses `all-MiniLM-L6-v2` (384-dim). Future iterations can benchmark specialized multilingual Indic encoders (e.g., IndicBERT).
- **Corpus Expansion:** Incorporating critical editions of the *Upaniṣads*, the *Sāṃkhyakārikā*, and the *Śābarabhāṣya* as open-license TEI transcriptions become available.
- **Traditional Scholar Review:** Formal usability testing with traditional Sanskrit scholars (*pandits*) is planned for future phases.
