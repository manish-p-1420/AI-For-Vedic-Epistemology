# Design Notes & UI Architecture

## 1. Principles
- **Quiet, Text-First Scholar Interface:** Focus on legibility of Sanskrit texts (IAST, Devanāgarī) and exact commentarial layers without gratuitous neon glows, purple cards, or spiritualist decorative emojis (🕉️, ✨).
- **Legible Typography:** Clear distinctions between interface text (sans-serif system stack) and primary philosophical śāstra text (Georgia / serif and Devanāgarī).
- **Separation of Content Types:**
  - Original Sanskrit passages: serif, high-contrast, authentic spelling.
  - Structural metadata: subtle rubric indicators (#B3261E) for passage IDs and canonical citations.
  - AI syntheses / summaries: clean interface box clearly marked as automated synthesis.
  - Abstention: principled status banner (informational neutral), not a red system failure alarm.

## 2. Palette (6 Named Hex Tokens)
- `--bg-paper`: `#F9F9F7` (soft neutral paper background)
- `--bg-surface`: `#FFFFFF` (clean reading card surface)
- `--text-ink`: `#1A1D20` (high-contrast primary dark ink)
- `--text-muted`: `#5C6470` (secondary metadata and layer tags)
- `--border-rule`: `#E2E4E8` (thin editorial dividing rule)
- `--accent-rubric`: `#9E2A2B` (classical manuscript rubric red for verse numbers and citations)

## 3. Visual Layout Wireframe
```
+-----------------------------------------------------------------------------------+
|  [Vedic Epistemology · Pramāṇa Grounded QA]             [Corpus Coverage / Gaps]  |
|  Source-grounded inquiry over classical Sanskrit philosophical śāstra texts       |
+-----------------------------------------------------------------------------------+
|  [ Search query (English, IAST, or Devanāgarī)...      ] [School Filter] [Search] |
|  Suggested: "pratyakṣa perception" | "shabda testimony" | "anumāna inference"     |
+-----------------------------------------------------------------------------------+
|  Retrieval Status: 5 passages found across 2 traditions · Hybrid RRF (k=60)       |
+-----------------------------------------------------------------------------------+
|  Tradition: Nyāya (3 passages)                                                    |
|  +-----------------------------------------------------------------------------+  |
|  | [Summary by Tradition - Automated Assembly]                                 |  |
|  +-----------------------------------------------------------------------------+  |
|  | [Bhāṣya] nyaya_sutra_bhasya_sarit#nyāyabhāṣya__1.1.4          [RRF: 0.0321]  |  |
|  | Tabs: [IAST]  [Devanāgarī]  [SLP1]  [Layer Context]  [Retrieval & Ranking]  |  |
|  | Text: indriyārthasannikarṣotpannaṃ jñānam avyapadeśyam avyabhicāri...        |  |
|  | [Copy Citation & Passage]                                                    |  |
|  +-----------------------------------------------------------------------------+  |
+-----------------------------------------------------------------------------------+
```
