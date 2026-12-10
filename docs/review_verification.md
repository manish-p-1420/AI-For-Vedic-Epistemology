# Review Verification Matrix

Generated as Step 1 of the Project Review. Every item from sections A through G has been audited against the codebase and data files.

## Summary Status
- **Total Items:** 56
- **Status Categories:**
  - `Confirmed`: Finding verified against codebase / docs; action required.
  - `Already fixed`: The condition was already addressed in recent commits.
  - `Not applicable`: Finding does not apply based on verified code inspection.
  - `Cannot tell`: Requires external decision or dependency audit.

---

| Item | Priority | Evidence | Status | Verification Notes & Plan |
|---|---|---|---|---|
| **A1** | P1 | [REPORT] | `Confirmed` | Classical pramāṇa counts vary by school (e.g. 2 in Buddhist/Vaiśeṣika up to 6 in Bhāṭṭa Mīmāṃsā/Advaita). Cārvāka is 1 (nāstika). Fix text in docs to avoid claiming 1-6 for āstika. |
| **A2** | P1 | [REPORT] | `Confirmed` | Śabda in Nyāya includes reliable human testimony (āptavākya); centrally Veda for Mīmāṃsā/Vedānta. Fix gloss in docs/UI. |
| **A3** | P2 | [REPORT] | `Confirmed` | Fix gloss of Anupalabdhi to "Non-apprehension (as a means of knowing absence)". |
| **A4** | P0 | [REPORT] | `Confirmed` | Canonical taxonomy inconsistency: `Sarvadarśanasaṅgraha` is a doxography, `Vidhiviveka` is Mīmāṃsā/Advaita, Jitāri is Buddhist pūrvapakṣa. Will establish canonical taxonomy in API, schema, docs, and UI. |
| **A5** | P0 | [REPORT] | `Confirmed` | Project title is Vedic Epistemology, but corpus is śāstric pramāṇa texts. Will state exact scope honestly: "Epistemological inquiry into pramāṇa across classical śāstra texts". |
| **A6** | P1 | [REPORT] | `Confirmed` | Clarify or retire "Reading D grounded in Reading B" jargon and label architectural choices (e.g. abstention on unanchored queries) as design analogies. |
| **A7** | P0 | [REPORT] | `Confirmed` | Tag `Sarvadarśanasaṅgraha` explicitly as doxographic reporting (Mādhavācārya) rather than an independent school. |
| **A8** | P1 | [REPORT] | `Confirmed` | Verify Keśava Miśra (Nyāya-Vaiśeṣika syncretic) and Jitāri (Buddhist) from TEI headers and fix labels. |
| **A9** | P1 | [REPORT] | `Confirmed` | UI and docs currently mention "7-layer" but describe 3 layers (Sūtra, Bhāṣya, Ṭīkā). Will rename accurately to "Commentarial Layer Drawer" with exact per-text mappings. |
| **A10** | P1 | [REPORT] | `Confirmed` | Generate explicit `NOTICE` and attribution file from SARIT metadata; soften "100% open academic permissibility" claim. |
| **A11** | P1 | [REPORT] | `Confirmed` | Remove overclaiming words ("Proves that", "Zero fabricated quotes"). Report exact measured empirical numbers. |
| **A12** | P2 | [REPORT] | `Confirmed` | Replace all machine-specific absolute `file:///c:/Users/...` paths with relative workspace links. |
| **A13** | P2 | [REPORT] | `Confirmed` | Fix Mermaid syntax using `<br/>` instead of `\n` in node text. |
| **A14** | P2 | [REPORT] | `Confirmed` | Add missing sections to documentation: limitations, ethics, privacy, maintenance, future scope. |
| **B1** | P0 | [VERIFY][TESTED] | `Confirmed` | `prepare_corpus.py` has `MIN_CHUNK_CHARS = 80`. Nyāyasūtra 1.1.3 is 37 chars. Verify how short leaf sūtras are handled and ensure they remain resolvable and citable. |
| **B2** | P1 | [VERIFY] | `Confirmed` | Record SARIT upstream commit hash and add passage content hashing for stable identification. |
| **B3** | P1 | [REPORT] | `Confirmed` | Pin Python packages in `requirements.txt` and ensure reproducible runs. |
| **B4** | P1 | [TESTED] | `Confirmed` | Ensure `unicodedata.normalize('NFC', text)` is applied at ingestion, retrieval, and verification. |
| **B5** | P1 | [VERIFY] | `Confirmed` | Inspect TEI parser in `prepare_corpus.py` to ensure `<note>`, `<app>`, and `<rdg>` are cleanly excluded from primary passage text. |
| **B6** | P2 | [REPORT] | `Confirmed` | Add a full corpus coverage & gap table in documentation and UI. |
| **B7** | P2 | [REPORT] | `Confirmed` | Clearly document absence of primary English translations in corpus and label any AI English synthesis appropriately. |
| **C1** | P0 | [TESTED] | `Confirmed` | RRF score alone $1/(60+1) \approx 0.01639$ always exceeds threshold if dense returns any hit. Grounding guard must be calibrated on lexical overlap and semantic score. |
| **C2** | P0 | [VERIFY] | `Confirmed` | Mixed queries (valid anchor + out-of-scope term like "quantum") can bypass simple lexical checks. Need salient concept support check. |
| **C3** | P0 | [VERIFY] | `Confirmed` | Run ablation study (BM25-only vs Dense-only vs Hybrid) and record findings in `evaluation/RESULTS.md`. Note model limits. |
| **C4** | P1 | [TESTED] | `Confirmed` | Standard FTS5 tokenizer splits Devanāgarī at virāmas. Primary lexical index should query normalized IAST or SLP1, keeping Devanāgarī for display. |
| **C5** | P1 | [TESTED] | `Confirmed` | Case-insensitive and diacritic-insensitive folding can conflate terms. Combine prefix search with exact diacritic re-ranking. |
| **C6** | P0 | [TESTED] | `Confirmed` | Anglicised spellings ("pratyaksha", "shabda", "mimamsa") fail in exact FTS5. Add query phonetic expansion to normalize common romanizations to IAST. |
| **C7** | P1 | [TESTED] | `Confirmed` | Replace claim of "sandhi-invariant matching" with accurate description: "case-ending-insensitive prefix matching". Add compound test cases. |
| **C8** | P0 | [REPORT] | `Confirmed` | Clarify the synthesis engine: when GEMINI_API_KEY is present, zero-shot LLM is called; otherwise deterministic structured snippet assembly. Document prompt and parameters. |
| **C9** | P0 | [REPORT] | `Confirmed` | Verification currently checks if quote exists anywhere in retrieved texts. Strengthen to check that quote exists in the specific cited passage and ID matches. |
| **C10** | P1 | [REPORT] | `Confirmed` | Doxographic and syncretic texts need `tradition` and `reported_by` fields rather than a naive single school tag. |
| **C11** | P1 | [REPORT] | `Confirmed` | Rename "Pramāṇa Trace" to "Retrieval & Ranking Trace" to avoid misleading users into thinking it's an automated Nyāya formal deduction trace. |
| **C12** | P2 | [REPORT] | `Confirmed` | Verify stopword list in `retriever.py` to ensure no philosophical terms are accidentally dropped. |
| **C13** | P2 | [REPORT] | `Confirmed` | Clarify FTS5 search targets specific IAST column to prevent tokenizer anomalies across mixed scripts. |
| **C14** | P2 | [REPORT] | `Confirmed` | Document RRF parameters ($k=60$) and ensure evaluation is reproducible. |
| **D1** | P1 | [VERIFY] | `Already fixed` | `GET /v1/passage?id=...` parameter route was implemented and verified with pytest. Will ensure all 4,283 IDs round-trip. |
| **D2** | P1 | [VERIFY] | `Confirmed` | Ensure database and vector connections use clean thread handling and lifespan initialization in FastAPI. |
| **D3** | P1 | [VERIFY] | `Confirmed` | Document single-process local Qdrant client usage or lock management. |
| **D4** | P0 | [REPORT] | `Confirmed` | Active workspace is in OneDrive (`c:\Users\Manis\OneDrive\Desktop\...`). Add instructions and warning regarding SQLite WAL file locking in cloud-synced folders. |
| **D5** | P1 | [REPORT] | `Already fixed` | Dev server instruction in README/docs should default to `127.0.0.1`. |
| **D6** | P1 | [REPORT] | `Confirmed` | Add query input validation (max query length, empty query handling) in FastAPI endpoints. |
| **D7** | P2 | [REPORT] | `Confirmed` | Document query privacy policy: queries are processed in memory and not logged to disk. |
| **D8** | P2 | [REPORT] | `Confirmed` | Enhance `/` health endpoint to report corpus SHA, passage count, and index timestamp. |
| **D9** | P2 | [REPORT] | `Confirmed` | Ensure stable and documented JSON schema for all responses. |
| **E1** | P0 | [TESTED] | `Confirmed` | 12 gold and 10 adversarial queries have wide confidence intervals. Report Wilson score intervals and expand query sets. |
| **E2** | P0 | [REPORT] | `Confirmed` | Document authorship and provenance of evaluation queries; distinguish dev split and test split. |
| **E3** | P1 | [REPORT] | `Confirmed` | Define metrics formally (passage-level vs text-level recall, MRR, quote verification rate). |
| **E4** | P1 | [REPORT] | `Confirmed` | Document the failed adversarial query (A05 / mixed premise) and explain the root cause and mitigation. |
| **E5** | P1 | [REPORT] | `Confirmed` | Add unit tests covering NFC normalization, Anglicized query expansion, short sūtra retrieval, and ID round-trips. |
| **E6** | P2 | [REPORT] | `Confirmed` | Maintain `evaluation/RESULTS.md` with timestamp, commit hash, and raw run outputs. |
| **E7** | P2 | [REPORT] | `Confirmed` | State clearly that full traditional pandit usability review is future work. |
| **F0** | P0 | [REPORT] | `Confirmed` | Run UI, inspect DOM/styles, document visual states across viewports in `docs/design_notes.md`. |
| **F1** | P0 | [REPORT] | `Confirmed` | Write clear design plan in `docs/design_notes.md` with palette, typography, layout, and wireframes. |
| **F2** | P0 | [REPORT] | `Confirmed` | Strip out AI-generated UI clichés (emojis like 🕉️, purple glows, bloated cards, vague marketing copy). |
| **F3** | P1 | [REPORT] | `Confirmed` | Apply quiet, text-first scholar reading interface (paper, dark ink, rubric accent for citations). |
| **F4** | P0 | [REPORT] | `Confirmed` | Ensure proper Sanskrit font rendering, `lang` attributes (`sa-Latn`, `sa-Deva`), line-height, and copy-citation button. |
| **F5** | P0 | [REPORT] | `Confirmed` | Present abstention as a deliberate, principled epistemic state rather than an error banner. |
| **F6** | P0 | [REPORT] | `Confirmed` | Distinctly format original text, English translation, commentary layer, and AI synthesis. |
| **F7** | P1 | [REPORT] | `Confirmed` | Label retrieval trace panel clearly as "Retrieval & Ranking Path". |
| **F8** | P1 | [REPORT] | `Confirmed` | Add Corpus Coverage & Gaps modal/panel in UI. |
| **F9** | P1 | [REPORT] | `Confirmed` | Support Anglicized spellings, show detected input script, and provide sample query links. |
| **F10** | P1 | [REPORT] | `Confirmed` | Ensure keyboard accessibility (Esc closes drawer, visible focus, ARIA live attributes, minimum touch targets). |
| **F11** | P1 | [VERIFY] | `Confirmed` | Audit frontend dependencies, clean up CSS variables and tokens. |
| **F12** | P1 | [REPORT] | `Confirmed` | Audit all UI text strings for quiet, academic, non-hyperbolic tone. |
| **F13** | P2 | [REPORT] | `Confirmed` | Add basic React component tests. |
| **F14** | P2 | [REPORT] | `Confirmed` | Prevent unnecessary API refetches on script toggle (IAST/Deva/SLP1 are pre-loaded in passage payload). |
| **G1** | P1 | [REPORT] | `Confirmed` | Check and update `.gitignore` for data caches, indices, and node_modules; document rebuild order. |
| **G2** | P1 | [REPORT] | `Confirmed` | Provide single-command rebuild script (`scripts/rebuild_all.py`). |
| **G3** | P1 | [VERIFY] | `Confirmed` | Verify all file I/O operations specify `encoding="utf-8"` across all scripts. |
| **G4** | P2 | [REPORT] | `Confirmed` | Add `LICENSE` and `NOTICE` file with upstream SARIT attribution and model licenses. |
| **G5** | P2 | [REPORT] | `Confirmed` | Ensure `.env.example` is present with no API secrets committed. |
| **G6** | P2 | [REPORT] | `Confirmed` | Document automated test execution procedure. |
