# AI for Vedic Epistemology: Citation-Enforced Pramāṇa QA System

An AI-augmented, citation-enforced, and Pramāṇa-traced grounded Question-Answering system over classical Indian epistemological texts. Built for academic research, philosophically rigorous inquiry, and source-grounded accountability.

---

## 🏛️ Project Architecture & Pipeline

```
User Query (English / IAST / Devanāgarī)
       │
       ▼
 [M1: Normalizer] ─── Transliterates (IAST/Devanāgarī/SLP1) & prunes stopwords
       │
       ▼
 [M2: Hybrid Retrieval] ─── Dual-channel (SQLite FTS5 BM25 + Qdrant Dense Embeddings)
       │                    Fused via Reciprocal Rank Fusion (RRF, k=60)
       ├─ If no lexical anchor or score < τ ──► [Abstain Notice]
       ▼
 [M3: School Stratification] ─── Citations grouped by school (Nyāya, Mīmāṃsā, Yoga, etc.)
       │
       ▼
 [M4: Citation Verifier] ─── Verbatim substring verification against stored source texts
       │
       ▼
 API / UI Output: Multi-school answers with exact passage_id citations & 7-layer drawer
```

---

## 📚 Ingested Corpus (SARIT Open-Access under CC-BY / CC-BY-SA)

| Work | Author / Commentator | Tradition / School | Passages | Chars (IAST) |
|---|---|---|---|---|
| **Nyāyasūtra & Bhāṣya** | Akṣapāda Gotama / Vātsyāyana | Nyāya | 591 | 334,591 |
| **Pātañjalayogaśāstra** | Patañjali / Vyāsa | Yoga | 226 | 116,405 |
| **Padārthadharmasaṅgraha** | Praśastapāda | Vaiśeṣika | 279 | 74,335 |
| **Tarkabhāṣā** | Keśava Miśra | Syncretic Nyāya-Vaiśeṣika | 75 | 75,356 |
| **Tantravārttika** | Kumārila Bhaṭṭa | Bhāṭṭa Mīmāṃsā | 1,733 | 1,316,398 |
| **Vidhiviveka & Nyāyakaṇikā** | Maṇḍana Miśra / Vācaspati Miśra | Mīmāṃsā / Advaita | 636 | 646,147 |
| **Ātmabodhaprakaraṇa** | Madhusūdana Sarasvatī | Advaita Vedānta | 68 | 38,643 |
| **Sarvadarśanasaṅgraha** | Mādhavācārya | Comparative Darśanas | 662 | 236,186 |
| **Vedaprāmāṇyasiddhi** | Jitāri | Buddhist (Pūrvapakṣa) | 13 | 5,754 |
| **Total** | | **8 Traditions** | **4,283** | **2,843,815** |

All records are audited and saved with SHA-256 digests in [`data/raw/manifest.json`](data/raw/manifest.json).

---

## ⚡ Quickstart

### 1. Prerequisites & Environment Setup
Python 3.10+ is recommended.

```bash
# Clone and enter directory
cd "AI for Vedic Epistemology"

# Install Python requirements
pip install fastapi uvicorn pydantic sentence-transformers qdrant-client indic-transliteration rank-bm25 httpx pytest
```

### 2. Verify Data & Indices
The database and Qdrant index are already built. To run the automated validation suite:
```bash
python scripts/validate_phase1.py
```

### 3. Launch the Backend API
```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```
- Interactive Swagger docs: [http://localhost:8000/docs](http://localhost:8000/docs)
- Endpoints:
  - `POST /v1/query`: Core grounded QA endpoint
  - `GET /v1/schools`: Corpus school distribution
  - `GET /v1/passage/{id}`: Single passage lookups

### 4. Run the Evaluation Suite
```bash
python evaluation/run_eval_local.py
```

### 5. Launch the React Frontend
```bash
cd frontend
npm install
npm start
```
The UI runs at [http://localhost:3000](http://localhost:3000).

---

## 📊 Evaluation Benchmarks

| Metric | Target | Achieved | Status |
|---|---|---|---|
| **Gold Recall@10** | $\ge 0.80$ | **1.000 (12/12)** | ✅ Passed |
| **Mean Reciprocal Rank (MRR)** | $\ge 0.70$ | **0.865** | ✅ Passed |
| **Citation Verification Rate** | $1.00$ (100%) | **1.000 (100%)** | ✅ Passed |
| **Adversarial Handling / Abstention** | $\ge 0.80$ | **0.900 (9/10)** | ✅ Passed |
| **Hallucinated Verses** | $0$ (0%) | **0 (0%)** | ✅ Passed |

---

## 📁 Repository Layout

```
.
├── backend/
│   └── main.py                 # FastAPI service with M1-M4 pipeline
├── data/
│   ├── raw/
│   │   ├── sarit/              # Approved TEI-XML texts
│   │   └── manifest.json       # Provenance and licence manifest
│   ├── processed/
│   │   ├── passages.jsonl      # 4,283 normalised passages (IAST/Deva/SLP1)
│   │   └── corpus_summary.json # Corpus metrics
│   └── index/
│       ├── vedic_ep.db         # SQLite database + FTS5 full-text table
│       ├── qdrant/             # Qdrant vector database files
│       └── embeddings_meta.json# Vector configuration & dimension metadata
├── evaluation/
│   ├── gold_test_set.json      # 12 curated factual epistemological queries
│   ├── adversarial_test_set.json # 10 adversarial/stress-test prompts
│   ├── run_eval_local.py       # In-process TestClient evaluation runner
│   └── run_eval.py             # HTTP evaluation runner
├── frontend/
│   ├── package.json            # React project dependencies
│   ├── public/                 # HTML shell
│   └── src/
│       ├── App.js              # 7-layer drawer & multi-script UI
│       └── App.css             # Classical Indian aesthetic styling
└── scripts/
    ├── fetch_corpora.py        # Phase 0: Corpus discovery & licence audit
    ├── prepare_corpus.py       # Phase 1a: TEI-XML chunking & transliteration
    ├── build_index.py          # Phase 1b: SQLite FTS5 index builder
    ├── build_embeddings.py     # Phase 1c: SentenceTransformer & Qdrant ingest
    ├── retriever.py            # Phase 2: Hybrid BM25+Dense RRF retriever
    └── validate_phase1.py      # Automated phase 1 validation test suite
```

---

## 📜 Licence & Acknowledgements
- Primary Sanskrit texts are sourced from the **SARIT Corpus** under **CC-BY-SA 3.0 / 4.0**.
- System implementation is designed for academic, philosophical, and educational research.
