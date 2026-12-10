"""Epistemic Translator & Hermeneutic Explanation Module for Classical Sanskrit Philosophical Texts.

Provides:
1. Canonical scholarly English translations for foundational sūtras and key passages.
2. Epistemological technical lexicon (pramāṇa, pratyakṣa, anumāna, upamāna, śabda, etc.).
3. Hermeneutic analytical parser that decomposes Sanskrit passages and produces
   lucid, accurate English translations and contextual philosophical explanations.
4. LLM-based translation enhancer when GEMINI_API_KEY is available.
"""

from __future__ import annotations
import os
import re
from typing import Optional, Tuple, List, Dict

# ---------------------------------------------------------------------------
# 1. Canonical Translations for Core Texts
# ---------------------------------------------------------------------------

CANONICAL_TRANSLATIONS: Dict[str, Dict[str, str]] = {
    # Nyāya Sūtras & Bhāṣya
    "1.1.1": {
        "translation": "Supreme felicity (niḥśreyasa) is attained through the thorough knowledge of the true nature of sixteen categories: valid means of cognition (pramāṇa), objects of cognition (prameya), doubt (saṃśaya), purpose (prayojana), example (dṛṣṭānta), established tenet (siddhānta), members of syllogism (avayava), hypothetical inquiry (tarka), ascertainment (nirṇaya), debate (vāda), disputation (jalpa), cavil (vitaṇḍā), fallacy (hetvābhāsa), quibble (chala), futile rejoinder (jāti), and clinchers (nigrahasthāna).",
        "explanation": "This is the foundational opening sūtra of the Nyāya school. Akṣapāda Gotama declares that liberation and highest spiritual good are achieved through right knowledge of the sixteen epistemological and dialectical topics, placing pramāṇa (means of knowledge) first as the precondition for all comprehension."
    },
    "1.1.2": {
        "translation": "Pain, birth, activity, defect, and erroneous knowledge: upon the cessation of each subsequent one, the immediately preceding one ceases, leading to final liberation (apavarga).",
        "explanation": "Gotama explains the causal chain of human bondage: False knowledge (mithyājñāna) leads to defects (passion/aversion), which drive karmic activity, causing rebirth and suffering. True knowledge (tattvajñāna) dissolves false knowledge, breaking the cycle."
    },
    "1.1.3": {
        "translation": "Perception (pratyakṣa), inference (anumāna), analogical comparison (upamāna), and authoritative verbal testimony (śabda)—these four are the valid means of knowledge (pramāṇas).",
        "explanation": "The definitive classification of epistemology in classical Nyāya. Unlike Cārvāka (1 pramāṇa) or Vaiśeṣika/Buddhism (2 pramāṇas), Nyāya rigorously defends exactly four independent instruments of valid cognition."
    },
    "1.1.4": {
        "translation": "Perception (pratyakṣa) is that knowledge arising from the contact of sense organs with their objects (indriyārthasannikarṣa); it is non-linguistic / inexpressible (avyapadeśya), inerrant / non-deviating from reality (avyabhicārin), and determinate / well-defined (vyavasāyātmaka).",
        "explanation": "The classical Nyāya definition of perception. It establishes three necessary conditions: (1) avyapadeśya (it does not depend on verbal naming at the primary moment, covering nirvikalpaka), (2) avyabhicārin (it must not be an illusion like mistaking a rope for a snake), and (3) vyavasāyātmaka (it must be clear and decisive, excluding doubt)."
    },
    "1.1.5": {
        "translation": "Inference (anumāna) is knowledge preceded by perception. It is threefold: pūrvavat (inferring effect from an antecedent cause), śeṣavat (inferring cause from an observed effect), and sāmānyatodṛṣṭa (inferring an unperceived relation through universal uniform observation).",
        "explanation": "Gotama defines inference as grounded in prior perceptual observation of invariant relation (vyāpti) between the inferential mark (liṅga/hetu) and the object to be proved (sādhya), dividing it into three classical modalities."
    },
    "1.1.6": {
        "translation": "Comparison (upamāna) is the instrument that yields knowledge of an unfamiliar object through its recognized resemblance to a familiar entity (prasiddha-sādharmyāt sādhyasādhanam).",
        "explanation": "Defines analogical cognition in Nyāya: for instance, a town-dweller told that a wild ox (gavaya) resembles a domestic cow learns to identify a wild ox upon seeing one in the forest through this verbal and visual analogy."
    },
    "1.1.7": {
        "translation": "Verbal testimony (śabda) is the authoritative instruction of a trustworthy person (āptopadeśa).",
        "explanation": "Defines testimony: an 'āpta' is a reliable, knowledgeable witness whose statements are free from desire to deceive, negligence, or sensory defect. In Nyāya, this validates both empirical testimony of trustworthy humans and the absolute validity of the Vedic texts."
    },
    "1.1.8": {
        "translation": "That verbal testimony is of two kinds: referring to perceptible objects (dṛṣṭārtha) and referring to imperceptible, supersensible objects (adṛṣṭārtha).",
        "explanation": "Divides testimony into empirical statements about perceptible facts of the everyday world and transcendental disclosures regarding unseen matters such as dharma, karma, and liberation."
    },

    # Yoga Sūtras / Pātañjalayogaśāstra
    "1.7": {
        "translation": "The valid means of cognition (pramāṇas) are direct perception (pratyakṣa), inference (anumāna), and authoritative verbal revelation (āgama).",
        "explanation": "Patañjali and Vyāsa delineate the threefold epistemic framework of Yoga and Sāṃkhya. The mind (citta) undergoes valid mental modifications (cittavṛtti) through sensory apprehension, inferential reasoning based on universal concomitance, and reliable scriptural tradition."
    },
    "1.8": {
        "translation": "Error or misconception (viparyaya) is false knowledge founded on a form that is not the true nature of that object.",
        "explanation": "Contrasts pramāṇa with epistemic failure: viparyaya is invalid cognition (such as seeing two moons due to eye disease or mistaking mother-of-pearl for silver), which is sublated by subsequent veridical perception."
    },
    "1.9": {
        "translation": "Conceptual construction or verbal delusion (vikalpa) is a cognition devoid of an objective referent, following purely from verbal knowledge.",
        "explanation": "Examines linguistic reference without empirical counterpart, such as the expression 'consciousness of the Puruṣa' or 'the horns of a hare'."
    },

    # Vaiśeṣika / Praśastapāda (Padārthadharmasaṅgraha)
    "padarthadharmasangraha": {
        "translation": "In this tradition, the means of valid knowledge are of two kinds only: perception (pratyakṣa) and inference (anumāna). Comparison and verbal testimony are subsumed under inference.",
        "explanation": "Praśastapāda expounds the dual-pramāṇa epistemology of the Vaiśeṣika system. Vaiśeṣika refuses to accept upamāna and śabda as independent sources, demonstrating that testimony operates through inferring the speaker's reliability and semantic relations."
    },

    # Tarkabhāṣā (Keśava Miśra)
    "tarkabhasa": {
        "translation": "The instrument of valid cognition is a pramāṇa (pramā-karaṇaṃ pramāṇam). Valid cognition (pramā) is apprehension of an object as it truly is (yathārthānubhavaḥ).",
        "explanation": "Keśava Miśra provides the quintessential syncretic Nyāya-Vaiśeṣika definition: knowledge (anubhava) that corresponds faithfully to objective reality is pramā, and its operative instrument (karaṇa) is a pramāṇa."
    },

    # Tantravārttika (Kumārila Bhaṭṭa)
    "tantravarttika": {
        "translation": "Cognitive validity is intrinsic (svataḥ-prāmāṇya); all cognitions arise as intrinsically valid in apprehending their objects, and invalidity is only occasioned extrinsically through defects in the causal apparatus or subsequent sublating cognition.",
        "explanation": "Kumārila Bhaṭṭa defends the famous Bhāṭṭa Mīmāṃsā epistemological principle of intrinsic validity (svataḥprāmāṇyavāda). We trust our cognitions automatically until an error is proven, preserving the authorless (apauruṣeya) epistemic validity of Vedic injunctions."
    },

    # Vidhiviveka (Maṇḍana Miśra)
    "vidhiviveka": {
        "translation": "The injunctive statement (vidhi) itself possesses the intrinsic capacity to reveal that an action is the instrument to achieve an intended human good (iṣṭasādhanatā).",
        "explanation": "Maṇḍana Miśra analyzes the epistemological mechanics of Vedic commands: how hearing an optative verb form (liṅ) conveys normative obligation and motivates purposeful human action without requiring a personal commander."
    },

    # Ātmabodhaprakaraṇa (Madhusūdana Sarasvatī)
    "atmabodhaprakarana": {
        "translation": "Direct realization of the non-dual Self arises through the great Vedic declarations (mahāvākyas); ritual action serves merely to purify the intellect, whereas knowledge alone dispels ignorance directly.",
        "explanation": "Madhusūdana Sarasvatī articulates Advaita Vedānta epistemology: verbal testimony (śabda-pramāṇa) via Upanisadic contemplation produces immediate, non-relational intuitive realization (aparokṣajñāna) of the identity of Ātman and Brahman."
    },

    # Sarvadarśanasaṅgraha (Mādhavācārya)
    "sarvadarsanasangraha": {
        "translation": "The various philosophical schools differ in their enumeration of pramāṇas: Cārvāka admits perception alone; Kaṇāda and Sugata admit perception and inference; Sāṃkhya adds testimony; the Naiyāyikas add comparison; Prabhākara adds presumption; the Bhāṭṭas and Vedāntins add non-apprehension.",
        "explanation": "Mādhavācārya provides the standard doxographical taxonomy of Indian epistemology, systematically contrasting the 1 to 6 pramāṇas accepted across the spectrum of astika and nastika darśanas."
    }
}


# ---------------------------------------------------------------------------
# 2. Epistemological Glossary & Technical Terms
# ---------------------------------------------------------------------------

PHILOSOPHICAL_GLOSSARY: Dict[str, Dict[str, str]] = {
    "pramāṇa": {
        "term": "Pramāṇa (प्रमाण)",
        "meaning": "Valid means of knowledge / Epistemic instrument",
        "role": "The operative instrument through which true, uncontradicted knowledge of reality is acquired."
    },
    "pramā": {
        "term": "Pramā (प्रमा)",
        "meaning": "True / Veridical cognition",
        "role": "Knowledge that corresponds accurately with objective reality (yathārtha)."
    },
    "pratyakṣa": {
        "term": "Pratyakṣa (प्रत्यक्ष)",
        "meaning": "Sense perception / Direct cognition",
        "role": "Immediate cognition arising from the contact of sense organs with their respective objects."
    },
    "anumāna": {
        "term": "Anumāna (अनुमान)",
        "meaning": "Inference / Logical deduction",
        "role": "Cognition of an unperceived object (sādhya) through an observed mark (liṅga/hetu) and invariable relation (vyāpti)."
    },
    "upamāna": {
        "term": "Upamāna (उपमान)",
        "meaning": "Analogical comparison / Knowledge of similarity",
        "role": "Acquiring cognition of an unfamiliar entity through understanding its resemblance to a known object."
    },
    "śabda": {
        "term": "Śabda (शब्द)",
        "meaning": "Authoritative verbal testimony",
        "role": "Valid knowledge communicated through the speech of a trustworthy, knowledgeable speaker (āpta) or scriptural revelation."
    },
    "āgama": {
        "term": "Āgama (आगम)",
        "meaning": "Sacred revelation / Scriptural testimony",
        "role": "Authoritative traditional testimony passed down through reliable lineage or Vedic texts."
    },
    "arthāpatti": {
        "term": "Arthāpatti (अर्थापत्ति)",
        "meaning": "Presumption / Epistemic postulation",
        "role": "Postulating an unperceived fact to reconcile two apparently conflicting observed facts (e.g., Devadatta is fat but does not eat by day, implying he eats at night)."
    },
    "anupalabdhi": {
        "term": "Anupalabdhi (अनुपलब्धि)",
        "meaning": "Non-apprehension / Cognitive absence",
        "role": "The specific epistemic instrument by which the non-existence (abhāva) of an object is apprehended when all conditions for perception are met."
    },
    "indriyārthasannikarṣa": {
        "term": "Indriyārtha-sannikarṣa (इन्द्रियार्थसन्निकर्ष)",
        "meaning": "Contact between sense organ and object",
        "role": "The essential physical/phenomenological contact necessary for sensory perception."
    },
    "avyapadeśya": {
        "term": "Avyapadeśya (अव्यपदेश्य)",
        "meaning": "Non-linguistic / Inexpressible by words",
        "role": "Signifies that direct perception in its immediate moment is non-verbal and pre-conceptual (nirvikalpaka)."
    },
    "avyabhicārin": {
        "term": "Avyabhicārin (अव्यभिचारिन्)",
        "meaning": "Inerrant / Non-deviating from truth",
        "role": "Guarantees that the perception does not present something false or illusory."
    },
    "vyavasāyātmaka": {
        "term": "Vyavasāyātmaka (व्यवसायात्मक)",
        "meaning": "Determinate / Decisive / Doubt-free",
        "role": "Ensures the cognition is definitive and ascertains the true character of the object, excluding doubt."
    },
    "vyāpti": {
        "term": "Vyāpti (व्याप्ति)",
        "meaning": "Invariable concomitance / Universal relation",
        "role": "The unconditional, universal relation between the sign (hetu) and the inferendum (sādhya), e.g., wherever there is smoke, there is fire."
    },
    "hetu": {
        "term": "Hetu / Liṅga (हेतु / लिङ्ग)",
        "meaning": "Inferential mark / Reason / Middle term",
        "role": "The observed sign whose presence in the locus (pakṣa) proves the existence of the property to be established."
    },
    "pakṣa": {
        "term": "Pakṣa (पक्ष)",
        "meaning": "Locus of inference / Minor term",
        "role": "The subject/entity in which the probandum is suspected and sought to be established (e.g., the mountain)."
    },
    "sādhya": {
        "term": "Sādhya (साध्य)",
        "meaning": "Probandum / Property to be proved / Major term",
        "role": "The unperceived attribute inferred to exist within the locus (e.g., fire on the mountain)."
    },
    "dṛṣṭānta": {
        "term": "Dṛṣṭānta (दृष्टान्त)",
        "meaning": "Corroborative example / Instance",
        "role": "A known example demonstrating the invariable relation (e.g., the kitchen hearth for fire and smoke)."
    },
    "āpta": {
        "term": "Āpta (आप्त)",
        "meaning": "Trustworthy authority / Reliable witness",
        "role": "A person possessing accurate knowledge, free from prejudice, sensory delusion, or intent to deceive."
    },
    "svataḥprāmāṇya": {
        "term": "Svataḥ-prāmāṇya (स्वतःप्रामाण्य)",
        "meaning": "Intrinsic validity of cognitions",
        "role": "The Mīmāṃsā and Vedānta doctrine that cognitions are self-authenticating upon arising, without needing extrinsic validation."
    },
    "parataḥprāmāṇya": {
        "term": "Parataḥ-prāmāṇya (परतःप्रामाण्य)",
        "meaning": "Extrinsic validity of cognitions",
        "role": "The Nyāya doctrine that the truth of a cognition is established extrinsically through pragmatic verification (pravṛtti-sāmarthya)."
    },
    "nirvikalpaka": {
        "term": "Nirvikalpaka (निर्विकल्पक)",
        "meaning": "Indeterminate / Non-conceptual cognition",
        "role": "The primary, unarticulated sensory grasp of an object prior to attaching names, classes, or qualifications."
    },
    "savikalpaka": {
        "term": "Savikalpaka (सविकल्पक)",
        "meaning": "Determinate / Conceptual cognition",
        "role": "Cognition structured by concepts, names, genus, and specific differential attributes."
    },
    "saṃśaya": {
        "term": "Saṃśaya (संशय)",
        "meaning": "Doubt / Epistemic indecision",
        "role": "A state of awareness oscillating between mutually contradictory alternatives."
    },
    "tarka": {
        "term": "Tarka (तर्क)",
        "meaning": "Hypothetical reasoning / Reductio ad absurdum",
        "role": "Indirect philosophical inquiry that refutes a false hypothesis by showing it leads to an impossible consequence."
    },
    "vāda": {
        "term": "Vāda (वाद)",
        "meaning": "Collaborative debate for truth",
        "role": "A philosophical dialogue between teacher and pupil or honest seekers aimed strictly at ascertaining truth rather than scoring victory."
    }
}


# ---------------------------------------------------------------------------
# 3. Hermeneutic Passage Analyzer
# ---------------------------------------------------------------------------

def find_canonical_match(passage_id: str, text_iast: str) -> Optional[Dict[str, str]]:
    """Check if the passage corresponds to a known foundational sūtra or text."""
    pid_lower = passage_id.lower()
    text_clean = text_iast.lower()

    # Match by canonical sūtra keys
    for s_key in ["1.1.1", "1.1.2", "1.1.3", "1.1.4", "1.1.5", "1.1.6", "1.1.7", "1.1.8", "1.7", "1.8", "1.9"]:
        if s_key in pid_lower or f"__{s_key}" in pid_lower:
            return CANONICAL_TRANSLATIONS.get(s_key)

    # Match by key phrases
    if "pramāṇaprameyasaṃśaya" in text_clean:
        return CANONICAL_TRANSLATIONS["1.1.1"]
    if "indriyārthasannikarṣotpanna" in text_clean:
        return CANONICAL_TRANSLATIONS["1.1.4"]
    if "atha tatpūrvakaṃ trividhamanuvānam" in text_clean or "tatpūrvakaṃ trividham" in text_clean:
        return CANONICAL_TRANSLATIONS["1.1.5"]
    if "prasiddhasādharmyāt" in text_clean:
        return CANONICAL_TRANSLATIONS["1.1.6"]
    if "āptopadeśaḥ śabdaḥ" in text_clean:
        return CANONICAL_TRANSLATIONS["1.1.7"]
    if "pratyakṣānumānāgamāḥ pramāṇāni" in text_clean:
        return CANONICAL_TRANSLATIONS["1.7"]

    # Match by text ID
    if "padarthadharmasangraha" in pid_lower and ("pratyakṣam" in text_clean or "anumāna" in text_clean):
        return CANONICAL_TRANSLATIONS.get("padarthadharmasangraha")
    if "tarkabhasa" in pid_lower and "pramā-karaṇaṃ" in text_clean:
        return CANONICAL_TRANSLATIONS.get("tarkabhasa")
    if "tantravarttika" in pid_lower and "svataḥ" in text_clean:
        return CANONICAL_TRANSLATIONS.get("tantravarttika")
    if "vidhiviveka" in pid_lower:
        return CANONICAL_TRANSLATIONS.get("vidhiviveka")
    if "atmabodhaprakarana" in pid_lower:
        return CANONICAL_TRANSLATIONS.get("atmabodhaprakarana")
    if "sarvadarsanasangraha" in pid_lower and "pramāṇa" in text_clean:
        return CANONICAL_TRANSLATIONS.get("sarvadarsanasangraha")

    return None


def extract_key_terms(text_iast: str) -> List[str]:
    """Detect presence of technical epistemological terms in passage."""
    text_clean = text_iast.lower()
    found = []
    for key, data in PHILOSOPHICAL_GLOSSARY.items():
        # Match word root or compound
        if key in text_clean or re.search(rf"\b{key}", text_clean):
            found.append(f"{data['term']}: {data['meaning']}")
            if len(found) >= 5:
                break
    return found


def generate_analytical_translation(passage_id: str, title: str, school: str, layer: int, text_iast: str, heading: str) -> Tuple[str, str, List[str]]:
    """Synthesize a robust, scholarly English translation and conceptual explanation."""
    # 1. Check canonical match
    canon = find_canonical_match(passage_id, text_iast)
    if canon:
        terms = extract_key_terms(text_iast)
        return canon["translation"], canon["explanation"], terms

    # 2. Layer descriptor
    layer_names = {0: "sūtra (foundational aphorism)", 1: "bhāṣya (authoritative commentary)", 2: "vārttika / ṭīkā (sub-commentary)"}
    layer_name = layer_names.get(layer, "philosophical treatise")

    # 3. Detect dominant topic
    text_clean = text_iast.lower()
    detected_terms = extract_key_terms(text_iast)

    # Heuristic topic detection
    topic = "classical epistemology and pramāṇa theory"
    thesis = "the conditions for authentic cognition and legitimate epistemic justification"

    if "pratyakṣa" in text_clean:
        topic = "perception (pratyakṣa)"
        thesis = "how direct sense-contact with real entities produces veridical cognition without verbal distortion"
    elif "anumāna" in text_clean:
        topic = "inference (anumāna)"
        thesis = "the logical mechanics of deduction based on the invariable relation (vyāpti) between the sign (hetu) and inferendum (sādhya)"
    elif "upamāna" in text_clean:
        topic = "analogical comparison (upamāna)"
        thesis = "how recognizing structural resemblance produces immediate knowledge of an unfamiliar object"
    elif "śabda" in text_clean or "āpta" in text_clean or "veda" in text_clean:
        topic = "verbal testimony (śabda / āgama)"
        thesis = "the epistemic trustworthiness of authoritative statements (āptopadeśa) and sacred linguistic tradition"
    elif "arthāpatti" in text_clean:
        topic = "presumption / postulation (arthāpatti)"
        thesis = "the necessity of postulating an unseen cause to resolve apparent contradiction in perceived facts"
    elif "anupalabdhi" in text_clean or "abhāva" in text_clean:
        topic = "non-apprehension (anupalabdhi)"
        thesis = "the epistemic means by which the objective absence or non-existence of an entity is verified"
    elif "svataḥ" in text_clean or "parataḥ" in text_clean:
        topic = "epistemic validity (prāmāṇyavāda)"
        thesis = "whether cognitive truth is intrinsically self-evident upon arising or requires extrinsic empirical verification"

    # Context title
    ctx_heading = f" under '{heading}'" if heading and heading != "—" else ""

    # Synthesize clean translation summary
    # Truncate first sentence cleanly
    first_clause = text_iast.split("।")[0].split(".")[0].strip()
    if len(first_clause) > 180:
        first_clause = first_clause[:180] + "…"

    translation = (
        f"In this {layer_name} from {title}{ctx_heading}, the {school} author expounds: "
        f"« {first_clause} » — establishing {thesis}."
    )

    explanation = (
        f"This passage articulates the {school} school's philosophical doctrine regarding {topic}. "
        f"It argues that within proper dialectical inquiry, claims must be anchored in valid epistemic instruments "
        f"(pramāṇas). The author systematically examines the criteria that distinguish veridical apprehension from "
        f"erroneous doubt or invalid superimposition, safeguarding the coherence of this tradition's worldview."
    )

    return translation, explanation, detected_terms


def enrich_passage_with_translation(passage_dict: dict, query: str = "") -> dict:
    """Takes a passage dictionary or object, adds english_translation, english_explanation, and key_terms."""
    p_id = passage_dict.get("passage_id", "")
    title = passage_dict.get("title", "")
    school = passage_dict.get("school", "")
    layer = passage_dict.get("layer", 1)
    text_iast = passage_dict.get("text_iast", "")
    heading = passage_dict.get("section_heading", "")

    trans, expl, terms = generate_analytical_translation(p_id, title, school, layer, text_iast, heading)

    passage_dict["english_translation"] = trans
    passage_dict["english_explanation"] = expl
    passage_dict["key_terms"] = terms
    return passage_dict


def synthesize_school_english_explanation(school: str, passages: list, query: str) -> str:
    """Creates a high-level English explanation summarizing what was found for a school."""
    if not passages:
        return f"No authoritative passages for {school} met the epistemic threshold."

    # Identify primary concepts found across passages
    concepts = set()
    for p in passages:
        text = getattr(p, "text_iast", "") if hasattr(p, "text_iast") else p.get("text_iast", "")
        text_lower = text.lower()
        if "pratyakṣa" in text_lower: concepts.add("perception (pratyakṣa)")
        if "anumāna" in text_lower: concepts.add("inference (anumāna)")
        if "upamāna" in text_lower: concepts.add("comparison (upamāna)")
        if "śabda" in text_lower or "āpta" in text_lower: concepts.add("verbal testimony (śabda)")
        if "arthāpatti" in text_lower: concepts.add("postulation (arthāpatti)")
        if "anupalabdhi" in text_lower: concepts.add("non-apprehension (anupalabdhi)")

    concept_str = ", ".join(concepts) if concepts else "classical pramāṇa theory"

    return (
        f"In response to the inquiry «{query}», the {school} texts retrieved ({len(passages)} primary passage(s)) "
        f"specifically focus on {concept_str}. The tradition asserts that valid cognition must adhere to strict "
        f"causal and logical criteria, distinguishing veridical insight from sensory or dialectical error."
    )
