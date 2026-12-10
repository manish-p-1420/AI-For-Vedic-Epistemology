"""Searchable Archive of Stories & Sacred Verses across Purāṇas, Itihāsas, Upaniṣads, and Gītā.

Covers:
- Purāṇas: Bhāgavata Purāṇa, Mārkaṇḍeya Purāṇa, Śiva Purāṇa, Skanda Purāṇa, Vāmana Purāṇa
- Itihāsas (Epics): Mahābhārata (Vana/Śānti/Udyoga Parvas), Vālmīki Rāmāyaṇa
- Upaniṣads & Philosophical Epics: Kaṭha, Chāndogya, Muṇḍaka, Yoga Vāsiṣṭha, Bhagavad Gītā
"""

from __future__ import annotations
import re
from typing import List, Dict, Any
from backend.semantic_matcher import semantic_score_stories

SCRIPTURAL_ARCHIVE: List[Dict[str, Any]] = [
    {
        "id": "bhagavata_prahlada_family",
        "tradition": "Bhāgavata Purāṇa",
        "title": "Prahlāda's Calm Courage in a Hostile Home",
        "source": "Bhāgavata Purāṇa (Skandha 7, Ch. 5–9)",
        "themes": ["family_conflict_loyalty", "fear_courage_confidence", "competing_duties_conflict"],
        "keywords": [
            "prahlada", "parents", "father", "mother", "family", "toxic", "angry", "pressure", "loyalty",
            "truth", "courage", "stand up", "home", "disagree", "forced", "afraid", "fearless"
        ],
        "narrative": (
            "Young Prahlāda grew up in a household ruled by fear and anger—his own father, King Hiraṇyakaśipu, "
            "demanded blind obedience and tried to crush Prahlāda's conscience. Yet Prahlāda never returned hatred "
            "with hatred, nor did he abandon his own inner truth just to keep fragile peace. With quiet, respectful "
            "steadiness, he stood anchored in compassion and truth even when those closest to him opposed him."
        ),
        "takeaway": (
            "You can honor your roots and still protect your conscience. True strength stays calm, compassionate, "
            "and unbreakable even under family pressure."
        ),
        "verse": {
            "reference": "Bhāgavata Purāṇa 7.9.10",
            "sanskrit": "न वै स आत्मात्मवतां सुहृत्तमः सक्तस्त्रिलोक्यामपि यो न मुञ्चति ।",
            "transliteration": "na vai sa ātmātmavatāṁ suhṛttamaḥ saktas tri-lokyām api yo na muñcati |",
            "translation": "True inner steadiness is the dearest friend of the wise—when your conscience is anchored in truth, fear cannot shake you.",
            "meaning_for_you": "When people close to you pressure or misunderstand you, stay gentle in speech yet firm in your own truth."
        }
    },
    {
        "id": "bhagavata_sudama_poverty",
        "tradition": "Bhāgavata Purāṇa",
        "title": "Sudāmā's Dignity in Financial Hardship",
        "source": "Bhāgavata Purāṇa (Skandha 10, Ch. 80–81)",
        "themes": ["financial_loss_poverty", "comparison_insecurity_imposter", "loneliness_relationships_heartbreak"],
        "keywords": [
            "sudama", "money", "poor", "poverty", "financial", "debt", "jobless", "broke", "salary",
            "hungry", "struggle", "ashamed", "friend", "gift", "dignity", "humble"
        ],
        "narrative": (
            "Sudāmā lived in crushing poverty, his clothes torn and his family hungry, while his childhood friend "
            "Kṛṣṇa ruled a golden city. Too dignified to beg, Sudāmā finally went just to see his friend—bringing "
            "only a small bundle of plain beaten rice (poha). Kṛṣṇa didn't look at Sudāmā's empty pockets; he washed "
            "his friend's dusty feet and ate that humble rice with joy. Your material condition never diminishes your worth."
        ),
        "takeaway": (
            "Financial hardship is a season of life, never a measure of your human dignity. Show up honestly with what you have."
        ),
        "verse": {
            "reference": "Bhāgavata Purāṇa 10.81.4",
            "sanskrit": "पत्रं पुष्पं फलं तोयं यो मे भक्त्या प्रयच्छति ।",
            "transliteration": "patraṁ puṣpaṁ phalaṁ toyaṁ yo me bhaktyā prayacchati |",
            "translation": "Even a simple leaf, flower, fruit, or drop of water offered with a sincere heart is priceless.",
            "meaning_for_you": "Do not let financial stress make you feel small. Your sincerity, effort, and character matter far more than wealth."
        }
    },
    {
        "id": "markandeya_hariscandra_trials",
        "tradition": "Mārkaṇḍeya Purāṇa",
        "title": "King Hariścandra & Unbroken Integrity in Ruin",
        "source": "Mārkaṇḍeya Purāṇa (Ch. 7–8)",
        "themes": ["financial_loss_poverty", "failure_setback_resilience", "competing_duties_conflict"],
        "keywords": [
            "hariscandra", "lost everything", "ruined", "bankrupt", "honest", "integrity", "test", "hardship",
            "betrayed", "suffering", "truth", "endure", "dignity", "job", "crisis"
        ],
        "narrative": (
            "King Hariścandra lost his entire kingdom, his wealth, and even his comfortable life overnight through "
            "relentless tests of fate. Forced to do the humblest labor just to survive, he refused to abandon his integrity "
            "or turn bitter toward the world. Because he held onto his character when everything external was stripped away, "
            "fortune eventually returned tenfold—and his name became immortal."
        ),
        "takeaway": (
            "External circumstances can rise and fall overnight, but nobody can take away your integrity unless you hand it over."
        ),
        "verse": {
            "reference": "Mārkaṇḍeya Purāṇa · Wisdom of Satya",
            "sanskrit": "सत्यमेव जयते नानृतं सत्येन पन्था विततो देवयानः ।",
            "transliteration": "satyameva jayate nānṛtaṁ satyena panthā vitato devayānaḥ |",
            "translation": "Truth and integrity endure; through honesty, a clear path opens even through the darkest forest.",
            "meaning_for_you": "When everything feels lost, protect your self-respect and take one honest step at a time."
        }
    },
    {
        "id": "siva_purana_parvati_patience",
        "tradition": "Śiva Purāṇa",
        "title": "Pārvatī's Quiet Patience Through Long Waiting",
        "source": "Śiva Purāṇa (Rudra Saṃhitā · Pārvatī Khaṇḍa)",
        "themes": ["patience_waiting_unanswered", "discipline_procrastination_distraction", "purpose_direction_motivation"],
        "keywords": [
            "parvati", "waiting", "patience", "unanswered", "taking so long", "delayed", "years", "tired",
            "results", "slow", "persist", "consistency", "tapasya", "effort", "give up"
        ],
        "narrative": (
            "When Pārvatī set her heart on a goal that seemed impossible, even the seasons tested her—scorching summers, "
            "pouring monsoons, and freezing winters passed with no immediate sign of success. People laughed and told her "
            "to quit. Yet she didn't measure her worth by the calendar; she nurtured quiet, joyful steadiness (tapas) "
            "until the impossible finally bowed to her sincerity."
        ),
        "takeaway": (
            "Slow progress is not failure. Deep roots grow silently underground long before the flower breaks the surface."
        ),
        "verse": {
            "reference": "Śiva Purāṇa · Tapas & Steadiness",
            "sanskrit": "अभ्यासात्सफलं सर्वं धैर्येणैव हि सिध्यति ।",
            "transliteration": "abhyāsāt saphalaṁ sarvaṁ dhairyeṇaiva hi sidhyati |",
            "translation": "Through steady practice and patient endurance, every worthy endeavor bears fruit in its season.",
            "meaning_for_you": "If you feel discouraged by how long things are taking, remember that consistency quietly compounds."
        }
    },
    {
        "id": "skanda_valmiki_redemption",
        "tradition": "Skanda Purāṇa",
        "title": "Ratnākara Becoming Sage Vālmīki",
        "source": "Skanda Purāṇa & Adhyātma Rāmāyaṇa",
        "themes": ["guilt_regret_redemption", "failure_setback_resilience", "purpose_direction_motivation"],
        "keywords": [
            "valmiki", "ratnakara", "guilt", "regret", "mistake", "mistakes", "past", "shame", "ruined",
            "forgive myself", "redemption", "bad person", "start over", "clean slate", "ashamed"
        ],
        "narrative": (
            "Before he wrote the immortal Rāmāyaṇa, Vālmīki was Ratnākara—a man trapped in a life of wrong choices, "
            "deeply ashamed of his past. When the sages Nārada and the Saptarṣis met him, they didn't condemn him as "
            "irredeemable. They asked him one honest question that woke up his conscience, and gave him a simple practice "
            "to begin anew. From the ashes of his worst mistakes, he became the Ādikavi—the first poet."
        ),
        "takeaway": (
            "Your past mistakes are a chapter, not your final sentence. Honest reflection can turn any regret into a fresh beginning."
        ),
        "verse": {
            "reference": "Bhagavad Gītā 4.36 & Purāṇic Redemption",
            "sanskrit": "अपि चेदसि पापेभ्यः सर्वेभ्यः पापकृत्तमः । सर्वं ज्ञानप्लवेनैव वृजिनं सन्तरिष्यसि ॥",
            "transliteration": "api ced asi pāpebhyaḥ sarvebhyaḥ pāpa-kṛttamaḥ | sarvaṁ jñāna-plavenaiva vṛjinaṁ santariṣyasi ||",
            "translation": "Even if you feel weighed down by past mistakes, the boat of clear awareness and honest change carries you safely across.",
            "meaning_for_you": "Stop punishing yourself for yesterday. Learn the lesson, make amends where you can, and step forward clean today."
        }
    },
    {
        "id": "bhagavata_bhagiratha_persistence",
        "tradition": "Bhāgavata Purāṇa",
        "title": "Bhagīratha Bringing the Gaṅgā to Earth",
        "source": "Bhāgavata Purāṇa (9.9) & Brahmāṇḍa Purāṇa",
        "themes": ["patience_waiting_unanswered", "exam_anxiety_failure", "failure_setback_resilience"],
        "keywords": [
            "bhagiratha", "ganga", "impossible", "hard", "obstacle", "obstacles", "failed", "retry", "again",
            "exhausted", "persistent", "keep going", "mountain", "exam", "goal"
        ],
        "narrative": (
            "Two generations before Bhagīratha tried and failed to bring the sacred Gaṅgā down from the Himalayas to heal "
            "a parched land. Every obstacle stood in Bhagīratha's way—first heaven's hesitation, then the sheer force of the "
            "river, then a sage's sudden obstruction. Each time, Bhagīratha didn't quit; he paused, adapted his approach, "
            "and kept walking forward until the river finally flowed."
        ),
        "takeaway": (
            "Even today, extraordinary persistence is called 'Bhagīratha-prayatna'. When Plan A hits a wall, adapt—don't abandon your purpose."
        ),
        "verse": {
            "reference": "Subhāṣita & Purāṇic Wisdom",
            "sanskrit": "प्रारभ्यते न खलु विघ्नभयेन नीचैः प्रारभ्य विघ्नविहता विरमन्ति मध्याः ।",
            "transliteration": "prārabhyate na khalu vighna-bhayena nīcaiḥ prārabhya vighna-vihatā viramanti madhyāḥ |",
            "translation": "Some never start out of fear of obstacles; some start and quit at the first hurdle; the steady ones keep going despite every setback.",
            "meaning_for_you": "Hitting a wall doesn't mean you chose wrong—it just means you've reached the point where real resilience begins."
        }
    },
    {
        "id": "vamana_bali_humility",
        "tradition": "Vāmana & Bhāgavata Purāṇa",
        "title": "King Bali & Letting Go of Pride",
        "source": "Bhāgavata Purāṇa (8.18–22) & Vāmana Purāṇa",
        "themes": ["ego_pride_humility", "failure_setback_resilience"],
        "keywords": [
            "bali", "vamana", "ego", "pride", "arrogant", "humbled", "status", "reputation", "embarrassed",
            "lost status", "humility", "control", "let go", "society"
        ],
        "narrative": (
            "King Bali conquered the three worlds and stood at the height of pride, convinced everything belonged to his power. "
            "When Vāmana asked for just three steps of earth, Bali laughed—until those steps covered everything he owned. "
            "In that humbling moment, Bali didn't rage; he bowed his own head for the third step. By releasing his ego, "
            "he gained an inner freedom far greater than his lost throne."
        ),
        "takeaway": (
            "When pride breaks, it feels painful—yet humility is often the doorway to genuine peace and unshakeable grace."
        ),
        "verse": {
            "reference": "Bhāgavata Purāṇa 8.22.24",
            "sanskrit": "यस्याहमनुगृह्णामि हरिष्ये तद्धनं शनैः ।",
            "transliteration": "yasyāham anugṛhṇāmi hariṣye tad-dhanaṁ śanaiḥ |",
            "translation": "Sometimes when false pride and crutches fall away, it is life clearing space for deeper wisdom and true strength.",
            "meaning_for_you": "Losing status or being humbled stings, yet it frees you from pretending and lets you build on solid ground."
        }
    },
    {
        "id": "markandeya_conquering_fear",
        "tradition": "Mārkaṇḍeya Purāṇa",
        "title": "Young Mārkaṇḍeya & Facing Deep Fear",
        "source": "Mārkaṇḍeya Purāṇa & Śiva Purāṇa",
        "themes": ["fear_courage_confidence", "grief_loss_hardship"],
        "keywords": [
            "markandeya", "fear", "afraid", "terrified", "scared", "death", "illness", "health", "sick",
            "panic", "dread", "courage", "brave", "mortality"
        ],
        "narrative": (
            "Born with a prophecy that his life would be cut short at sixteen, young Mārkaṇḍeya could have spent every day "
            "paralyzed by dread. Instead, he refused to live as a prisoner of fear. He poured his heart into presence, "
            "courage, and inner stillness—and when the darkest hour arrived, his fearlessness transformed his destiny."
        ),
        "takeaway": (
            "Fear feeds on running away; the moment you stand still and face what scares you with steady breath, half its power dissolves."
        ),
        "verse": {
            "reference": "Yajurveda & Purāṇic Śānti Mantra",
            "sanskrit": "त्र्यम्बकं यजामहे सुगन्धिं पुष्टिवर्धनम् । उर्वारुकमिव बन्धनान्मृत्योर्मुक्षीय मामृतात् ॥",
            "transliteration": "tryambakaṁ yajāmahe sugandhiṁ puṣṭi-vardhanam | urvārukam iva bandhanān mṛtyor mukṣīya māmṛtāt ||",
            "translation": "May we be nourished in strength and gently freed from the grip of fear and bondage, like a ripe fruit detaching naturally from its stem.",
            "meaning_for_you": "You don't have to fight fear with brute force—breathe, ground yourself in what is real right now, and trust your inner resilience."
        }
    },
    {
        "id": "bhagavata_ajamila_addiction",
        "tradition": "Bhāgavata Purāṇa",
        "title": "Ajāmila Breaking Free from Destructive Habits",
        "source": "Bhāgavata Purāṇa (Skandha 6, Ch. 1–2)",
        "themes": ["addiction_craving_selfcontrol", "guilt_regret_redemption", "discipline_procrastination_distraction"],
        "keywords": [
            "ajamila", "addiction", "addicted", "craving", "temptation", "bad habit", "cannot stop",
            "relapse", "vice", "self control", "compulsive", "phone", "scrolling", "binge"
        ],
        "narrative": (
            "Ajāmila was a scholar who drifted step by step into habits that ruined his peace and relationships, "
            "convinced he had gone too far to ever turn back. Yet the Purāṇa insists on a radical truth: even a single "
            "sincere moment of awakening can break years of autopilot. When he paused and called out from a genuine heart, "
            "he was given a second chance—and spent his remaining years living with quiet discipline."
        ),
        "takeaway": (
            "No habit or relapse makes you hopeless. Every single moment offers a fresh doorway to pause and choose differently."
        ),
        "verse": {
            "reference": "Bhagavad Gītā 6.35",
            "sanskrit": "असंशयं महाबाहो मनो दुर्निग्रहं चलम् । अभ्यासेन तु कौन्तेय वैराग्येण च गृह्यते ॥",
            "transliteration": "asaṁśayaṁ mahā-bāho mano durnigrahaṁ calam | abhyāsena tu kaunteya vairāgyeṇa ca gṛhyate ||",
            "translation": "Without doubt the mind is restless and hard to rein in—yet through patient practice and gentle detachment, it can be guided.",
            "meaning_for_you": "Self-control isn't won in one dramatic battle; it's built by gently stepping back each time a craving knocks."
        }
    },
    {
        "id": "bhagavata_rantideva_compassion",
        "tradition": "Bhāgavata Purāṇa",
        "title": "King Rantideva's Limitless Compassion",
        "source": "Bhāgavata Purāṇa (9.21)",
        "themes": ["anger_frustration_conflict", "loneliness_relationships_heartbreak"],
        "keywords": [
            "rantideva", "compassion", "forgive", "forgiveness", "kindness", "selfish", "bitter",
            "hatred", "hurt", "empathy", "serve", "help others"
        ],
        "narrative": (
            "After forty-eight days without food or water, King Rantideva finally received a simple meal—only for hungry "
            "strangers to arrive at his door one after another. Without hesitation, he shared his last portion and even "
            "his last cup of water, praying not for power or comfort, but simply that he might help ease the suffering "
            "of others."
        ),
        "takeaway": (
            "Stepping out of our own pain to offer one small kindness to someone else is the fastest way to heal a heavy heart."
        ),
        "verse": {
            "reference": "Bhāgavata Purāṇa 9.21.12",
            "sanskrit": "न कामयेऽहं गतिमीश्वरात्पराम् ... आर्तार्तिनिर्वपणमात्मनो भवेत् ।",
            "transliteration": "na kāmaye 'haṁ gatim īśvarāt parām ... ārtārti-nirvapaṇam ātmano bhavet |",
            "translation": "I do not ask for supreme powers or status—only that I may help relieve the pain of those who are suffering.",
            "meaning_for_you": "When your own heart feels bitter or lonely, one small act of genuine kindness reconnects you to life."
        }
    },
    {
        "id": "ramayana_hanuman_strength",
        "tradition": "Vālmīki Rāmāyaṇa",
        "title": "Hanumān Remembering His Forgotten Strength",
        "source": "Vālmīki Rāmāyaṇa · Kiṣkindhā Kāṇḍa (Ch. 66–67)",
        "themes": ["comparison_insecurity_imposter", "fear_courage_confidence", "purpose_direction_motivation"],
        "keywords": [
            "hanuman", "compare", "comparing", "behind", "imposter", "not good enough", "insecure",
            "weak", "doubt myself", "confidence", "courage", "jealous", "cousin", "promoted"
        ],
        "narrative": (
            "Standing before the vast, terrifying ocean, the vānaras boasted of how far they could leap—10 leagues, 30 leagues, 50 leagues. "
            "Meanwhile, Hanumān sat quietly in the corner, convinced he wasn't capable at all. Because of an old childhood forgetfulness, "
            "he couldn't see his own greatness while comparing himself to others. Then elder Jāmbavān walked over and reminded him: "
            "'Why are you sitting in silence? You were born to cross this ocean.' The moment Hanumān stopped measuring himself by others' noise, "
            "he stood up and leaped across the sea."
        ),
        "takeaway": "You aren't behind—you've simply forgotten your own unique strength while watching someone else's race.",
        "verse": {
            "reference": "Vālmīki Rāmāyaṇa · Kiṣkindhā Kāṇḍa",
            "sanskrit": "का च तेऽत्र विषादस्य हेतुः प्लवगपुङ्गव । उत्तिष्ठ महाबाहो लङ्घयस्व महार्णवम् ॥",
            "transliteration": "kā ca te 'tra viṣādasya hetuḥ plavaga-puṅgava | uttiṣṭha mahā-bāho laṅghayasva mahārṇavam ||",
            "translation": "Why do you sit in silent self-doubt? Arise, gather your quiet strength, and cross the ocean before you.",
            "meaning_for_you": "Stop comparing your quiet beginning to someone else's highlight reel. Your strength is already inside you."
        }
    },
    {
        "id": "ramayana_sabari_patience",
        "tradition": "Vālmīki Rāmāyaṇa",
        "title": "Śabarī's Devotion & Unhurried Faith",
        "source": "Vālmīki Rāmāyaṇa · Āraṇya Kāṇḍa (Ch. 74)",
        "themes": ["patience_waiting_unanswered", "loneliness_relationships_heartbreak"],
        "keywords": [
            "sabari", "lonely", "old", "forgotten", "waiting", "simple", "humble", "nobody",
            "patience", "ignored", "unseen", "faith"
        ],
        "narrative": (
            "Śabarī lived alone in a quiet forest hermitage for decades, sweeping the path and gathering wild berries every single day, "
            "even when neighbors thought she had been forgotten. When Rāma finally arrived, he bypassed grand palaces to sit humbly in her "
            "cottage and taste the berries she offered with pure love."
        ),
        "takeaway": "Quiet, sincere care done when nobody is watching is never wasted or unseen.",
        "verse": {
            "reference": "Vālmīki Rāmāyaṇa · Āraṇya Kāṇḍa",
            "sanskrit": "कच्चित्ते निर्जिता विघ्नाः कच्चित्ते वर्धते तपः ।",
            "transliteration": "kaccit te nirjitā vighnāḥ kaccit te vardhate tapaḥ |",
            "translation": "Have you stayed steady through your quiet obstacles, and has your inner peace grown stronger?",
            "meaning_for_you": "Even if you feel overlooked or isolated right now, your daily sincerity has deep value."
        }
    },
    {
        "id": "ramayana_vibhishana_betrayal_dharma",
        "tradition": "Vālmīki Rāmāyaṇa",
        "title": "Vibhīṣaṇa Choosing Truth Over Blind Loyalty",
        "source": "Vālmīki Rāmāyaṇa · Yuddha Kāṇḍa (Ch. 16–19)",
        "themes": ["family_conflict_loyalty", "competing_duties_conflict", "betrayal_broken_trust"],
        "keywords": [
            "vibhishana", "betrayed", "betrayal", "trust", "loyalty", "family", "wrong", "unfair",
            "speak up", "stand alone", "brother", "friend", "toxic", "dilemma", "fake friends"
        ],
        "narrative": (
            "Vibhīṣaṇa loved his brother Rāvaṇa and his homeland Laṅkā, yet he watched his own family choose arrogance and harm. "
            "He pleaded gently and respectfully again and again for what was right, and was mocked and cast out for speaking the truth. "
            "Walking away from an unjust circle was heartbreaking—yet refusing to compromise his conscience saved his soul and brought peace to Laṅkā."
        ),
        "takeaway": "True loyalty to people you love never requires agreeing with harm. Standing for truth may feel lonely at first, but it protects your integrity.",
        "verse": {
            "reference": "Mahābhārata · Vidura Nīti (Udyoga Parva)",
            "sanskrit": "सुलभाः पुरुषा राजन्सततं प्रियवादिनः । अप्रियस्य च पथ्यस्य वक्ता श्रोता च दुर्लभः ॥",
            "transliteration": "sulabhāḥ puruṣā rājan satataṁ priya-vādinaḥ | apriyasya ca pathyasya vaktā śrotā ca durlabhaḥ ||",
            "translation": "People who flatter and say only pleasant things are easy to find; rare are those with the courage to speak—and hear—the healing truth.",
            "meaning_for_you": "Speaking up or setting a boundary against something wrong takes courage, even when it makes people upset."
        }
    },
    {
        "id": "mahabharata_yudhishthira_dharma",
        "tradition": "Mahābhārata",
        "title": "Yudhiṣṭhira & the Subtlety of Competing Duties",
        "source": "Mahābhārata · Yakṣa Praśna & Śānti Parva",
        "themes": ["competing_duties_conflict", "leadership_responsibility", "doubt_indecision_confusion"],
        "keywords": [
            "yudhishthira", "duty", "duties", "dilemma", "torn", "conflict", "responsibility", "parent",
            "job", "ethical", "decision", "choose", "leadership", "unpopular"
        ],
        "narrative": (
            "Throughout the Mahābhārata, Yudhiṣṭhira—known as Dharmarāja—repeatedly faced moments where two sacred duties collided head-on. "
            "When asked by the Yakṣa what the true path of dharma is, Yudhiṣṭhira replied that rigid rules alone cannot guide a living heart, "
            "because life is too nuanced. Real dharma is revealed through compassion (ānṛśaṃsya), truthfulness, and looking honestly at where "
            "the deepest, most irreversible harm would occur if we stay silent or act blindly."
        ),
        "takeaway": "When two good duties collide, wisdom isn't pretending there is a painless choice—it's choosing with clear eyes, honesty, and the least harm.",
        "verse": {
            "reference": "Mahābhārata · Vana Parva (Yakṣa Praśna 313.117)",
            "sanskrit": "तर्कोऽप्रतिष्ठः श्रुतयो विभिन्ना ... धर्मस्य तत्त्वं निहितं गुहायाम् ।",
            "transliteration": "tarko 'pratiṣṭhaḥ śrutayo vibhinnā ... dharmasya tattvaṁ nihitaṁ guhāyām |",
            "translation": "Abstract rules collide and opinions differ; the subtle truth of right action lives in deep discernment and compassionate wisdom.",
            "meaning_for_you": "Don't beat yourself up for finding a dilemma hard—complex choices require thoughtful weighing, not instant perfection."
        }
    },
    {
        "id": "mahabharata_pandavas_exile",
        "tradition": "Mahābhārata",
        "title": "The Pāṇḍavas' Thirteen Years in Exile",
        "source": "Mahābhārata · Vana Parva",
        "themes": ["failure_setback_resilience", "betrayal_broken_trust", "anger_frustration_conflict"],
        "keywords": [
            "pandavas", "draupadi", "setback", "failed", "betrayed", "cheated", "unfair", "lost", "exile",
            "hopeless", "start over", "revenge", "angry", "bitter"
        ],
        "narrative": (
            "The Pāṇḍavas were cheated out of their kingdom and forced into the forest for thirteen long years. "
            "They didn't pretend it didn't hurt—Draupadī and Bhīma expressed raw anger and grief. Yet instead of letting "
            "bitterness consume them, they used those quiet years to learn new skills, deepen their character, and build "
            "resilience that no betrayal could ever take away."
        ),
        "takeaway": "A setback or unfair betrayal can strip away a temporary outcome, but it cannot touch the wisdom and strength you build inside.",
        "verse": {
            "reference": "Mahābhārata · Udyoga Parva (Vidura Nīti)",
            "sanskrit": "धृतिः क्षमा दमोऽस्तेयं शौचमिन्द्रियनिग्रहः । धीर्विद्या सत्यमक्रोधो दशकं धर्मलक्षणम् ॥",
            "transliteration": "dhṛtiḥ kṣamā damo 'steyaṁ śaucam indriya-nigrahaḥ | dhīr vidyā satyam akrodho daśakaṁ dharma-lakṣaṇam ||",
            "translation": "Resilience, forgiveness, self-mastery, clarity, wisdom, truth, and freedom from destructive rage—these ten are the pillars of steady living.",
            "meaning_for_you": "When life feels unfair, protect your inner composure and turn this quiet season into preparation."
        }
    },
    {
        "id": "mahabharata_sibi_compassion",
        "tradition": "Mahābhārata",
        "title": "King Śibi & Protecting the Vulnerable",
        "source": "Mahābhārata · Vana Parva (Ch. 130–131)",
        "themes": ["leadership_responsibility", "competing_duties_conflict"],
        "keywords": [
            "sibi", "protect", "promise", "leadership", "responsible", "sacrifice", "courage",
            "vulnerable", "integrity", "stand by"
        ],
        "narrative": (
            "When a terrified dove sought shelter in King Śibi's robe from a pursuing hawk, the hawk argued that taking away its prey "
            "was unfair. Caught between two competing claims, King Śibi refused to betray the vulnerable creature who trusted him, "
            "willingly bearing the cost himself rather than breaking his word."
        ),
        "takeaway": "True leadership and integrity mean standing by those who depend on you, even when it costs you comfort.",
        "verse": {
            "reference": "Mahābhārata · Śānti Parva",
            "sanskrit": "न जातु कामान्न भयान्न लोभाद् धर्मं त्यजेज्जीवितस्यापि हेतोः ।",
            "transliteration": "na jātu kāmān na bhayān na lobhād dharmaṁ tyajej jīvitasyāpi hetoḥ |",
            "translation": "Never abandon your integrity out of fear, greed, or convenience.",
            "meaning_for_you": "Hold steady to your principles—your quiet courage sets an example for everyone around you."
        }
    },
    {
        "id": "mahabharata_savitri_courage",
        "tradition": "Mahābhārata",
        "title": "Sāvitrī's Unyielding Courage & Devotion",
        "source": "Mahābhārata · Vana Parva (Sāvitrī Upākhyāna)",
        "themes": ["fear_courage_confidence", "grief_loss_hardship", "patience_waiting_unanswered"],
        "keywords": [
            "savitri", "fear", "courage", "love", "illness", "sick", "hospital", "death",
            "determination", "never give up", "hopeless", "partner"
        ],
        "narrative": (
            "When Sāvitrī learned that her beloved Satyavān was fated to die within a year, she did not collapse into helplessness or abandon him. "
            "She walked calmly beside him through every quiet day, strengthening her mind through steadiness and presence. When the darkest hour came, "
            "she met Yama himself not with panic, but with clear, respectful wisdom—winning back life and hope through sheer steadiness of heart."
        ),
        "takeaway": "Even in the face of terrifying uncertainty, calm courage and steadfast love carry extraordinary power.",
        "verse": {
            "reference": "Mahābhārata · Vana Parva",
            "sanskrit": "धैर्येण हि महाभागाः तरन्ति विपदो महान् ।",
            "transliteration": "dhairyeṇa hi mahā-bhāgāḥ taranti vipado mahān |",
            "translation": "Through quiet courage and steadiness of heart, even the deepest storms are crossed.",
            "meaning_for_you": "Do not let fear paralyze your heart—stay present, steady, and brave one day at a time."
        }
    },
    {
        "id": "katha_nachiketa_doubt",
        "tradition": "Kaṭha Upaniṣad",
        "title": "Naciketā's Fearless Inquiry at the Gate of Death",
        "source": "Kaṭha Upaniṣad (1.1–1.2)",
        "themes": ["doubt_indecision_confusion", "fear_courage_confidence", "purpose_direction_motivation"],
        "keywords": [
            "nachiketa", "doubt", "confused", "questions", "why", "meaning", "truth", "death",
            "fearless", "indecisive", "clarity", "wisdom"
        ],
        "narrative": (
            "Young Naciketā stood at the threshold of Yama's abode, offered gold, kingdoms, and effortless comfort if he would just stop asking hard questions. "
            "Instead of settling for easy distractions or remaining paralyzed by doubt, Naciketā asked for clarity about what truly lasts. "
            "Yama praised him: true seekers do not run from confusion—they bring sincere inquiry into the fog until light breaks through."
        ),
        "takeaway": "Doubt is not a flaw in your character; it is the mind asking for real clarity instead of shallow guesses.",
        "verse": {
            "reference": "Kaṭha Upaniṣad 1.3.14",
            "sanskrit": "उत्तिष्ठत जाग्रत प्राप्य वरान्निबोधत ।",
            "transliteration": "uttiṣṭhata jāgrata prāpya varān nibodhata |",
            "translation": "Arise! Awake! Seek out wise teachers and do not stop until you awaken to clarity.",
            "meaning_for_you": "Bring sincere curiosity to your confusion—step forward and test one truth at a time."
        }
    },
    {
        "id": "katha_chariot_discipline",
        "tradition": "Kaṭha Upaniṣad",
        "title": "The Chariot & the Restless Horses",
        "source": "Kaṭha Upaniṣad (1.3.3–9)",
        "themes": ["discipline_procrastination_distraction", "addiction_craving_selfcontrol"],
        "keywords": [
            "procrastinate", "procrastination", "distracted", "lazy", "focus", "discipline",
            "habit", "phone", "senses", "mind", "control", "reins"
        ],
        "narrative": (
            "The Kaṭha Upaniṣad paints a vivid picture of human life: your body is a chariot, your senses are five wild horses, your mind is the reins, "
            "and your intellect (buddhi) is the charioteer. When the horses scatter toward every shiny distraction, beating the horses only makes them bolt faster. "
            "A wise charioteer doesn't wage war against the chariot—they gently gather the reins, steady their breath, and guide one horse at a time back onto the road."
        ),
        "takeaway": "Discipline isn't self-punishment; it's gently holding the reins when your attention wanders.",
        "verse": {
            "reference": "Bhagavad Gītā 6.5",
            "sanskrit": "उद्धरेदात्मनात्मानं नात्मानमवसादयेत् । आत्मैव ह्यात्मनो बन्धुरात्मैव रिपुरात्मनः ॥",
            "transliteration": "uddhared ātmanātmānaṁ nātmānam avasādayet | ātmaiva hy ātmano bandhur ātmaiva ripur ātmanaḥ ||",
            "translation": "Lift yourself up by your own steady effort; never degrade or belittle yourself. Your own mind can be your greatest friend—or your harshest critic.",
            "meaning_for_you": "Speak to yourself like a supportive friend, not an enemy. Every small return to your work is an act of self-friendship."
        }
    },
    {
        "id": "mundaka_two_birds",
        "tradition": "Muṇḍaka Upaniṣad",
        "title": "The Two Birds on the Same Tree",
        "source": "Muṇḍaka Upaniṣad (3.1.1) & Ṛgveda (1.164.20)",
        "themes": ["loneliness_relationships_heartbreak", "grief_loss_hardship"],
        "keywords": [
            "lonely", "alone", "isolated", "abandoned", "rejected", "heartbreak",
            "breakup", "nobody cares", "friend", "empty"
        ],
        "narrative": (
            "The Upaniṣads share a tender image: two inseparable birds—close companions—perch on the very same branch of a tree. "
            "One bird tastes the sweet and bitter fruits of the world, sometimes rejoicing and sometimes feeling deeply hurt and alone. "
            "The other bird watches quietly beside it, radiant, steady, and full of unconditional presence. You are never truly abandoned; "
            "there is a quiet, loving witness within you that never leaves your side."
        ),
        "takeaway": "Even in your quietest night, you carry an inner companion that knows your worth and never walks away.",
        "verse": {
            "reference": "Muṇḍaka Upaniṣad 3.1.1",
            "sanskrit": "द्वा सुपर्णा सयुजा सखाया समानं वृक्षं परिषस्वजाते ।",
            "transliteration": "dvā suparṇā sayujā sakhāyā samānaṁ vṛkṣaṁ pariṣasvajāte |",
            "translation": "Two radiant birds, inseparable companions, cling to the very same tree.",
            "meaning_for_you": "Loneliness whispers that you are unseen, yet you are never truly cut off from life or your own deeper self."
        }
    },
    {
        "id": "chandogya_satyakama_truth",
        "tradition": "Chāndogya Upaniṣad",
        "title": "Satyakāma Jābāla & the Courage of Truth",
        "source": "Chāndogya Upaniṣad (4.4)",
        "themes": ["purpose_direction_motivation", "comparison_insecurity_imposter"],
        "keywords": [
            "satyakama", "purpose", "motivate", "inspiration", "background", "humble", "honest",
            "worth", "story", "direction", "insecure", "credentials", "society"
        ],
        "narrative": (
            "Young Satyakāma wanted to study wisdom, though he came from humble, uncertain origins and didn't even know his family lineage. "
            "When the great teacher Hāridrumata asked his lineage, Satyakāma refused to lie or pretend to be someone grand—he told the plain, "
            "humble truth. Moved by his rare courage and honesty, the teacher welcomed him immediately: 'Only someone who speaks the truth so fearlessly "
            "is ready for greatness.' Satyakāma went on to become one of the most luminous sages of the Upaniṣads."
        ),
        "takeaway": "You don't need a glamorous starting point or perfect credentials to live a meaningful life—just sincerity, courage, and showing up.",
        "verse": {
            "reference": "Chāndogya Upaniṣad 4.4.5",
            "sanskrit": "नैतदब्राह्मणो विवक्तुमर्हति समिधं सोम्याहरोप त्वा नेष्ये न सत्यादगा इति ।",
            "transliteration": "naitad abrāhmaṇo vivaktum arhati samidhaṁ somyāharopa tvā neṣye na satyād agā iti |",
            "translation": "Only a truly noble heart speaks the truth without fear; come, I will guide you, for you have not strayed from truth.",
            "meaning_for_you": "Your honesty and sincerity are worth far more than any external status or background."
        }
    },
    {
        "id": "yoga_vasistha_burnout",
        "tradition": "Yoga Vāsiṣṭha",
        "title": "Rāma's Youthful Burnout & Vasiṣṭha's Gentle Awakening",
        "source": "Yoga Vāsiṣṭha · Vairāgya & Mumukṣu Prakaraṇa",
        "themes": ["burnout_exhaustion_emptiness", "overthinking_insomnia_racing_mind", "purpose_direction_motivation"],
        "keywords": [
            "vasistha", "burnout", "burned out", "exhausted", "tired", "empty", "numb", "meaningless",
            "overwhelmed", "restless", "no energy", "depressed", "drained"
        ],
        "narrative": (
            "Even Prince Rāma once fell into deep exhaustion and disillusionment—he had duties, expectations, and talents, "
            "yet felt completely drained and questioned the point of the endless rush. Sage Vasiṣṭha didn't tell him to 'hustle harder.' "
            "Instead, Vasiṣṭha sat with him gently and taught him how to act from quiet inner clarity rather than frantic craving, "
            "turning exhaustion into calm, joyful presence."
        ),
        "takeaway": "Burnout is your soul asking you to stop running on empty and reconnect with meaning, rest, and inner balance.",
        "verse": {
            "reference": "Yoga Vāsiṣṭha · Utpatti Prakaraṇa",
            "sanskrit": "मनः प्रशमनोपायो योग इत्यभिधीयते ।",
            "transliteration": "manaḥ praśamanopāyo yoga ity abhidhīyate |",
            "translation": "True Yoga is simply the gentle art of quieting and soothing an exhausted, restless mind.",
            "meaning_for_you": "Rest is not laziness—it is how you restore clarity before taking your next step."
        }
    },
    {
        "id": "gita_arjuna_exam",
        "tradition": "Bhagavad Gītā",
        "title": "Arjuna's Trembling Hands on the Battlefield",
        "source": "Mahābhārata · Bhagavad Gītā (Ch. 1–2)",
        "themes": ["exam_anxiety_failure", "fear_courage_confidence"],
        "keywords": [
            "arjuna", "krishna", "exam", "test", "study", "fail", "failing", "grades", "marks", "concentrate",
            "anxiety", "panic", "nervous", "pressure", "interview"
        ],
        "narrative": (
            "Even the greatest archer of his age, Arjuna, once froze completely before his biggest test. His bow slipped from his hands, "
            "his mouth went dry, and his mind raced through every terrible outcome that could happen. He wanted to walk away rather than face "
            "the pressure. Krishna didn't scold him for feeling afraid. Instead, Krishna gently reminded him: you are exhausting yourself "
            "trying to live inside the results of tomorrow, when your only true power lives in the steady, honest effort you bring to this single moment."
        ),
        "takeaway": "Feeling overwhelmed before a big test doesn't mean you are weak—even heroes freeze when they carry the whole future on their shoulders.",
        "verse": {
            "reference": "Bhagavad Gītā 2.47",
            "sanskrit": "कर्मण्येवाधिकारस्ते मा फलेषु कदाचन । मा कर्मफलहेतुर्भूर्मा ते सङ्गोऽस्त्वकर्मणि ॥",
            "transliteration": "karmaṇy evādhikāras te mā phaleṣu kadācana | mā karma-phala-hetur bhūr mā te saṅgo 'stv akarmaṇi ||",
            "translation": "You have a right to your dedicated action alone, never to its fruits. Let not the anxiety of results drive you, nor let fear push you into giving up.",
            "meaning_for_you": "Your job right now is not to guarantee a perfect score—it is simply to show up calmly for this next 25 minutes of effort."
        }
    },
    {
        "id": "gita_anger_clouding",
        "tradition": "Bhagavad Gītā",
        "title": "The Wise Sage & How Anger Clouds Clarity",
        "source": "Bhagavad Gītā (2.62–63) & Classical Śānti Tradition",
        "themes": ["anger_frustration_conflict", "betrayal_broken_trust"],
        "keywords": [
            "anger", "angry", "rage", "furious", "mad", "temper", "irritated", "hatred",
            "control anger", "calm down", "revenge", "insult", "fight", "argument"
        ],
        "narrative": (
            "In the Bhagavad Gītā, Kṛṣṇa traces a crystal-clear map of how anger destroys our own peace: first we obsess over an insult or frustration, "
            "which ignites anger; anger clouds our judgment; clouded judgment erases our wisdom and self-control. An old story echoes this: a traveler "
            "once hurled bitter insults at a calm sage by a river. When asked why he didn't shout back, the sage smiled: 'If someone offers you a burning "
            "coal and you refuse to take it, who gets burned?' Refusing to react in rage protects your own clarity first."
        ),
        "takeaway": "Anger feels powerful for ten seconds, but it clouds your judgment first. Pausing before reacting is true strength.",
        "verse": {
            "reference": "Bhagavad Gītā 2.63",
            "sanskrit": "क्रोधाद्भवति सम्मोहः सम्मोहात्स्मृतिविभ्रमः । स्मृतिभ्रंशाद्बुद्धिनाशो बुद्धिनाशात्प्रणश्यति ॥",
            "transliteration": "krodhād bhavati sammohaḥ sammohāt smṛti-vibhramaḥ | smṛti-bhraṁśād buddhi-nāśo buddhi-nāśāt praṇaśyati ||",
            "translation": "From anger arises clouding of judgment; from clouded judgment comes confusion of memory; and when clarity is lost, we act in ways we later regret.",
            "meaning_for_you": "Your anger is trying to protect your boundaries, but acting while the storm is raging hurts you first. Pause until clarity returns."
        }
    },
    {
        "id": "gita_overthinking_pond",
        "tradition": "Bhagavad Gītā & Yoga",
        "title": "The Muddy Pond & Bringing the Mind Home",
        "source": "Bhagavad Gītā (6.26) & Pātañjala Yoga",
        "themes": ["overthinking_insomnia_racing_mind"],
        "keywords": [
            "overthinking", "overthink", "sleep", "insomnia", "racing thoughts", "midnight",
            "mind won't stop", "restless", "worry"
        ],
        "narrative": (
            "Imagine a clear mountain pond stirred up by a passing herd of deer. If you jump into the water with your hands to push the mud down, "
            "you only churn up more clouds. A wise yogī sits quietly on the bank and lets the water rest. Without anyone forcing it, "
            "the silt settles naturally to the bottom, and the water becomes crystal clear again."
        ),
        "takeaway": "You don't quiet a racing mind by fighting your thoughts—you quiet it by sitting still and letting them settle.",
        "verse": {
            "reference": "Bhagavad Gītā 6.26",
            "sanskrit": "यतो यतो निश्चरति मनश्चञ्चलमस्थिरम् । ततस्ततो नियम्यैतदात्मन्येव वशं नयेत् ॥",
            "transliteration": "yato yato niścarati manaś cañcalam asthiram | tatas tato niyamyaitad ātmany eva vaśaṁ nayet ||",
            "translation": "Whenever the restless, wandering mind drifts away, gently—without anger—bring it back home to stillness.",
            "meaning_for_you": "Every time your mind wanders into worry, bring it back to your breath like a kind parent guiding a child."
        }
    },
    {
        "id": "vishnu_dhruva_focus",
        "tradition": "Viṣṇu Purāṇa",
        "title": "Child Dhruva's Unshakable Resolve",
        "source": "Viṣṇu Purāṇa (Book 1, Chapters 11–12)",
        "themes": ["purpose_direction_motivation", "comparison_insecurity_imposter", "patience_waiting_unanswered", "fear_courage_confidence"],
        "keywords": [
            "dhruva", "vishnu purana", "viṣṇu purāṇa", "neglected", "unloved", "rejected", "insulted",
            "determination", "resolve", "unshakable", "focus", "meditation", "polar star", "perseverance"
        ],
        "narrative": (
            "When young prince Dhruva was pushed away from his father's lap by his stepmother and told he had no right to sit there, "
            "his mother Sunīti gave him golden counsel: 'Do not grieve over another's harsh words, my child; seek through your own righteous effort "
            "that highest station which no one can ever take from you.' Leaving behind all palace luxuries, five-year-old Dhruva entered the forest "
            "of Madhuvana. Facing cold, hunger, and solitary wild beasts, his focus on the Divine was so single-pointed and steady that neither "
            "doubts nor tempests could shake him. His steadfast devotion earned him the eternal seat as Dhruvatārā—the unmoving North Star."
        ),
        "takeaway": "When others push you aside or doubt your worth, do not waste energy in resentment. Turn inward, build your own unshakeable focus, and attain what no one can take away.",
        "verse": {
            "reference": "Viṣṇu Purāṇa 1.12.92",
            "sanskrit": "ध्रुवं स्थानं यदाप्नोति न च्युतं भवति क्वचित् । तपसा तेन महता तस्मै तुष्टो जनार्दनः ॥",
            "transliteration": "dhruvaṁ sthānaṁ yad āpnoti na cyutaṁ bhavati kvacit | tapasā tena mahatā tasmai tuṣṭo janārdanaḥ ||",
            "translation": "Through supreme perseverance and steady tapas, one attains that firm, immovable station from which one never falls.",
            "meaning_for_you": "People may belittle or reject you today, but your steady discipline will elevate you to a place of lasting dignity."
        }
    },
    {
        "id": "matsya_manu_deluge",
        "tradition": "Matsya Purāṇa",
        "title": "King Manu & Staying Calm in the Great Deluge",
        "source": "Matsya Purāṇa (Chapters 1–2)",
        "themes": ["leadership_responsibility", "doubt_indecision_confusion", "failure_setback_resilience"],
        "keywords": [
            "matsya", "manu", "matsya purana", "purana", "deluge", "flood", "crisis", "chaos",
            "leadership", "calm under pressure", "preserve wisdom", "saving", "protect"
        ],
        "narrative": (
            "When the cosmic deluge threatened to drown the world, King Manu was called upon to gather the seeds of all living beings, herbs, "
            "and the sacred knowledge of the Ṛṣis onto a sturdy vessel. Guided by Matsya Avatāra across torrential storms and pitch-black waves, "
            "Manu never gave into panic. While oceans surged around him, he quietly tied the ship's cable to the golden horn of Matsya, holding "
            "firm to his responsibility of protecting life for the dawn of a new era."
        ),
        "takeaway": "When the world around you is flooded with chaos, panic changes nothing. Hold fast to what is sacred, protect what is entrusted to you, and navigate the storm with quiet faith.",
        "verse": {
            "reference": "Matsya Purāṇa 2.14",
            "sanskrit": "नावं बध्वा विशालां तां शृङ्गे मत्स्यस्य धीमतः । शान्तो मनुरभूद् धीरः प्रलयोर्मिभिरन्वितः ॥",
            "transliteration": "nāvaṁ badhvā viśālāṁ tāṁ śṛṅge matsyasya dhīmataḥ | śānto manur abhūd dhīraḥ pralayormibhir anvitaḥ ||",
            "translation": "Fastening that vast vessel securely to the horn of the wise Matsya, Manu remained tranquil, fearless, and composed amid the towering waves of dissolution.",
            "meaning_for_you": "No matter how high the waves of life rise, anchor yourself to timeless truth and take responsibility for your ship."
        }
    },
    {
        "id": "ramayana_bharata_sandals",
        "tradition": "Vālmīki Rāmāyaṇa",
        "title": "Prince Bharata & the Sacred Sandals",
        "source": "Vālmīki Rāmāyaṇa, Ayodhyā Kāṇḍa",
        "themes": ["competing_duties_conflict", "family_conflict_loyalty", "ego_pride_humility"],
        "keywords": [
            "bharata", "ramayana", "rāmāyaṇa", "sandals", "paduka", "pādukā", "loyalty", "selfless",
            "greed", "integrity", "humility", "throne", "refusing power"
        ],
        "narrative": (
            "When prince Bharata returned to Ayodhyā to find that his mother Kaikeyī had banished his beloved elder brother Rāma and secured the throne for him, "
            "Bharata was appalled. Rejecting the crown that came through injustice, he hurried to the forest to plead with Rāma to return. When Rāma refused to break "
            "his pledge to their father, Bharata placed Rāma's wooden sandals upon the royal throne, governing solely as a servant of righteousness from a modest hut outside the capital."
        ),
        "takeaway": "True nobility is never measured by power or titles gained at others' expense, but by the integrity with which you refuse unfair advantage.",
        "verse": {
            "reference": "Vālmīki Rāmāyaṇa, Ayodhyā Kāṇḍa 115.15",
            "sanskrit": "शिरसा धारयित्वा तु पादुके भरतः प्रभुः । आयोध्यां प्रययौ तूर्णं सर्वलोकहिते रतः ॥",
            "transliteration": "śirasā dhārayitvā tu pāduke bharataḥ prabhuḥ | ayodhyāṁ prayayau tūrṇaṁ sarva-loka-hite rataḥ ||",
            "translation": "Bearing the wooden sandals reverently upon his head, prince Bharata returned to Ayodhyā, completely dedicated to the welfare of all people.",
            "meaning_for_you": "Do not let selfish ambition poison your character. True leadership is humble service and upholding what is right."
        }
    },
    {
        "id": "mahabharata_shibi_justice",
        "tradition": "Mahābhārata",
        "title": "King Śibi & Protecting the Vulnerable",
        "source": "Mahābhārata, Vana Parva (Chapters 130–131)",
        "themes": ["competing_duties_conflict", "leadership_responsibility", "fear_courage_confidence"],
        "keywords": [
            "shibi", "śibi", "mahabharata", "mahābhārata", "pigeon", "hawk", "sacrifice", "justice",
            "protecting the weak", "compassion", "righteousness", "refuge"
        ],
        "narrative": (
            "A terrified dove flew into the lap of virtuous King Śibi, begging for protection from a pursuing hawk. The hawk argued that depriving him of food "
            "was an injustice that would cause his starvation. Bound by his vow never to abandon anyone who sought sanctuary (śaraṇāgata-rakṣaṇam), yet refusing to harm "
            "the hawk, King Śibi offered his own flesh, ounce for ounce on a scale, to equal the bird's weight. When even all the flesh was not enough, the King himself "
            "stepped onto the balance scale with joyful serenity."
        ),
        "takeaway": "When someone vulnerable places their trust in you, protecting them with courage and integrity is the highest duty, regardless of personal cost.",
        "verse": {
            "reference": "Mahābhārata, Vana Parva 131.29",
            "sanskrit": "न तथा तपसा धर्मो लभ्यते पार्थिवेन ह । यथा शरणागतस्यास्य त्राणेन महता विभो ॥",
            "transliteration": "na tathā tapasā dharmo labhyate pārthivena ha | yathā śaraṇāgatasyāsya trāṇena mahatā vibho ||",
            "translation": "No penance or ritual yields as glorious a dharma as extending fearlessness and protection to one who has sought refuge.",
            "meaning_for_you": "Stand by those who depend on you. Your integrity under pressure defines your true greatness."
        }
    },
]


def search_scriptural_stories(
    query: str,
    detected_theme_ids: List[str],
    top_k: int = 3,
) -> List[Dict[str, Any]]:
    """Rank and return diverse stories using semantic similarity + theme + keyword signals."""
    q_lower = query.lower()
    q_words = set(re.findall(r"[a-z]{3,}", q_lower))
    sem_scores = semantic_score_stories(query, SCRIPTURAL_ARCHIVE)

    # High-priority explicit tradition cues
    trad_cues = {
        "Vālmīki Rāmāyaṇa": ["ramayana", "rāmāyaṇa", "rama", "rāma", "sita", "sītā", "hanuman", "hanumān", "bharata", "shabari", "śabarī", "vibhisana", "vibhīṣaṇa"],
        "Mahābhārata": ["mahabharata", "mahābhārata", "pandava", "pāṇḍava", "yudhisthira", "yudhiṣṭhira", "karna", "karṇa", "shibi", "śibi", "savitri", "sāvitrī"],
        "Bhagavad Gītā": ["gita", "gītā", "geetha", "bhagavath geetha", "bhagavad gita", "arjuna", "krishna", "kṛṣṇa"],
        "Bhāgavata Purāṇa": ["bhagavata", "bhāgavata", "bhagavatham", "prahlada", "prahlāda", "sudama", "sudāmā", "bhagiratha", "bhagīratha", "ajamila", "ajāmila", "rantideva"],
        "Śiva Purāṇa": ["siva", "śiva", "shiva", "parvati", "pārvatī"],
        "Viṣṇu Purāṇa": ["vishnu purana", "viṣṇu purāṇa", "dhruva"],
        "Matsya Purāṇa": ["matsya", "manu"],
        "Mārkaṇḍeya Purāṇa": ["markandeya", "mārkaṇḍeya", "harishcandra", "hariścandra"],
        "Skanda Purāṇa": ["skanda", "valmiki", "vālmīki", "ratnakara", "ratnākara"],
        "Vāmana Purāṇa": ["vamana", "vāmana", "bali", "mahabali"],
        "Kaṭha Upaniṣad": ["katha upanishad", "kaṭha upaniṣad", "naciketa", "naciketā"],
        "Muṇḍaka Upaniṣad": ["mundaka", "muṇḍaka"],
        "Chāndogya Upaniṣad": ["chandogya", "chāndogya", "satyakama", "satyakāma"],
        "Yoga Vāsiṣṭha": ["yoga vasistha", "yoga vāsiṣṭha", "vasistha", "vāsiṣṭha"],
    }

    scored = []
    for story in SCRIPTURAL_ARCHIVE:
        # 1. Semantic cosine similarity (0.0 - 1.0)
        score = sem_scores.get(story["id"], 0.0) * 10.0

        # 2. Theme overlap (strong signal)
        for idx, tid in enumerate(detected_theme_ids):
            if tid in story["themes"]:
                score += 5.0 if idx == 0 else 2.5

        # 3. Keyword overlap with user's exact words
        for kw in story["keywords"]:
            if " " in kw:
                if kw in q_lower:
                    score += 2.5
            else:
                if kw in q_words or any(w.startswith(kw[:5]) for w in q_words if len(kw) >= 5):
                    score += 1.8

        # 4. Explicit requested tradition boost (highest priority with exact word boundary matching!)
        for trad_name, cues in trad_cues.items():
            if any(re.search(rf"\b{re.escape(cue)}\b", q_lower) for cue in cues):
                if trad_name in story["tradition"]:
                    score += 35.0

        # General Purāṇa or Epic boost if requested
        if re.search(r"\b(purana|purāṇa|puranas|purāṇas)\b", q_lower) and "purāṇa" in story["tradition"].lower():
            score += 15.0
        if re.search(r"\b(epic|epics|itihasa|itihāsa)\b", q_lower) and any(ep in story["tradition"].lower() for ep in ["rāmāyaṇa", "mahābhārata"]):
            score += 15.0
        if re.search(r"\b(upanishad|upaniṣad|upanishads|upaniṣads)\b", q_lower):
            if "upaniṣad" in story["tradition"].lower():
                score += 15.0

        scored.append((score, story))

    scored.sort(key=lambda x: x[0], reverse=True)

    selected: List[Dict[str, Any]] = []
    seen_traditions = set()

    for _, story in scored:
        if story["tradition"] not in seen_traditions:
            selected.append(story)
            seen_traditions.add(story["tradition"])
            if len(selected) >= top_k:
                break

    if len(selected) < top_k:
        selected_ids = {s["id"] for s in selected}
        for _, story in scored:
            if story["id"] not in selected_ids:
                selected.append(story)
                selected_ids.add(story["id"])
                if len(selected) >= top_k:
                    break

    return selected
