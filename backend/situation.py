"""Situation Understanding, Complex Multi-Theme Analysis, Scriptural Stories, and Concept Mapping Engine.

Handles ANY simple or complex real-life situation, question, or dilemma:
1. Crisis & Safety Detection (prioritizing immediate human support & helplines).
2. Out-of-Corpus & False Premise Transparency (honest limits without hallucination).
3. Multi-Theme Situation Scoring & Synthesis across 20 life themes.
4. Dynamic Story & Verse Retrieval across Purāṇas, Mahābhārata, Rāmāyaṇa, Upaniṣads, Yoga Vāsiṣṭha & Gītā.
"""

from __future__ import annotations
import re
from typing import Optional, List, Dict, Any
from backend.scriptural_stories import search_scriptural_stories
from backend.semantic_matcher import semantic_score_categories

# ---------------------------------------------------------------------------
# 1. Safety & Crisis Detection
# ---------------------------------------------------------------------------

CRISIS_PATTERNS = [
    r"\b(suicide|kill myself|want to die|end my life|self-harm|cutting myself|hanging myself)\b",
    r"\b(someone is abusing me|being beaten|domestic violence|physical abuse|in immediate danger)\b",
    r"\b(severely depressed and cannot go on|no reason to live)\b",
]

CRISIS_RESPONSE = {
    "is_safety_crisis": True,
    "understanding": (
        "I hear you, and my heart is right here with you. You are carrying an unbearable amount of pain right now. "
        "Please know that you do not have to carry this alone, and your life and safety matter deeply to those around you."
    ),
    "philosophical_teaching": (
        "In our deepest traditions, every human life is recognized as inherently precious. When we are in deep pain "
        "or danger, what we need is not philosophical theories, but the warm, steady hands of living people who can help hold us up."
    ),
    "source_grounding": (
        "Ancient wisdom reminds us that protecting physical safety and well-being is the foundation of all life. "
        "Please connect with caring professionals who are ready to support you right now."
    ),
    "application": (
        "Right now, please set aside questions and theories. Your immediate safety and healing come first. "
        "Please reach out to someone who is trained and ready to listen without judgment."
    ),
    "actionable_steps": [
        "Reach out immediately to someone you trust—a friend, family member, or teacher—and tell them: 'I am struggling and I need help.'",
        "In India: Call Tele-MANAS (24x7 Mental Health Helpline) at 14416 or 1800-891-4416 (toll-free).",
        "In India: Call Vandrevala Foundation Helpline at 9999 666 555 or AASRA at 91-9820466726.",
        "In the US / Canada: Call or text 988 (Suicide & Crisis Lifeline) or text HOME to 741741.",
        "In the UK: Call 111 (NHS) or 116 123 (Samaritans).",
        "If you are in physical danger or medical emergency, please call your local emergency services (112 / 911 / 999) right away."
    ],
    "reflective_thought": "Please hold on. You are not broken, you are simply overwhelmed. Reach out to one of these helplines right now.",
    "safety_message": "Immediate safety priority: Please connect with emergency services or crisis helplines."
}


def detect_safety_crisis(query: str) -> Optional[Dict[str, Any]]:
    """Detect immediate crisis, self-harm, or abuse signals."""
    q_lower = query.lower()
    for pattern in CRISIS_PATTERNS:
        if re.search(pattern, q_lower):
            return CRISIS_RESPONSE
    return None


# ---------------------------------------------------------------------------
# 2. Out-of-Corpus & False Premise Detection
# ---------------------------------------------------------------------------

OUT_OF_CORPUS_TEXTS = {
    "bhagavad gita": "the Bhagavad Gītā",
    "gita": "the Bhagavad Gītā",
    "gītā": "the Bhagavad Gītā",
    "upanishad": "the Upaniṣads",
    "upaniṣad": "the Upaniṣads",
    "chandogya": "the Chāndogya Upaniṣad",
    "brihadaranyaka": "the Bṛhadāraṇyaka Upaniṣad",
    "katha upanishad": "the Kaṭha Upaniṣad",
    "mandukya": "the Māṇḍūkya Upaniṣad",
    "samhita": "the Vedic Saṃhitās (Ṛgveda, Yajurveda, Sāmaveda, Atharvaveda)",
    "rigveda": "the Ṛgveda Saṃhitā",
    "brahmana": "the Brāhmaṇa literature",
    "manusmriti": "the Manusmṛti",
}

NON_VEDIC_CANONICAL_TEXTS = {
    "bible": "the Christian Bible",
    "quran": "the Holy Qur'an",
    "koran": "the Holy Qur'an",
    "torah": "the Hebrew Torah",
    "talmud": "the Talmud",
    "book of mormon": "the Book of Mormon",
}

MODERN_ANACHRONISM_TERMS = [
    "quantum", "entanglement", "relativity", "einstein", "computing",
    "artificial intelligence", "subatomic", "laser", "nuclear"
]

PERSONAL_GUIDANCE_CUES = [
    "motivate", "motivation", "inspire", "inspiration", "story", "stories", "help me", "feeling",
    "anxious", "anxiety", "sad", "lost", "lonely", "scared", "fear", "anger", "angry", "grief",
    "heartbreak", "betrayed", "cheated", "confidence", "courage", "peace", "purpose", "burnout",
    "advice", "life", "struggling", "purana", "purāṇa", "epic", "epics", "going through",
    "fail", "failed", "failure", "guilt", "regret", "stress", "overthinking", "jealous", "patience"
]

SARIT_EPISTEMOLOGY_TERMS = [
    "pratyakṣa", "pratyaksha", "anumāna", "anumana", "pramāṇa", "pramana", "upamāna", "upamana",
    "śabda", "shabda", "nyāya", "nyaya", "vaiśeṣika", "vaisesika", "mīmāṃsā", "mimamsa",
    "patañjali", "patanjali", "gotama", "tarka", "vyāpti", "vyapti", "sūtra", "sutra",
    "bhāṣya", "bhasya", "advaita", "hetvābhāsa", "arthāpatti", "anupalabdhi", "apavarga",
    "darśana", "darsana", "sarit", "school", "schools", "citta"
]


def detect_out_of_corpus(query: str) -> Optional[str]:
    """Detect if the user is asking for specific academic verse lookups not in the SARIT index."""
    q_lower = query.lower()
    is_personal_guidance = any(cue in q_lower for cue in PERSONAL_GUIDANCE_CUES)

    # 1. Non-Vedic canonical texts
    for trigger, text_name in NON_VEDIC_CANONICAL_TEXTS.items():
        if re.search(rf"\b{trigger}\b", q_lower) and not is_personal_guidance:
            return (
                f"Our companion specializes in classical Indian philosophy, Vedic epistemology, "
                f"and wisdom from the Bhagavad Gītā, Upaniṣads, Rāmāyaṇa, Mahābhārata, and Purāṇas. "
                f"For verified scholarly study of {text_name}, please consult dedicated canonical resources."
            )

    # 2. Specific academic verse citation lookups in texts outside the SARIT XML index
    for trigger, text_name in OUT_OF_CORPUS_TEXTS.items():
        if re.search(rf"\b{trigger}\b", q_lower):
            has_specific_verse_num = bool(re.search(r"\b(verse\s+\d+|chapter\s+\d+|\d+[\.:]\d+|śloka\s+\d+)\b", q_lower))
            if has_specific_verse_num and not is_personal_guidance:
                return (
                    f"I want to be completely honest with you: our verified library currently indexes 9 classical treatises "
                    f"from the SARIT critical editions (covering Nyāya, Yoga, Vaiśeṣika, Mīmāṃsā, and Advaita Vedānta). "
                    f"It does not currently include {text_name} in the full-text search index. Because I care about giving you "
                    f"authentic, verified truth rather than inventing academic citations, I must let you know that I cannot "
                    f"run a verified corpus lookup on that specific verse."
                )
    return None


def detect_false_premise(query: str) -> Optional[str]:
    """Detect anachronistic claims attributing modern scientific theories to ancient texts."""
    q_lower = query.lower()
    for term in MODERN_ANACHRONISM_TERMS:
        if term in q_lower and any(school in q_lower for school in ["nyaya", "yoga", "patanjali", "gotama", "vaisesika", "mimamsa", "vedic"]):
            return (
                f"As your friend, I want to share the real truth: classical Sanskrit treatises are profound works on epistemology, "
                f"consciousness, logic, and ethics. They do not speak about modern scientific theories such as '{term}'. "
                f"Trying to force modern {term} onto ancient verses would be an anachronistic projection. Let us appreciate these texts "
                f"for the deep human wisdom they truly offer."
            )
    return None


# ---------------------------------------------------------------------------
# 3. 20 Comprehensive Life Situation Themes (Simple + Complex)
# ---------------------------------------------------------------------------

SITUATION_CATEGORIES: List[Dict[str, Any]] = [
    {
        "id": "exam_anxiety_failure",
        "label": "Exam & Performance Pressure",
        "semantic_examples": [
            "I have a crucial exam tomorrow and I'm panicking",
            "I failed my semester exams and I feel like an absolute failure",
            "I cannot concentrate on studying and my mind keeps wandering",
            "The academic pressure and fear of disappointing my parents is crushing me",
            "Scared of failing my competitive exam or college test",
            "Test anxiety, bad marks, and feeling overwhelmed with coursework",
            "My mind goes completely blank inside the examination hall",
            "Struggling to prepare for finals and doubting my intelligence"
],
        "patterns": [
            r"\b(exam|test|study|studying|fail|failing|failure|grade|marks|concentrat|focus|overwhelm|anxious|anxiety|panic)\b",
            r"\b(scared of failing|cannot concentrate|pressure to perform)\b"
        ],
        "understanding": (
            "I hear you, my friend. It takes real honesty to admit when you are feeling overwhelmed, and what you are going through right now "
            "is so very human. The pressure of studying, the fear of disappointing yourself or others, and feeling your mind spin out of focus "
            "can feel like an immense weight."
        ),
        "philosophical_teaching": (
            "In Yoga and Nyāya philosophy, thinkers showed that anxiety (citta-vṛtti) doesn't come from the books or the exam itself—it comes "
            "from the mind racing ahead into an imagined future. Patañjali gives us two anchors: 'abhyāsa' (patient, steady effort one step at a time) "
            "and 'vairāgya' (releasing outcome-anxiety). Nyāya adds that suffering (duḥkha) eases when we replace fearful assumptions with calm effort (prayatna)."
        ),
        "source_concepts": ["abhyāsa", "vairāgya", "citta", "vṛtti", "duḥkha", "vyavasāya"],
        "application": (
            "Right now, panic is consuming the mental energy you need for understanding. What truly belongs to you is only this present hour: "
            "one small concept, one clean page, and treating yourself with patient kindness."
        ),
        "actionable_steps": [
            "Close your eyes for 60 seconds right now, drop your shoulders, and take three long, slow exhales.",
            "Shrink your mountain: pick just one single topic or page to study for 25 minutes, putting your phone in another room.",
            "Practice 'vairāgya': when your mind whispers 'what if I fail?', answer gently: 'Right now I am practicing abhyāsa on this one paragraph.'",
            "Take care of your body: drink water, eat something nourishing, and sleep tonight."
        ],
        "reflective_thought": "Your worth as a human being is not measured by an exam paper. Take it one gentle step at a time."
    },
    {
        "id": "competing_duties_conflict",
        "label": "Competing Duties & Moral Dilemmas",
        "semantic_examples": [
            "Torn between taking care of elderly parents and moving for my career",
            "Caught between my duty to my family and what is best for my own life",
            "A painful moral dilemma where both choices will hurt someone",
            "Should I choose loyalty to a friend or report the honest truth",
            "Competing ethical obligations pulling me in opposite directions",
            "Torn between two promises I made to two different people",
            "What is my real dharma when duty to family clashes with my conscience"
],
        "patterns": [
            r"\b(conflict between|two responsibilities|dilemma|torn between|choose between|duty|duties|ethical)\b",
            r"\b(what is my duty|competing obligations|hard decision)\b"
        ],
        "understanding": (
            "I can feel how torn your heart is right now. Standing at a crossroads between two genuine responsibilities—where answering one feels like "
            "letting down the other—is one of the most painful moral dilemmas a person can experience."
        ),
        "philosophical_teaching": (
            "In Indian ethical philosophy, duty (dharma) is never a rigid, one-size-fits-all slogan. Mīmāṃsā thinkers (like Maṇḍana Miśra in the Vidhiviveka) "
            "examined how obligations (vidhi) interact when life gets messy, teaching that true duty is rooted in compassion and harm minimization. "
            "Nyāya adds 'tarka'—clear, calm reasoning—to weigh real consequences rather than acting out of panic or guilt."
        ),
        "source_concepts": ["dharma", "vidhi", "pravṛtti", "tarka", "doṣa"],
        "application": (
            "When two good duties collide, there is rarely a choice where nobody feels disappointed. Look honestly at where the most immediate, "
            "irreversible harm lies, communicate openly with those involved, and act with a sincere heart."
        ),
        "actionable_steps": [
            "Ask the harm-reduction question: 'If I pause or delegate part of one commitment for 48 hours, which situation would suffer irremediable harm?'",
            "Speak transparently with the people involved early instead of carrying the burden in silence.",
            "Release false guilt: feeling sorrow over a hard trade-off is proof of your empathy, not of moral failure."
        ],
        "reflective_thought": "Dharma is not about finding an effortless answer; it is about choosing with sincere love, truthfulness, and courage."
    },
    {
        "id": "family_conflict_loyalty",
        "label": "Family Pressure & Loyalty Conflict",
        "semantic_examples": [
            "My parents want me to do engineering or medicine but I hate it",
            "My family is forcing me into an arranged marriage I don't want",
            "My parents never support my passions and call my dreams useless",
            "Tired of constant screaming and toxic arguments at home",
            "I feel like a constant disappointment to my mother and father",
            "My relatives are constantly comparing me to successful cousins",
            "Living in a suffocating household where my boundaries are ignored"
],
        "patterns": [
            r"\b(parents|father|mother|mom|dad|family|relatives|sibling|brother|sister|in-laws)\b",
            r"\b(family pressure|parents angry|disappointed my parents|toxic family|forced by family)\b"
        ],
        "understanding": (
            "Navigating tension or heavy expectations with the people closest to you—your parents or family—touches a very tender wound. "
            "You want to love and respect them, yet you also feel crushed, misunderstood, or pressured to be someone you aren't."
        ),
        "philosophical_teaching": (
            "Across the Purāṇas and Rāmāyaṇa, thinkers drew a vital line between loving your family and surrendering your conscience. "
            "In Mīmāṃsā and Dharmaśāstra, genuine duty (dharma) includes truthfulness (satya) and non-harm (ahiṃsā) toward yourself as well as others."
        ),
        "source_concepts": ["dharma", "satya", "ahiṃsā", "tarka", "śānti"],
        "application": (
            "You can speak with warmth and respect while still holding firm boundaries around your mental health and life choices. "
            "Separate their fear for your future from your actual worth."
        ),
        "actionable_steps": [
            "Wait until emotions cool before having a serious conversation; speak in 'I feel' statements rather than accusations.",
            "Recognize when family pressure comes from their own unhealed fears rather than your inadequacy.",
            "Identify one calm, respectful boundary you can hold this week without turning bitter."
        ],
        "reflective_thought": "Honoring your family does not mean erasing yourself. Calm truth and gentle firmness can coexist."
    },
    {
        "id": "financial_loss_poverty",
        "label": "Financial Stress & Material Hardship",
        "semantic_examples": [
            "I lost my job and I have no money left to pay rent",
            "Drowning in debt, loans, credit cards, and overdue bills",
            "Terrified of poverty and not being able to provide for my family",
            "Unemployed for months, getting rejected from every interview",
            "My business went bankrupt and I lost my life savings",
            "Can't afford basic necessities and feeling ashamed of being broke",
            "Financial stress is keeping me awake all night with panic"
],
        "patterns": [
            r"\b(money|financial|debt|poor|poverty|broke|salary|jobless|unemployed|rent|bills|fired|laid off)\b"
        ],
        "understanding": (
            "Carrying financial worry or losing stability feels terrifying—it affects your sleep, your dignity, and every corner of your day. "
            "Please know that your struggle with money does not reduce your value as a human being."
        ),
        "philosophical_teaching": (
            "Classical Indian ethics recognizes 'artha' (material livelihood) as a valid pillar of life—never something to be ashamed of needing—yet "
            "it distinguishes artha from ātman (your inner dignity). Both Purāṇic stories and Nyāya remind us to face practical scarcity with clear-headed planning (pramāṇa) rather than shame."
        ),
        "source_concepts": ["artha", "dharma", "pramāṇa", "prayatna", "dhṛti"],
        "application": (
            "Shame freezes you; clarity frees you. Look at the numbers calmly, ask for practical help without embarrassment, and take one concrete step today."
        ),
        "actionable_steps": [
            "Write down your exact immediate priorities (essentials for the next 14 days) to replace vague dread with concrete numbers.",
            "Reach out to one trusted contact, mentor, or community resource—asking for help is strength, not defeat.",
            "Dedicate a focused block of time today to one practical step (updating a CV, applying, or cutting one non-essential expense)."
        ],
        "reflective_thought": "An empty pocket is a temporary condition; your character, resourcefulness, and dignity remain intact."
    },
    {
        "id": "betrayal_broken_trust",
        "label": "Betrayal & Broken Trust",
        "semantic_examples": [
            "My girlfriend cheated on me and my heart is completely shattered",
            "My boyfriend or spouse had an affair behind my back",
            "My closest friend betrayed my deepest secrets and lied to me",
            "Stabbed in the back by a trusted colleague or business partner",
            "Someone I loved and trusted with my life used me and discarded me",
            "Broken trust in a relationship, feeling foolish for believing them",
            "I don't know how I can ever trust another human being again"
],
        "patterns": [
            r"\b(betray|betrayed|cheated|lied to|stabbed in the back|used me|broken trust|unfairly treated)\b"
        ],
        "understanding": (
            "Being betrayed or treated unfairly by someone you trusted leaves a sharp, disorienting ache. It makes you question your own judgment "
            "and wonder who you can ever trust again."
        ),
        "philosophical_teaching": (
            "In Nyāya, wisdom includes 'parīkṣā' (careful discernment of character) alongside compassion. The Mahābhārata shows that forgiving in your heart "
            "does not mean forgetting wisdom or keeping unsafe boundaries—it means refusing to let someone else's dishonesty poison your own soul."
        ),
        "source_concepts": ["viveka", "satya", "kṣamā", "upekṣā", "citta"],
        "application": (
            "Grieve the broken trust honestly, protect your boundaries firmly, and refuse to become cynical because of one person's choices."
        ),
        "actionable_steps": [
            "Pause major retaliation or confrontations while the sting is fresh.",
            "Acknowledge clearly what boundary was crossed so you don't gaslight yourself.",
            "Keep your heart open to the trustworthy people who have stood by you."
        ],
        "reflective_thought": "Someone else's lack of integrity reflects their path, never your worth."
    },
    {
        "id": "burnout_exhaustion_emptiness",
        "label": "Burnout & Deep Exhaustion",
        "semantic_examples": [
            "I feel like nobody notices how hard I work and I am exhausted",
            "Working 14-hour days, completely burned out and running on empty",
            "Mentally, physically, and emotionally drained with zero energy left",
            "Waking up feeling numb, overwhelmed, and unable to get out of bed",
            "Pushing myself to the brink for months without a single day of rest",
            "Chronic exhaustion where even taking a shower feels like a chore",
            "I feel like a machine that is about to break down from stress"
],
        "patterns": [
            r"\b(burnout|burned out|exhausted|drained|numb|running on empty|so tired|cant keep going|fatigued)\b"
        ],
        "understanding": (
            "You sound deeply depleted—like you've been pushing yourself for so long that even small tasks feel like climbing a cliff. "
            "Exhaustion isn't a character flaw; it is your body and mind signaling that they need genuine care."
        ),
        "philosophical_teaching": (
            "The Yoga Vāsiṣṭha and Pātañjala Yoga teach that forcing an exhausted mind only creates more turbulence (rajas/tamas). "
            "True action (karma) flows from inner restoration (śānti), not frantic depletion."
        ),
        "source_concepts": ["śānti", "citta", "vṛtti", "prāṇa", "viveka"],
        "application": (
            "Give yourself permission to drop non-essential demands for the next 24–48 hours. Rest is part of the work, not its opposite."
        ),
        "actionable_steps": [
            "Cancel or postpone one non-urgent obligation today without apologizing excessively.",
            "Step away from screens for 30 minutes and let your eyes and nervous system rest.",
            "Prioritize sleep, hydration, and a quiet meal before trying to solve big life questions."
        ],
        "reflective_thought": "Even the bow must be unstrung at night so it does not lose its strength."
    },
    {
        "id": "guilt_regret_redemption",
        "label": "Guilt, Regret & Starting Clean",
        "semantic_examples": [
            "I made a terrible mistake in the past and I cannot forgive myself",
            "I hurt someone I loved deeply and I am haunted by the guilt every day",
            "Ashamed of the shameful things I did years ago and can't let go",
            "Can someone who has made massive mistakes ever start clean and find peace",
            "Living with constant remorse and wishing I could turn back the clock",
            "I ruined a good relationship because of my own foolishness",
            "The guilt in my chest is so heavy that I feel unworthy of happiness"
],
        "patterns": [
            r"\b(guilt|guilty|regret|ashamed|shame|messed up|big mistake|forgive myself|ruined everything|cant undo)\b"
        ],
        "understanding": (
            "Carrying heavy regret or shame about past mistakes feels like dragging a chain behind you. Yet the very fact that it bothers your "
            "conscience proves that you care about doing better."
        ),
        "philosophical_teaching": (
            "Purāṇic wisdom and Yoga reject fatalism about past mistakes. In Yoga psychology, a sincere change of intention (saṅkalpa) and "
            "reparative action begin rewriting old patterns (saṃskāras) immediately."
        ),
        "source_concepts": ["viveka", "satya", "abhyāsa", "kṣamā", "śuddhi"],
        "application": (
            "Distinguish healthy remorse ('I want to make this right and grow') from toxic shame ('I am permanently bad'). Own what you can repair, and release the rest."
        ),
        "actionable_steps": [
            "If an honest apology or small repair is possible and safe, make it cleanly without excuses.",
            "Write down the exact lesson you will carry forward so the mistake isn't wasted.",
            "Practice self-forgiveness: treat yourself with the grace you would offer a repentant friend."
        ],
        "reflective_thought": "Every saint has a past, and every sincere seeker has a future. Begin clean from this moment."
    },
    {
        "id": "patience_waiting_unanswered",
        "label": "Patience & Slow Progress",
        "semantic_examples": [
            "I have been working so hard for years but I see zero progress or results",
            "Losing all patience because nothing in my life is moving forward",
            "Tired of waiting for a breakthrough that never seems to arrive",
            "Feeling stuck in place while all my peers are advancing in life",
            "How do I maintain hope and patience when all doors seem closed",
            "My prayers and efforts feel unanswered and I am losing stamina",
            "Slow progress is making me feel hopeless and ready to quit"
],
        "patterns": [
            r"\b(waiting|patience|taking so long|no results|unanswered|delayed|nothing is changing|stuck for months|years)\b"
        ],
        "understanding": (
            "Doing the right things and still seeing no visible breakthrough is quietly exhausting. It is natural to wonder if your effort is even making a difference."
        ),
        "philosophical_teaching": (
            "Patañjali describes steady practice as 'dīrgha-kāla-nairantarya-satkāra'—done patiently over a long stretch of time without losing heart. "
            "Purāṇic stories remind us that transformation happens quietly beneath the surface long before it becomes visible."
        ),
        "source_concepts": ["abhyāsa", "dhṛti", "prayatna", "śraddhā", "kāla"],
        "application": (
            "Notice the subtle inner shifts—more patience, more skill, clearer values—even while external results are still ripening."
        ),
        "actionable_steps": [
            "List three tiny signs of growth in yourself over the last 6 months that you usually overlook.",
            "Adjust your strategy if a method isn't working, without abandoning your core goal.",
            "Take a small breath and focus only on today's faithful step."
        ],
        "reflective_thought": "A seed buried in dark soil isn't failing—it is growing roots before it breaks into sunlight."
    },
    {
        "id": "addiction_craving_selfcontrol",
        "label": "Craving, Habits & Self-Control",
        "semantic_examples": [
            "Addicted to mindless phone scrolling, social media, and wasting hours",
            "Struggling with lust, pornography, and complete lack of impulse control",
            "Can't stop binge eating junk food or drinking when stressed",
            "Relapsing again into toxic habits after promising myself I would quit",
            "Slave to my immediate cravings and lacking all willpower",
            "Compulsive behavior that is sabotaging my health and potential",
            "How to build iron self-discipline against instant gratification"
],
        "patterns": [
            r"\b(addict|addiction|craving|temptation|bad habit|relapse|cant stop|scrolling|compulsive|urge)\b"
        ],
        "understanding": (
            "Feeling pulled by a habit or craving you genuinely want to break can make you feel powerless and frustrated with yourself. "
            "You are not weak—habits run on automatic neurological grooves."
        ),
        "philosophical_teaching": (
            "In Yoga and Nyāya, repeated actions create subtle mental grooves (vāsanā / saṃskāra). You don't erase a groove by hating yourself; "
            "you weaken it by introducing friction, pausing between urge and action (pratipakṣa-bhāvana), and building a healthier replacement."
        ),
        "source_concepts": ["abhyāsa", "vairāgya", "saṃskāra", "citta", "dama"],
        "application": (
            "Aim for a 5-minute pause when an urge hits, rather than swearing perfection forever."
        ),
        "actionable_steps": [
            "Add friction to the trigger (log out, move the phone/item out of reach, change rooms).",
            "When a craving hits, wait 10 minutes and drink a glass of water—most urges peak and pass like a wave.",
            "If you slip, restart immediately without the 'all-or-nothing' shame spiral."
        ],
        "reflective_thought": "Freedom is built one paused breath at a time."
    },
    {
        "id": "fear_courage_confidence",
        "label": "Fear, Self-Doubt & Courage",
        "semantic_examples": [
            "I am terrified of my job interview tomorrow morning",
            "Crippling stage fright and panic when having to speak in public",
            "Paralyzed by self-doubt, imposter syndrome, and feeling inadequate",
            "Terrified of taking risks or stepping outside my comfort zone",
            "Overwhelming fear of the future, failure, and being judged by others",
            "My hands are shaking with anxiety before a big confrontation or presentation",
            "How do I summon courage when my whole body feels terrified"
],
        "patterns": [
            r"\b(scared|afraid|fear|terrified|lack confidence|no confidence|timid|nervous|stage fright|coward)\b"
        ],
        "understanding": (
            "Fear has a way of shrinking our world until even ordinary steps feel intimidating. Feeling afraid doesn't mean you lack courage—courage only exists when fear is present."
        ),
        "philosophical_teaching": (
            "The Upaniṣads declare 'abhayam' (fearlessness) to be rooted in knowing your deeper steadiness. Nyāya shows that fear often grows from "
            "unexamined imagination (kalpanā) rather than direct present reality (pratyakṣa)."
        ),
        "source_concepts": ["abhaya", "pratyakṣa", "tarka", "dhṛti", "ātman"],
        "application": (
            "Bring your attention out of 'what if everything goes wrong?' and into 'what is actually happening in this room right now?'"
        ),
        "actionable_steps": [
            "Name the specific fear out loud—vague dread shrinks when put into concrete words.",
            "Take one tiny brave action today (send the email, ask the question, step up for 2 minutes).",
            "Anchor your posture: stand tall, exhale slowly, and remind yourself you have survived hard days before."
        ],
        "reflective_thought": "Courage is not the absence of fear; it is taking one steady step while your knees are still shaking."
    },
    {
        "id": "ego_pride_humility",
        "label": "Pride, Ego & Humbling Moments",
        "semantic_examples": [
            "I was insulted and humiliated in front of others and my ego hurts",
            "Struggling with pride, arrogance, and needing to always be right",
            "How to receive harsh criticism without getting angry and defensive",
            "Embarrassed by a public failure and obsessing over my reputation",
            "My pride is stopping me from apologizing to someone I hurt",
            "Feeling superior to others and realizing it's making me lonely",
            "Learning how to be genuinely humble without losing self-respect"
],
        "patterns": [
            r"\b(ego|pride|humiliated|embarrassed|arrogant|humbled|insulted|hurt my pride|reputation)\b"
        ],
        "understanding": (
            "Having your pride bruised or feeling embarrassed in front of others stings deeply. Our minds scramble to defend our image."
        ),
        "philosophical_teaching": (
            "Advaita Vedānta and Purāṇic wisdom distinguish the fragile ego-image (ahaṅkāra) from your true inner worth (ātman). "
            "When the ego is humbled, it hurts—yet it often clears away illusions and makes us more grounded and authentic."
        ),
        "source_concepts": ["ahaṅkāra", "ātman", "viveka", "vinaya", "śānti"],
        "application": (
            "Let go of defending a flawless image. Real dignity comes from learning openly and treating everyone with humility."
        ),
        "actionable_steps": [
            "Take a deep breath before reacting defensively to criticism or embarrassment.",
            "Ask honestly: 'Is there 10% truth here I can learn from, while letting the rest go?'",
            "Remind yourself that everyone stumbles—real strength laughs gently at itself and moves on."
        ],
        "reflective_thought": "A tree heavy with real fruit bends low; only empty branches stand stiff."
    },
    {
        "id": "leadership_responsibility",
        "label": "Leadership & Heavy Responsibility",
        "semantic_examples": [
            "Carrying heavy responsibility as a leader or manager of a team",
            "Having to make painful, unpopular decisions that disappoint people",
            "Everyone depends on me for answers and the pressure is suffocating",
            "Carrying the weight of an entire company, family, or community",
            "Feeling lonely in leadership and having no one to confide in",
            "Balancing kindness and firmness when managing difficult people",
            "The heavy burden of making life-altering choices for others"
],
        "patterns": [
            r"\b(leader|leadership|team|managing|responsible for others|unpopular decision|people depend on me|boss)\b"
        ],
        "understanding": (
            "Carrying responsibility for other people—making calls that won't please everyone—can feel deeply isolating."
        ),
        "philosophical_teaching": (
            "In Rājadharma (Mahābhārata Śānti Parva) and Vidura Nīti, wise leadership is grounded in 'ānṛśaṃsya' (non-cruelty), "
            "consulting honest advisors (āpta), and choosing long-term fairness over short-term applause."
        ),
        "source_concepts": ["dharma", "tarka", "āpta", "viveka", "dhṛti"],
        "application": (
            "Listen deeply to those affected, make the fairest decision your clarity allows, and communicate it with steadiness and respect."
        ),
        "actionable_steps": [
            "Consult one grounded, honest person who will tell you the truth rather than flatter you.",
            "Explain the 'why' behind hard decisions with empathy and transparency.",
            "Release the need to be liked by everyone—aim instead to be fair and trustworthy."
        ],
        "reflective_thought": "Steady leadership is measured by fairness and care under pressure, not universal applause."
    },
    {
        "id": "doubt_indecision_confusion",
        "label": "Doubt & Indecision",
        "semantic_examples": [
            "Completely paralyzed by doubt, unable to decide between two paths",
            "Second-guessing every decision I make out of fear of regret",
            "Lost in mental fog, feeling confused about what is true or right",
            "Lost my faith and questioning everything I once believed in",
            "Constantly seeking reassurance from others because I don't trust myself",
            "Overwhelmed by ambiguity and unable to find a clear answer",
            "Afraid of committing to a choice in case I ruin my future"
],
        "patterns": [
            r"\b(doubt|confused|indecisive|cannot decide|uncertain|skeptical|paralyzed|hesitat|suspicio)\b",
            r"\b(don't know what to believe|fear of making a mistake)\b"
        ],
        "understanding": (
            "I understand that feeling of standing in fog, unable to see two steps ahead, second-guessing yourself out of fear of regret."
        ),
        "philosophical_teaching": (
            "In Nyāya epistemology, Akṣapāda Gotama honored doubt (saṃśaya) as a natural gateway to wisdom. The ancient cure isn't reckless impulse, "
            "but applying 'pramāṇa' (verifiable facts) and 'tarka' (reasoned inquiry) to separate reality from fear."
        ),
        "source_concepts": ["saṃśaya", "pramāṇa", "pratyakṣa", "anumāna", "tarka", "nirṇaya"],
        "application": (
            "Waiting for 100% certainty keeps you trapped. Separate direct facts from catastrophizing, and test one small reversible step."
        ),
        "actionable_steps": [
            "Draw two columns on paper: 'Facts I Know with Certainty' vs. 'Stories & Fears My Brain Is Creating.'",
            "Consult an 'āpta'—a wise, caring mentor with no personal agenda to pressure you.",
            "Take one small, low-risk action today; real feedback dissolves fog faster than rumination."
        ],
        "reflective_thought": "Doubt is just an invitation to look with clearer eyes. Be patient as truth unfolds step by step."
    },
    {
        "id": "discipline_procrastination_distraction",
        "label": "Procrastination & Distraction",
        "semantic_examples": [
            "Chronic procrastination putting off urgent work until the last hour",
            "Mind constantly distracted by notifications, tabs, and daydreams",
            "Zero motivation to start working even though deadlines are tomorrow",
            "Wasting the whole day on trivial distractions and feeling disgusted with myself",
            "How to beat laziness and build a consistent daily routine",
            "Starting projects with enthusiasm but always giving up halfway",
            "Struggling to stay focused for more than ten minutes at a time"
],
        "patterns": [
            r"\b(procrastinat|lazy|distract|discipline|habit|wasting time)\b",
            r"\b(struggling to be disciplined|lack of motivation)\b"
        ],
        "understanding": (
            "That cycle of procrastinating, feeling guilty, and avoiding the task even more is exhausting. You are not lazy; you are carrying friction that needs a gentler approach."
        ),
        "philosophical_teaching": (
            "Patañjali noted that inertia (ālasya) and distraction (pramāda) are natural obstacles. The remedy is never brutal self-criticism—it is "
            "'abhyāsa' practiced with patience and gentle returning without anger."
        ),
        "source_concepts": ["abhyāsa", "pramāda", "ālasya", "citta", "vṛtti"],
        "application": (
            "Motivation is weather; steady habits are the ground beneath your feet. Lower the barrier to begin and forgive yourself when you wander."
        ),
        "actionable_steps": [
            "Use the 2-Minute Gateway: commit to touching the task for just two minutes.",
            "Design your environment: move your phone to another room and clear your desk.",
            "Celebrate restarting: the victory is catching yourself and returning gently."
        ],
        "reflective_thought": "Strength is built not by forcing yourself into submission, but by returning gently and persistently to your purpose."
    },
    {
        "id": "grief_loss_hardship",
        "label": "Grief & Painful Loss",
        "semantic_examples": [
            "Someone I love dearly passed away and the grief is unbearable",
            "Crying uncontrollably over the death of my parent, partner, or child",
            "Experiencing profound heartbreak, tragedy, and emptiness after loss",
            "How do I survive when a loved one is gone forever",
            "Mourning the death of a close friend or family member",
            "The ache of bereavement feels like a physical hole in my chest",
            "Grieving a loss that has turned my entire world upside down"
],
        "patterns": [
            r"\b(grief|grieving|lost someone|death|mourning|heartbroken|tragedy|painful loss|suffering deeply)\b"
        ],
        "understanding": (
            "My heart aches with you. Experiencing profound loss leaves an emptiness words can barely touch. Please let yourself simply be without pretending to be fine."
        ),
        "philosophical_teaching": (
            "Classical Indian wisdom never diminishes sorrow (duḥkha). Sorrow is the natural, sacred reflection of deep love. Advaita and Yoga remind us "
            "of enduring peace (śānti), yet never ask us to numb our humanity."
        ),
        "source_concepts": ["duḥkha", "ātman", "śānti", "viveka"],
        "application": (
            "Do not rush yourself to heal on anyone else's timeline. Allow yourself to rest, accept kindness, and honor the love shared."
        ),
        "actionable_steps": [
            "Give yourself permission to grieve freely today.",
            "Anchor in basic bodily care: warm water, simple food, five minutes in sunlight.",
            "Let a trusted friend sit with you, even in complete silence."
        ],
        "reflective_thought": "The love you shared leaves an imprint time cannot erase. May peace gently find its way into your heart."
    },
    {
        "id": "anger_frustration_conflict",
        "label": "Anger & Frustration",
        "semantic_examples": [
            "What does Bhagavad Gita say about anger?",
            "I have uncontrollable rage and explode at people I care about",
            "Furious and burning with resentment toward someone who wronged me",
            "Holding intense bitterness and wanting revenge on an enemy",
            "Losing my temper over small things and screaming in frustration",
            "How to cool the burning fire of anger before it ruins my life",
            "Feeling like punching a wall out of sheer rage and frustration"
],
        "patterns": [
            r"\b(anger|angry|mad|furious|irritat|fight|argument|resentment|hate|screamed|lost temper)\b"
        ],
        "understanding": (
            "I hear how intensely charged and hurt you feel right now. Anger is often a shield for deep hurt or feeling unheard."
        ),
        "philosophical_teaching": (
            "In Yoga and Nyāya psychology, anger (krodha/dveṣa) clouds the intellect (buddhi). Patañjali (Yogasūtra 1.33) prescribes "
            "'citta-prasādanam'—cultivating 'upekṣā' (equanimous non-reactivity) and 'karuṇā' (compassion) before acting."
        ),
        "source_concepts": ["krodha", "dveṣa", "citta", "śānti", "ahiṃsā", "upekṣā"],
        "application": (
            "Anger gives energy, but steals wisdom. Step away, cool the internal fire, and speak only when you have calm clarity."
        ),
        "actionable_steps": [
            "Call a 30-minute freeze on sending any heated text or email.",
            "Release physical tension with a brisk walk or cool water.",
            "Ask: 'What real boundary do I need to set calmly and firmly?'"
        ],
        "reflective_thought": "Holding onto anger is like holding hot coal; you get burned first. Choose peace."
    },
    {
        "id": "loneliness_relationships_heartbreak",
        "label": "Loneliness & Heartbreak",
        "semantic_examples": [
            "I have no friends and feel completely isolated from the world",
            "Heartbroken after a painful breakup, crying alone every night",
            "Feeling like an outcast whom nobody truly loves or understands",
            "Living in a new city completely alone with no one to talk to",
            "Eating meals alone in silence, wishing for genuine companionship",
            "Feeling rejected, abandoned, and invisible to the people around me",
            "Deep emotional loneliness even when surrounded by crowds"
],
        "patterns": [
            r"\b(lonely|alone|isolated|nobody cares|heartbreak|breakup|friend left|no friends|rejected|abandoned)\b"
        ],
        "understanding": (
            "I can feel the loneliness in your words. Feeling isolated or rejected cuts into our deepest human desire for belonging."
        ),
        "philosophical_teaching": (
            "In Vedānta and Yoga, the Self (ātman) is never truly deficient. Patañjali teaches 'maitrī' (warm benevolence) and reminds us "
            "that solitude can become a sanctuary of inner friendship."
        ),
        "source_concepts": ["maitrī", "karuṇā", "ātman", "śānti", "citta"],
        "application": (
            "Loneliness is an emotion speaking, not destiny. Start by becoming a kind friend to yourself first."
        ),
        "actionable_steps": [
            "Send one low-pressure message to someone: 'Hey, just thinking of you, hope you're well.'",
            "Step into a shared public space—a library, park, or café—to feel quiet human presence.",
            "Do one small kindness for someone else today."
        ],
        "reflective_thought": "You are not invisible, and your heart is capable of deep connection. Be patient with this season."
    },
    {
        "id": "comparison_insecurity_imposter",
        "label": "Comparison & Self-Worth",
        "semantic_examples": [
            "I am jealous of my cousin or friend who got promoted and bought a house",
            "Comparing my life on Instagram and feeling like a worthless failure",
            "Everyone my age is succeeding, getting married, and I am far behind",
            "Suffering from severe imposter syndrome, feeling like an incompetent fraud",
            "Insecure about my achievements, appearance, and social status",
            "Green with envy seeing peers get praise and recognition",
            "Feeling like a background character in everyone else's success story"
],
        "patterns": [
            r"\b(compare|comparing|everyone is ahead|behind in life|not good enough|imposter|insecure|failure compared to|jealous|envy)\b"
        ],
        "understanding": (
            "I hear that quiet ache of looking around and feeling like you are falling behind or don't measure up. That feeling is painful, not truth."
        ),
        "philosophical_teaching": (
            "Classical wisdom honors 'svadharma'—each person has a unique path and season of blossoming. Comparing our messy inside to others' curated outside creates false illusion (avidyā)."
        ),
        "source_concepts": ["ātman", "avidyā", "viveka", "śānti", "dharma", "muditā"],
        "application": (
            "Other people's victories do not diminish your light. Return home to your own values and pace."
        ),
        "actionable_steps": [
            "Take a 48-hour break from social media feeds that trigger comparison.",
            "Write down three real things you learned or survived in the past year.",
            "Ask: 'What matters to my own values today, regardless of anyone else?'"
        ],
        "reflective_thought": "You are not behind in life; you are on your own unique path."
    },
    {
        "id": "overthinking_insomnia_racing_mind",
        "label": "Overthinking & Restless Mind",
        "semantic_examples": [
            "Cannot sleep at night because my thoughts won't stop racing at 3 AM",
            "Endless overthinking, analyzing worst-case scenarios and disasters",
            "Restless mind trapped in anxious loops that leave me exhausted",
            "My head is spinning with panic, 'what-ifs', and unresolved worries",
            "Unable to shut my brain off to get peaceful rest",
            "Replaying embarrassing conversations from five years ago in bed",
            "Mental exhaustion from obsessively worrying about every detail"
],
        "patterns": [
            r"\b(overthinking|overthink|cannot sleep|mind won't stop|racing thoughts|restless|insomnia|head is spinning)\b"
        ],
        "understanding": (
            "I know that exhausting feeling when your head hits the pillow and your mind runs endless loops until you feel drained."
        ),
        "philosophical_teaching": (
            "Yoga is defined as 'citta-vṛtti-nirodha'—quieting the whirlpools of the mind. You cannot fight thoughts with more thoughts; "
            "you settle the mind through breath and present bodily awareness."
        ),
        "source_concepts": ["citta", "vṛtti", "nirodha", "abhyāsa", "śānti"],
        "application": (
            "Acknowledge thoughts as passing weather. Thoughts are visitors; you are the open sky."
        ),
        "actionable_steps": [
            "Do a 5-minute 'Brain Dump' onto paper before bed.",
            "Try the 4-7-8 breathing modal (Inhale 4s, Hold 7s, Exhale 8s) for 4 cycles.",
            "Keep screens away from your pillow."
        ],
        "reflective_thought": "You do not have to solve your life at midnight. Rest tonight."
    },
    {
        "id": "failure_setback_resilience",
        "label": "Setback & Resilience",
        "semantic_examples": [
            "I failed miserably at my dream project or startup and lost everything",
            "Feeling completely defeated, humiliated, and ready to give up on life",
            "A devastating setback has wiped out years of hard effort",
            "I messed up big time and feel like my future is ruined",
            "How to find the strength to stand back up after hitting rock bottom",
            "Hopelessness after repeated rejections and failed attempts",
            "Starting over from scratch when you feel broken and exhausted"
],
        "patterns": [
            r"\b(setback|ruined|messed up|giving up|give up|hopeless|defeated|lost everything|broken|start over|failed badly)\b"
        ],
        "understanding": (
            "I am right here with you in this sting of disappointment. When something you worked for falls apart, it feels like the floor gave way."
        ),
        "philosophical_teaching": (
            "In Nyāya and Yoga, effort (prayatna) refines understanding (saṃskāra) even when external outcomes stumble. True resilience (dhṛti) rises without turning bitter."
        ),
        "source_concepts": ["prayatna", "abhyāsa", "duḥkha", "viveka", "dhṛti"],
        "application": (
            "Separate the event ('this attempt didn't work') from your identity ('I am a failure'). Harvest one lesson and rest."
        ),
        "actionable_steps": [
            "Wait 24 hours before making any permanent decisions about quitting.",
            "Write down one honest lesson from what happened.",
            "Pick one tiny, manageable step to rebuild this week."
        ],
        "reflective_thought": "A hard fall is not the end of your story—it is shaping your strength."
    },
    {
        "id": "purpose_direction_motivation",
        "label": "Purpose, Motivation & Direction",
        "semantic_examples": [
            "What is my real purpose in life, I feel completely lost and empty",
            "Tell me an inspiring story from Ramayana, Mahabharata, Puranas, or Gita",
            "Need a powerful spark of motivation to keep fighting for my dreams",
            "Waking up with no goals, no direction, and feeling life is pointless",
            "How do I find meaning and passion when everything feels dull",
            "Share timeless Vedic wisdom to uplift and motivate my spirit today",
            "Give me a story from our ancient epics that teaches perseverance and courage"
],
        "patterns": [
            r"\b(motivate|motivation|inspire|inspiration|purpose|meaning of life|direction|lost in life|empty|story|stories|purana|ramayana|mahabharata)\b"
        ],
        "understanding": (
            "I hear you seeking a real spark—a story and wisdom that lift your spirit and remind you why your effort matters."
        ),
        "philosophical_teaching": (
            "Classical Indian thought teaches that purpose is forged through karma-yoga (purposeful action), viveka (discernment), and sevā (offering goodness to the world)."
        ),
        "source_concepts": ["dharma", "abhyāsa", "viveka", "prayatna", "ātman"],
        "application": (
            "You don't need to map out ten years tonight. Meaning grows wherever you bring full care to what is right in front of you."
        ),
        "actionable_steps": [
            "Give 30 uninterrupted minutes today to one goal that genuinely matters to you.",
            "Do one small thing to uplift someone around you.",
            "Start tomorrow morning with one inspiring reflection before checking your phone."
        ],
        "reflective_thought": "Arise, awake, and trust the quiet fire inside you."
    }
]


def _score_categories(query: str, q_lower: str) -> List[Dict[str, Any]]:
    """Hybrid semantic + regex scoring across all 20 life-situation categories."""
    sem_scores = semantic_score_categories(query, SITUATION_CATEGORIES)
    scored: List[tuple[float, Dict[str, Any]]] = []
    for cat in SITUATION_CATEGORIES:
        regex_hits = 0
        for pat in cat["patterns"]:
            matches = re.findall(pat, q_lower)
            regex_hits += len(matches)
        sem = sem_scores.get(cat["id"], 0.0)
        # Combine semantic similarity (0..1 -> 0..10) with exact keyword hits (each +2.5)
        total = (sem * 10.0) + (regex_hits * 2.5)
        if regex_hits > 0 or sem >= 0.33:
            scored.append((total, cat))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [c for _, c in scored]


def analyze_situation(query: str) -> Optional[Dict[str, Any]]:
    """Analyze simple or complex multi-layered life situations and retrieve matching Purāṇa/Epic/Upaniṣad stories."""
    q_lower = query.lower().strip()

    # Only bypass situation guidance for direct academic SARIT epistemology questions
    direct_factual_patterns = [
        r"^(what is|define|how does|list|who wrote|what are the)\s+",
        r"^(what is the definition of|what does the text say about)\b",
    ]
    is_sarit_academic = any(term in q_lower for term in SARIT_EPISTEMOLOGY_TERMS)
    if is_sarit_academic:
        for pat in direct_factual_patterns:
            if re.search(pat, q_lower) and len(q_lower.split()) < 14 and not any(
                w in q_lower for w in PERSONAL_GUIDANCE_CUES + ["confused", "my", "should i do", "dilemma", "torn", "hurt"]
            ):
                return None

    matched_cats = _score_categories(query, q_lower)

    if matched_cats:
        primary = matched_cats[0]
        detected_ids = [c["id"] for c in matched_cats[:4]]
        detected_labels = [c["label"] for c in matched_cats[:4]]

        # Retrieve up to 3 diverse stories from Purāṇas, Mahābhārata, Rāmāyaṇa, Upaniṣads, Gītā
        stories = search_scriptural_stories(query, detected_ids, top_k=3)
        top_story = stories[0]

        # Build rich, multi-sentence, deeply motivating explanations tailored to the user's question
        if len(matched_cats) >= 2:
            secondary = matched_cats[1]
            understanding = (
                f"{primary['understanding']} "
                f"I also hear the heavy weight of {secondary['label'].lower()} woven right into what you shared. "
                f"When multiple complex challenges collide at the same moment—anxiety colliding with expectations, or heartbreak mixing with self-doubt—it is completely natural for your nervous system to feel overwhelmed. "
                f"You are carrying a multi-layered burden right now, and you are not weak or broken for feeling exhausted. "
                f"Give yourself permission to untie this knot gently, one strand at a time, without demanding instant perfection from yourself."
            )
            philosophical_teaching = (
                f"{primary['philosophical_teaching']} "
                f"At the same time, {secondary['philosophical_teaching']} "
                f"Classical Indian psychology teaches that when life feels chaotic, our greatest strength lies in 'sthitaprajña'—becoming anchored in inner truth rather than being blown by passing winds. "
                f"The sages did not escape life; they met every storm with calm presence, recognizing that external turmoil is temporary, but your inner soul (ātman) remains untouched and whole."
            )
            application = (
                f"{primary['application']} {secondary['application']} "
                f"Look to the living example of {top_story['title']} ({top_story['tradition']}): even when surrounded by adversity and doubt, "
                f"their steadfast clarity illuminated the path forward. "
                f"Trust your journey today. Separate what needs immediate practical care from what can wait, take one deep, steady breath, and take your next step with quiet confidence."
            )
            steps = primary["actionable_steps"][:3] + secondary["actionable_steps"][:2]
            concepts = list(dict.fromkeys(primary["source_concepts"] + secondary["source_concepts"]))[:8]
        else:
            understanding = (
                f"{primary['understanding']} "
                f"First and foremost, I want you to pause, drop your shoulders, and exhale: what you are feeling right now is completely human, valid, and worthy of patient care. "
                f"It takes real courage to put vulnerability and pain into words rather than burying it inside. "
                f"You are navigating a genuinely difficult chapter, but this difficult moment does not define the whole of your story, nor does it reduce your inherent worth. "
                f"Take this one hour at a time—you do not have to solve your entire future today."
            )
            philosophical_teaching = (
                f"{primary['philosophical_teaching']} "
                f"In the profound vision of our classical traditions—across the Bhagavad Gītā, Upaniṣads, and ancient Purāṇas—wisdom never demands that we repress our emotions or pretend life is easy. "
                f"Instead, it gives us 'viveka' (the steady lamp of discernment) to see clearly what belongs to us: our sincere effort (prayatna), our truthful conduct (satya), and our present response. "
                f"Everything outside this circle—other people's judgments, unpredictable outcomes, and the ripening of past seasons—is placed in the hands of time (kāla). "
                f"When you release the agonizing burden of controlling what you cannot control, a quiet, unshakable peace begins to settle over your heart."
            )
            application = (
                f"{primary['application']} "
                f"Let the timeless story of {top_story['title']} from {top_story['tradition']} be your personal anchor today. "
                f"Like the heroic souls in our epics who stood in the midst of trials, you already possess a deep well of resilience, dignity, and inner strength waiting to be claimed. "
                f"Do not allow temporary clouds to convince you that your light has burned out. "
                f"Take one calm, honest, and grounded step forward right now—and know with certainty that you are moving toward a brighter, wiser tomorrow."
            )
            steps = primary["actionable_steps"]
            concepts = primary["source_concepts"]

        return {
            "is_situation": True,
            "category_id": primary["id"],
            "detected_themes": detected_labels,
            "understanding": understanding,
            "scriptural_story": {
                "title": top_story["title"],
                "source": top_story["source"],
                "tradition": top_story["tradition"],
                "narrative": top_story["narrative"],
                "takeaway": top_story["takeaway"],
            },
            "sacred_verse": top_story["verse"],
            "related_stories": [
                {
                    "title": s["title"],
                    "source": s["source"],
                    "tradition": s["tradition"],
                    "narrative": s["narrative"],
                    "takeaway": s["takeaway"],
                    "verse": s["verse"],
                }
                for s in stories
            ],
            "philosophical_teaching": philosophical_teaching,
            "source_concepts": concepts,
            "application": application,
            "actionable_steps": steps,
            "reflective_thought": primary["reflective_thought"],
            "competing_responsibilities": primary.get("competing_responsibilities"),
        }

    # Universal situation fallback with dynamic Purāṇa/Epic story search
    stories = search_scriptural_stories(query, ["purpose_direction_motivation"], top_k=3)
    top_story = stories[0]
    return {
        "is_situation": True,
        "category_id": "universal_guidance",
        "detected_themes": ["Personal Reflection & Inner Balance"],
        "understanding": (
            "I hear you, and I am right here listening with full care. Whatever you are experiencing right now—whether it is confusion, "
            "weariness, unspoken worry, or simply trying to find a steadier way forward—your feelings are valid and worth taking care of. "
            "You do not have to figure out your whole life tonight."
        ),
        "scriptural_story": {
            "title": top_story["title"],
            "source": top_story["source"],
            "tradition": top_story["tradition"],
            "narrative": top_story["narrative"],
            "takeaway": top_story["takeaway"],
        },
        "sacred_verse": top_story["verse"],
        "related_stories": [
            {
                "title": s["title"],
                "source": s["source"],
                "tradition": s["tradition"],
                "narrative": s["narrative"],
                "takeaway": s["takeaway"],
                "verse": s["verse"],
            }
            for s in stories
        ],
        "philosophical_teaching": (
            "Classical Indian wisdom (across Yoga, Nyāya, and Vedānta) teaches that inner calm (śānti) begins with 'viveka'—the quiet discernment "
            "between what is in our hands (our present choices, honesty, and kindness) and what lies outside our power (outcomes and external events). "
            "When we stop fighting what we cannot control and anchor our effort (abhyāsa) into our true duty (dharma), the storm settles. "
            "Every great sage and hero in our epics had moments of doubt, yet they grew stronger by taking one sincere step at a time."
        ),
        "source_concepts": ["citta", "viveka", "abhyāsa", "dharma", "śānti", "pramāṇa", "prayatna"],
        "application": (
            f"Look at what is directly before you today. Let the example of {top_story['title']} ({top_story['tradition']}) remind you that "
            f"you don't have to carry the whole world or solve everything at once. Ground yourself in the truth of this moment, take what is yours to do, "
            f"and trust yourself to rise through this season with quiet confidence."
        ),
        "actionable_steps": [
            "Take three slow, deep breaths to bring your nervous system back into the present moment.",
            "Ask yourself: 'What is one honest, kind, and practical thing I can do in the next hour?'",
            "Be patient with yourself: meaningful growth and clarity take time, and you are doing your best."
        ],
        "reflective_thought": (
            "You have within you a reservoir of quiet strength, wisdom, and resilience. Trust yourself to take the next gentle step."
        ),
        "competing_responsibilities": None,
    }
