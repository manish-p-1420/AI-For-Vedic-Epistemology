# Project Review: Corrections for Antigravity
Project: AI for Vedic Epistemology

## 0. Read this first

**What this review is based on.** Only `PROJECT_EXPLANATION.md`. The reviewer had no source code, no screenshots and no test output. Some findings were reproduced in a sandbox (SQLite 3.45.1, default FTS5 tokenizer). Everything else is a suspicion to confirm in the code.

**Evidence tags**
- `[REPORT]`: the problem is visible in the report text itself.
- `[TESTED]`: reproduced by the reviewer in a sandbox. Re-check against this project's actual tokenizer settings.
- `[VERIFY]`: suspected. Confirm in the code before changing anything.

**Priorities**
- `P0`: affects correctness or the credibility of claims. Fix first.
- `P1`: should fix.
- `P2`: polish.

**Rules for the agent**
1. If the code contradicts this document, trust the code and note the discrepancy in `docs/current_status.md`.
2. Work on one item, or one tightly related group, per task. Do not make unrelated edits.
3. Ask before changing the embedding model, the vector database, the frontend build tool, or adding dependencies.
4. After any change to retrieval, the abstention guard or citation verification: run `pytest -v` and `python evaluation/run_eval_local.py`. Record before and after numbers with the date and commit hash in `evaluation/RESULTS.md`. Never edit the gold or adversarial sets to make scores pass. Add new tests; do not replace existing ones.
5. Do not mark an item fixed until its "Done when" check has been run. Do not write any metric in docs unless a run you performed produced it.
6. Do not delete existing files. Back up before any destructive change.

**Step 1 (no code changes).** Go through every item below and write `docs/review_verification.md` with one line per item: `Confirmed`, `Not applicable`, `Already fixed`, or `Cannot tell (why)`. Only then start fixing.

---

## A. Factual and wording errors in the documentation

- **A1 [P1][REPORT] Pramāṇa count "from 1 up to 6".**
  Among the āstika schools the range is 2 to 6. The one-pramāṇa position belongs to Cārvāka, which is nāstika.
  Fix: write "the count varies by school". Give per-school counts only with a cited source (for example the Stanford Encyclopedia of Philosophy entry "Epistemology in Classical Indian Philosophy"). Note that Mīmāṃsā itself is split (Prabhākara vs Bhāṭṭa) `[VERIFY]`.
- **A2 [P1][REPORT] Śabda glossed as "Verbal Testimony / Vedic Scripture".**
  Śabda is verbal testimony in general. Vedic scripture is the paradigm case for Mīmāṃsā and Vedānta, but Nyāya also admits testimony of reliable speakers (āpta).
  Fix: "Verbal testimony (for Mīmāṃsā and Vedānta, centrally the Veda)".
- **A3 [P2][REPORT] Anupalabdhi glossed as "Negative perception".**
  Fix: "Non-apprehension (as a means of knowing absence)".
- **A4 [P0][REPORT] School count is inconsistent.**
  The report says "8 schools" and "all 8 traditions", but its corpus list has 9 entries with labels such as "Syncretic Nyāya-Vaiśeṣika", "Mīmāṃsā / Advaita", "Comparative Darśanas" and "Buddhist Pūrvapakṣa". These are not schools in the same sense.
  Fix: define one canonical taxonomy (list and count) and use it in the report, API, tests and UI.
  Done when: `GET /v1/schools`, the test `test_list_schools`, the report and the UI filter all show the same list.
- **A5 [P0][REPORT] Scope claim does not match the corpus.**
  The project is called "Vedic" and the intro names Sāṃkhya, and the objective says "Reading B" (schools accepting Vedic authority). But the corpus has no Saṃhitā, Brāhmaṇa or Upaniṣad text, no Sāṃkhya text, no Mīmāṃsāsūtra or Śābarabhāṣya, and it includes a Buddhist text.
  Fix: state the real scope ("pramāṇa discussions in selected śāstra texts available under open licences"). Add the missing texts only if openly licensed and approved. Show corpus coverage and gaps in the UI (see F8).
- **A6 [P1][REPORT] "Reading D grounded in Reading B" is undefined jargon.**
  Fix: define it or remove it. Document how pramāṇa ideas map to system behaviour (for example, abstention as an analogy to anupalabdhi) and label it a design analogy, not an implementation of Indian epistemology.
- **A7 [P0][REPORT] Sarvadarśanasaṅgraha treated as a school.**
  It is a doxography written from an Advaita Vedāntic standpoint (Mādhava). It reports other schools' views, often polemically.
  Fix: tag it as doxographic or secondary. In the UI, show passages as "reported by the author" and never as the school's own words.
- **A8 [P1][REPORT] Tarkabhāṣā and Vedaprāmāṇyasiddhi labels.**
  More than one Tarkabhāṣā exists in different traditions. "Pūrvapakṣa" is a role inside a text (the opponent's view), not a school.
  Fix: confirm author, date and tradition from each file's TEI header and relabel.
- **A9 [P1][REPORT] "7-Layer" drawer defines only 3 layers.**
  Only Sūtra, Bhāṣya and Ṭīkā are described. Tantravārttika is a vārttika, and several base texts are absent from the corpus.
  Fix: either implement and document all layers, or rename to match what exists. Add a per-text layer mapping table and flag missing base texts.
- **A10 [P1][REPORT] "100% open academic permissibility".**
  Licences are per text. CC BY-SA can impose share-alike on adaptations, and the processed JSONL and database may count as adaptations. Transcription and markup can carry their own rights.
  Fix: remove the claim. Generate a `NOTICE` file from the manifest (text, licence, URL, attribution). Record the upstream commit SHA. Have the licence terms checked by a qualified person. This review is not legal advice.
- **A11 [P1][REPORT] Overclaiming language.**
  Examples: "Proves that…", "Zero fabricated quotes", "notoriously hallucinate".
  Fix: state what was measured, on how many items, with the date and commit.
- **A12 [P2][REPORT] Absolute `file:///c:/Users/...` links** expose a username and break for everyone else.
  Fix: use relative links.
- **A13 [P2][REPORT] Mermaid diagram** uses `\n` in labels. Fix: use `<br/>` and check it renders on GitHub and in VS Code.
- **A14 [P2][REPORT] Missing sections:** limitations, ethics and copyright, privacy (query logging), maintenance, future scope, demo plan, pinned versions.

---

## B. Data and corpus

- **B1 [P0][VERIFY][TESTED] Short sūtras versus `MIN_CHUNK_CHARS = 80`.**
  Nyāyasūtra 1.1.3 (`pratyakṣānumānopamānaśabdāḥ pramāṇāni`) is 37 characters. Confirm what happens to passages under the minimum (dropped or merged).
  Fix: keep short sūtras as their own citable units, or merge them with their bhāṣya while keeping the sūtra ID resolvable.
  Done when: a test retrieves and cites NS 1.1.3 by its own ID.
- **B2 [P1][VERIFY] Positional IDs are not stable.** IDs like `{text_id}#div{path}/p{k}` change if upstream XML changes.
  Fix: pin the upstream commit, store a content hash per passage, and add a test that IDs are unchanged on rebuild.
- **B3 [P1] Reproducibility.** Record the SARIT commit SHA, download date and tool versions in `manifest.json`. Pin Python and Node dependencies (lock files). Make every script idempotent.
- **B4 [P1][TESTED] Unicode normalisation.** Precomposed `ṣ` and `s` plus a combining dot are different strings (9 vs 10 characters for "pratyakṣa").
  Fix: normalise to NFC at ingestion, query time and verification time.
- **B5 [P1][VERIFY] TEI hazards.** Ensure notes, apparatus variants (`<app>`/`<rdg>`), editorial insertions (`<supplied>`), gaps and page or line breaks are not indexed as primary text. Ensure verbatim checks quote the intended reading.
- **B6 [P2] Coverage table** in docs and UI: text, tradition, author and date (with source), edition, licence, passage count, and which pramāṇas it discusses (expert-validated).
- **B7 [P2] No translation layer.** English-only users receive only Sanskrit.
  Option: add openly licensed translations (check licences) or expert-written glosses. Anything AI-generated must be labelled "AI-generated, not expert-reviewed".

---

## C. Retrieval, abstention and verification

- **C1 [P0][TESTED] The RRF threshold is effectively always passed.**
  With k=60, a rank-1 hit scores 1/61 = 0.016393, which is above 0.0163. The dense channel always returns a rank-1 hit, so the score condition passes for every query. Only the lexical-overlap condition can trigger abstention. RRF is rank-based and carries no absolute relevance information.
  Fix: gate on calibrated signals (normalised BM25 score, dense similarity, share of query concepts supported). Choose thresholds on a held-out set and report false-abstain and false-answer rates.
  Done when: a test shows the guard behaves differently for strong and weak evidence with the same rank.
- **C2 [P0][VERIFY] A mixed query can bypass the guard.**
  A query with a real term plus an out-of-scope concept (for example "what does the Nyāyasūtra say about quantum mechanics and pratyakṣa?") contains a lexical anchor and may pass.
  Fix: check that each salient query concept is supported. Return a partial-support message ("Texts discuss X; nothing found on Y.").
  Done when: at least 10 mixed adversarial queries are added to the adversarial set and handled correctly.
- **C3 [P0][VERIFY] `all-MiniLM-L6-v2` is a poor fit for Sanskrit.**
  It is an English-centric model. Check three things:
  - Its default input limit is about 256 word pieces, while passages go up to 3,000 characters, so much of a long passage may not be embedded.
  - Its tokenizer likely lowercases and strips accents, collapsing IAST diacritics.
  - There is no English-to-Sanskrit alignment.
  Fix: first run an ablation (BM25-only vs dense-only vs hybrid) on the evaluation sets. If dense adds nothing, say so. Candidates to evaluate (verify Sanskrit coverage and licence first): multilingual and Indic embedding models. Compare IAST, Devanāgarī and SLP1 as the embedded form. Split long passages to the model limit and aggregate. Ask before swapping the model.
  Done when: `evaluation/RESULTS.md` contains the ablation table.
- **C4 [P1][TESTED] FTS5 default tokenizer fragments Devanāgarī.**
  It splits at vowel signs and the virāma (for example `प`, `रत`, `यक`), so BM25 over the Devanāgarī column is meaningless. Exact phrase queries can still match.
  Fix: confirm the project's tokenizer options. Search only a normalised IAST or SLP1 column. Keep Devanāgarī for display.
- **C5 [P1][TESTED] Diacritic folding merges distinct words.**
  `ā`, `ṣ` and `ṇ` fold to `a`, `s` and `n`. This helps recall but hurts precision (for example māna and mana).
  Fix: store folded and exact forms and rerank by exact-diacritic match.
- **C6 [P0][TESTED] Anglicised spellings fail.**
  Users, and the problem statement itself, write "pratyaksha", "shabda", "mimamsa". The query `shabdah` returned 0 hits against `śabdaḥ`.
  Fix: add a query-variant expander (sh to ś/ṣ/s, aa to ā, ksh to kṣ, jn to jñ, and similar), or ITRANS and Harvard-Kyoto detection. Add anglicised queries to the gold set.
  Done when: `shabda`, `pratyaksha`, `mimamsa`, `arthapatti` and `anupalabdhi` retrieve the expected passages.
- **C7 [P1][TESTED] "Sandhi-invariant matching" does not exist.**
  Stripping case endings and using prefix wildcards cannot handle sandhi. Tested: `anumāna*` returned 0 hits against the fused word `pratyakṣānumānopamānaśabdāḥ`. Even a substring (trigram) search for `anumāna` returned 0 because sandhi changed the vowel (a+ā merged into ā, a+u into o). Searching `opamāna` hit, but `upamāna` did not.
  Fix: rename the feature to what it is ("case-ending-insensitive prefix matching"), or integrate a real sandhi and compound splitter (verify available tools and licences). Add the compound above as a test.
- **C8 [P0][REPORT] "Synthesis Engine: zero-shot structured prompt / template" is ambiguous.**
  The stack lists no LLM and no template library.
  Fix: state exactly what produces the answer text. If it is template-only, say the answer is assembled from retrieved passages. If an LLM is used, document model and version, parameters, the prompt, injection resistance (passage text is untrusted input), cost, and whether queries leave the machine.
- **C9 [P0][REPORT] The citation verifier checks only that a substring exists.**
  If quotes are copied from retrieved passages, a 100% score is guaranteed and means little.
  Fix: also check that the quote appears in the cited passage (not merely anywhere in the corpus), that the cited ID exists, and that the displayed school matches the passage's school. Normalise NFC, whitespace and script before comparing. Fail closed: drop or flag any statement that fails. Add a negative test where a fabricated quote must fail.
- **C10 [P1] One `school` field per passage breaks for doxographic and syncretic texts.**
  Fix: add `tradition` and `perspective` fields (for example `reported_by`).
- **C11 [P1][REPORT] "Pramāṇa Trace" is a retrieval trace, not a pramāṇa analysis.**
  Fix: rename it "How this was retrieved", or implement expert-validated pramāṇa-topic tagging for passages.
- **C12 [P2] "Epistemic stopword pruning."** List the pruned words and test that domain terms (pramāṇa, śabda, tarka, and so on) are never removed.
- **C13 [P2] Multi-column FTS.** Confirm queries target one column, or set `bm25()` column weights explicitly.
- **C14 [P2] Tuning.** Document RRF k and weights. Tune on a dev split, not the test set.

---

## D. Backend and API

- **D1 [P1][VERIFY] Passage IDs contain `#` and `/`.**
  `GET /v1/passage` with an encoded ID can 404, because encoded slashes may be decoded before routing and `#` never reaches the server.
  Fix: use a query parameter (`/v1/passage?id=...`) or a `{id:path}` route.
  Done when: a test round-trips every one of the 4,283 IDs.
- **D2 [P1][VERIFY] Blocking work in async endpoints.** Embedding and SQLite are synchronous.
  Fix: use plain `def` endpoints or a threadpool. Load the model, SQLite and Qdrant once at startup (lifespan), not per request.
- **D3 [P1][VERIFY] Qdrant local mode locks its storage folder to one process.**
  `uvicorn --reload` or multiple workers can raise a lock error. Document single-process use, or run a Qdrant server.
- **D4 [P0][REPORT] The project sits inside OneDrive.**
  SQLite (WAL) and Qdrant on-disk files in a synced folder risk locking or corruption.
  Fix: move `data/` stores outside the synced folder, or exclude them from sync. Keep a rebuild script.
- **D5 [P1][REPORT] `--host 0.0.0.0` exposes the dev server to the network.** Fix: default to `127.0.0.1`.
- **D6 [P1] Input and error handling.**
  Fix: set a maximum query length and handle empty queries. Use an explicit CORS allow-list. Use one error schema with no stack traces. Add request timeouts. Add rate limiting if deployed.
- **D7 [P2] Privacy.** Do not log raw queries by default. Document it if they are logged.
- **D8 [P2] Version reporting.** `/health` should return corpus hash or commit, model name and index build date.
- **D9 [P2] Stable response schema.** Include `source_id`, `school`, `layer`, `licence`, `verified` (computed, never hard-coded). Version the API and add OpenAPI examples.

---

## E. Evaluation

- **E1 [P0][TESTED] Sample sizes are too small to support the claims.**
  Wilson 95% intervals: 12/12 is about 76% to 100%. 9/10 is about 60% to 98%.
  Fix: report intervals. Expand to at least 100 gold queries (all six pramāṇas, all schools, anglicised spellings, English paraphrases, Devanāgarī queries, compounds) and at least 50 adversarial queries.
- **E2 [P0] Independence.**
  Gold and adversarial sets should be written or reviewed by someone other than the retriever's developer, ideally a domain expert. Split dev and test. Freeze the test set. State who reviewed it.
- **E3 [P1] Metrics.**
  Define Recall@k at passage level and at text level. Add claim-level faithfulness, school-attribution accuracy, abstention precision and recall, latency (p50 and p95), and the hybrid vs BM25-only ablation.
- **E4 [P1] Document the failed adversarial case** (the 1 of 10): what it was, why it failed, and the fix.
- **E5 [P1] Add tests:**
  - ID round-trip.
  - Short-sūtra retrieval.
  - NFC normalisation.
  - IAST to Devanāgarī to IAST round-trip.
  - Anglicised queries.
  - Guard-bypass cases.
  - Verifier negative tests.
  - API error cases.
  - Frontend tests (see F10).
- **E6 [P2] Traceable numbers.** Re-run all evaluations on the current commit. Write results to `evaluation/RESULTS.md` with date and commit hash. The report should quote that file, not hand-copied numbers.
- **E7 [P2] Usability test and expert review.** Currently absent. State "not done" until they are done.

---

## F. Frontend: design, UX, accessibility

**The reviewer has not seen the UI.** The first task is to look at it.

- **F0 [P0] Capture the current UI.**
  Run the app. Take screenshots at 360, 768 and 1280 px wide for these states: first load, loading, results, abstention, error, passage drawer in each of the three scripts. Save them to `docs/ui_audit/`. Audit against F1 to F10, then fix.
- **F1 [P0] Write a design plan before coding** in `docs/design_notes.md`:
  - Palette as 4 to 6 named hex values.
  - Type roles.
  - A layout concept with ASCII wireframes.
  - Principles.
  Compare the plan against the AI-tells list in F2 and revise anything that reads as a default. Then implement. Then re-screenshot and critique. Remove one decoration before finishing.
- **F2 [P0] Remove common AI-generated look.** Check for and remove:
  - Purple, indigo or blue gradients. Gradient headlines or hero blocks.
  - Glassmorphism, blur panels, neon glows.
  - Emoji or sparkle icons as decoration (🕉️ 📚 🔍 ✨). Om, lotus, mandala or saffron-gradient clichés.
  - Content chopped into identical rounded cards with the same soft shadow. One border radius on everything.
  - Fade-up entrance on every section. Hover-lift on every card.
  - Tracked ALL-CAPS eyebrow labels above headings. Middle-dot meta strings. Labels written as "WORD — fragment". An arrow appended to every link. Monospace for small labels.
  - One word accented in a headline.
  - The default palettes: cream background with a serif and a warm clay accent, or near-black with one neon accent.
  - A centered marketing hero. For a research tool, the query box is the first thing on the page.
  - Hype copy: "Unlock", "Seamless", "Powered by AI", "Explore the wisdom of…", exclamation marks, "Great question!".
- **F3 [P1] Starting direction (a proposal; Antigravity's plan in F1 may differ).**
  - Concept: a reading interface for people who read Sanskrit śāstra. Text-first and quiet.
  - Layout: answers grouped by school as running text with plain headings and thin separators. Filters as a plain list with counts, not pills. The passage view stacks layers like a printed edition, with labels in the margin.
  - One memorable element: the layered passage view with consistent marginal apparatus.
  - Colour: neutral paper (not cream), dark ink, and one accent in manuscript-rubric red used only for source IDs and verse numbers. Example starting values: paper `#F8F8F6`, ink `#1B1F27`, rubric `#B3261E`, rule `#D9DAD6`, muted `#5B616B`. Check contrast.
  - No gradients, no decorative icons. Use cards only where content is truly a card.
- **F4 [P0] Typography for Sanskrit.**
  - Use fonts with full IAST coverage and Devanāgarī coverage. Test by rendering `ṛ ṝ ḷ ḹ ṃ ḥ ṅ ñ ṭ ḍ ṇ ś ṣ` and `क्ष ज्ञ श्र द्य`.
  - Self-host the fonts. Use `font-display: swap` and a real fallback stack.
  - Use two clearly distinct families: one for text, one for interface labels.
  - Set `lang="sa-Latn"` on IAST, `lang="sa-Deva"` on Devanāgarī, `lang="en"` on UI text.
  - Devanāgarī line-height of at least 1.7. No letter-spacing. No faux italic or faux bold. No `text-transform` on Sanskrit.
  - English lines under 80 characters. Sanskrit around 60 to 70.
  - The script switcher must keep scroll position and selection.
  - Add "Copy" that copies the passage with its citation (source ID).
- **F5 [P0] Abstention is a designed state, not an error.**
  Say plainly that no loaded passage supports an answer, what was searched, and link to the coverage panel. No apology tone, no red error banner.
- **F6 [P0] Provenance and separation of content types.**
  - Show source text, edition, layer and licence on every passage.
  - Show a "verified" mark only when the API says verification passed.
  - Show original text, translation (if any), school-specific interpretation and any AI-generated text as visibly different things. Quotes in the text face. AI summary in the interface face and labelled.
- **F7 [P1] Retrieval trace** becomes a collapsible "How this was retrieved" (see C11).
- **F8 [P1] Coverage panel:** which texts and schools are loaded, and what is missing (see A5, B6).
- **F9 [P1] Query box.**
  Accept IAST, Devanāgarī and anglicised input. Show the detected script. Offer example queries built from real corpus terms, as plain links.
- **F10 [P1] Interaction and accessibility.**
  - Keyboard-operable drawer: focus trap, Esc to close, return focus.
  - Visible focus rings.
  - Script switcher with proper tab roles.
  - `aria-live` for loading and results.
  - Contrast at least 4.5:1 for text and 3:1 for UI components.
  - Touch targets at least 44 px.
  - Works at 360 px with no horizontal scroll.
  - Respect `prefers-reduced-motion`.
  - No layout shift.
  - Progress indicators that say what is happening, plus an error state with retry.
  - Shareable URL state (query and passage), working Back button, page title updates.
  - Treat Lighthouse accessibility 90 or more as a target, not a result.
- **F11 [P1][VERIFY] Build tooling.**
  `npm start` suggests Create React App, which is deprecated. Ask before migrating (for example to Vite). Otherwise pin versions and run `npm audit`. Organise CSS with variables for colour, type and spacing tokens. Remove unused CSS and magic numbers.
- **F12 [P1] UI copy audit.**
  List every string. Rewrite in plain, sentence-case language with no hype. Name each action the same way throughout the flow. Give pramāṇa terms short, accessible glosses.
- **F13 [P2] Frontend tests:** component tests (script switcher, drawer, abstention state), one end-to-end run through the main flow, and screenshots of the key states.
- **F14 [P2] Performance.** Check bundle size. Lazy-load the drawer. Debounce input. Do not refetch when the script toggle changes.

---

## G. Repository and operations

- **G1 [P1]** `.gitignore`: processed data, `vedic_ep.db`, Qdrant storage, `node_modules`, caches, build output. Document the exact rebuild order of the scripts.
- **G2 [P1]** One command (or a short documented sequence) that rebuilds everything. Verify the README quick-start on a clean clone.
- **G3 [P1][VERIFY]** On Windows, read and write every file with an explicit `encoding="utf-8"`. Depending on the Python version the default can be the legacy locale encoding, which corrupts IAST and Devanāgarī. Check console output too. Use `pathlib` for paths.
- **G4 [P2]** Add `LICENSE` and `NOTICE` files for code and data. Record model licences (verify `all-MiniLM-L6-v2` terms).
- **G5 [P2]** No secrets in the repo. Provide `.env.example`.
- **G6 [P2]** Optional CI: run `pytest`, an evaluation smoke test and the frontend build on every push.

---

## H. Suggested order of work

1. Verification pass (Step 1 above).
2. Trust and correctness: C1, C2, C3 (ablation first), C6, C8, C9, A4, A5, A7, D4, E1, E2.
3. Retrieval improvements and a re-run of all evaluations: B1, B4, C4, C5, C7, D1.
4. Frontend: F0, F1, then F2 to F10.
5. Documentation fixes (section A) and repository hygiene (section G).
