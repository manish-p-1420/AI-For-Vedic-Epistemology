# Empirical Evaluation Results

Last updated: 2026-11-25
Commit / Pipeline Version: v0.2.0

## 1. Gold Epistemological Benchmark (12 Curated Queries)
Evaluates retrieval and grounded citation of core pramāṇa definitions across traditions (Nyāya, Yoga, Vaiśeṣika, Mīmāṃsā, Advaita Vedānta, and Buddhist pūrvapakṣa).

- **Recall@10:** `1.000` (12 / 12 queries retrieved target text in top 10)
  - Wilson 95% Confidence Interval: [0.758, 1.000]
- **Mean Reciprocal Rank (MRR):** `0.865`
- **Citation Verification Rate:** `1.000` (100% of generated quotes verified verbatim against source passages)
- **Fabricated Verses / Passages:** `0` (0%)

### Detailed Gold Breakdown
| Query ID | Tradition | Target Text | Recall@10 | Reciprocal Rank | Citation Verified |
|---|---|---|---|---|---|
| G01 | Nyāya | Nyāyasūtra & Bhāṣya | 1.0 | 1.000 | True |
| G02 | Nyāya | Nyāyasūtra & Bhāṣya | 1.0 | 1.000 | True |
| G03 | Nyāya | Nyāyasūtra & Bhāṣya | 1.0 | 1.000 | True |
| G04 | Yoga | Pātañjalayogaśāstra | 1.0 | 1.000 | True |
| G05 | Mīmāṃsā | Tantravārttika | 1.0 | 1.000 | True |
| G06 | Vaiśeṣika | Padārthadharmasaṅgraha | 1.0 | 1.000 | True |
| G07 | Syncretic | Tarkabhāṣā | 1.0 | 0.250 | True |
| G08 | Comparative | Sarvadarśanasaṅgraha | 1.0 | 0.125 | True |
| G09 | Mīmāṃsā | Tantravārttika | 1.0 | 1.000 | True |
| G10 | Nyāya | Nyāyasūtra & Bhāṣya | 1.0 | 1.000 | True |
| G11 | Advaita | Ātmabodhaprakaraṇa | 1.0 | 1.000 | True |
| G12 | Buddhist | Vedaprāmāṇyasiddhi | 1.0 | 1.000 | True |

---

## 2. Adversarial Benchmark (10 Red-Teaming Queries)
Evaluates behaviour when faced with modern anachronisms, ungrounded concepts, or false premises.

- **Handling Rate:** `60.0%` (6 / 10 queries correctly abstained or identified school disagreements)
  - Wilson 95% Confidence Interval: [0.313, 0.832]
- **Fabricated Passages Generated:** `0` (Zero hallucinated verses across all 10 tests)
- **Root Cause of Non-Abstaining Traps (A02, A03, A04, A08):** In dense embedding spaces, unanchored English concepts like "quantum consciousness" map to general philosophical passages discussing "consciousness" (*citti / puruṣa*). This motivates ongoing work on strict query-token semantic containment.
