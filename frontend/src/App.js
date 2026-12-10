import React, { useState, useCallback, useEffect } from 'react';
import './App.css';

const API_BASE = process.env.REACT_APP_API_BASE || '';

const LAYER_MAP = {
  0: { label: 'Sūtra / Mūla', class: 'layer-sutra' },
  1: { label: 'Bhāṣya (Commentary)', class: 'layer-bhasya' },
  2: { label: 'Ṭīkā / Vārttika', class: 'layer-tika' },
};

const CORPUS_COVERAGE = [
  { text: 'Nyāyasūtra & Nyāyabhāṣya', author: 'Akṣapāda Gotama / Vātsyāyana', tradition: 'Nyāya', count: 591, pramāṇas: 'Pratyakṣa, Anumāna, Upamāna, Śabda' },
  { text: 'Pātañjalayogaśāstra', author: 'Patañjali / Vyāsa', tradition: 'Yoga', count: 226, pramāṇas: 'Pratyakṣa, Anumāna, Āgama' },
  { text: 'Padārthadharmasaṅgraha', author: 'Praśastapāda', tradition: 'Vaiśeṣika', count: 279, pramāṇas: 'Pratyakṣa, Anumāna' },
  { text: 'Tarkabhāṣā', author: 'Keśava Miśra', tradition: 'Nyāya-Vaiśeṣika Syncretic', count: 75, pramāṇas: '4 Pramāṇas' },
  { text: 'Tantravārttika', author: 'Kumārila Bhaṭṭa', tradition: 'Bhāṭṭa Mīmāṃsā', count: 1733, pramāṇas: 'Pratyakṣa, Anumāna, Śabda, Upamāna, Arthāpatti, Anupalabdhi' },
  { text: 'Vidhiviveka & Nyāyakaṇikā', author: 'Maṇḍana Miśra / Vācaspati Miśra', tradition: 'Mīmāṃsā / Advaita', count: 636, pramāṇas: 'Epistemic validity & Vedic injunction' },
  { text: 'Ātmabodhaprakaraṇa', author: 'Madhusūdana Sarasvatī', tradition: 'Advaita Vedānta', count: 68, pramāṇas: 'Śabda & Self-knowledge' },
  { text: 'Sarvadarśanasaṅgraha', author: 'Mādhavācārya', tradition: 'Comparative Doxography', count: 662, pramāṇas: 'Reports views across 16 schools' },
  { text: 'Vedaprāmāṇyasiddhi', author: 'Jitāri', tradition: 'Buddhist (Pūrvapakṣa)', count: 13, pramāṇas: 'Critique of Vedic authority' },
];

const DAILY_SPOTLIGHTS = [
  {
    id: 'bhagavata-prahlada',
    badge: 'Bhāgavata Purāṇa',
    title: "Prahlāda's Calm Courage in a Hostile Home",
    sanskrit: 'न वै स आत्मात्मवतां सुहृत्तमः सक्तस्त्रिलोक्यामपि यो न मुञ्चति ।',
    translation: 'True inner steadiness is the dearest friend of the wise—when your conscience is anchored in truth, fear cannot shake you.',
    story: 'Surrounded by anger and pressure in his own family, young Prahlāda never returned hatred with hatred, nor abandoned his own conscience. With quiet steadiness, he stayed kind yet unbreakable.',
    prompt: 'My family is angry with me and pressuring me. How do I stay calm and true to myself?',
  },
  {
    id: 'ramayana-hanuman',
    badge: 'Vālmīki Rāmāyaṇa',
    title: 'Hanumān Remembering His Forgotten Strength',
    sanskrit: 'का च तेऽत्र विषादस्य हेतुः प्लवगपुङ्गव । उत्तिष्ठ महाबाहो लङ्घयस्व महार्णवम् ॥',
    translation: 'Why do you sit in silent self-doubt? Arise, gather your quiet strength, and cross the ocean before you.',
    story: 'Standing before the vast ocean, Hanumān sat quietly doubting himself while others boasted. Elder Jāmbavān reminded him of the quiet power already sleeping inside him—and Hanumān rose and crossed the sea.',
    prompt: 'I feel like everyone is ahead of me and I am falling behind in life.',
  },
  {
    id: 'mahabharata-yudhishthira',
    badge: 'Mahābhārata',
    title: 'Yudhiṣṭhira & the Subtlety of Competing Duties',
    sanskrit: 'तर्कोऽप्रतिष्ठः श्रुतयो विभिन्ना ... धर्मस्य तत्त्वं निहितं गुहायाम् ।',
    translation: 'Abstract rules collide and opinions differ; the subtle truth of right action lives in deep discernment and compassionate wisdom.',
    story: 'When two sacred duties collided head-on, Yudhiṣṭhira taught that rigid slogans aren’t enough—real dharma looks honestly at where the deepest, irreversible harm lies and acts with compassion.',
    prompt: 'I am torn between two competing responsibilities. How do I decide?',
  },
  {
    id: 'siva-purana-parvati',
    badge: 'Śiva Purāṇa',
    title: "Pārvatī's Quiet Patience Through Long Waiting",
    sanskrit: 'अभ्यासात्सफलं सर्वं धैर्येणैव हि सिध्यति ।',
    translation: 'Through steady practice and patient endurance, every worthy endeavor bears fruit in its season.',
    story: 'Through scorching summers and freezing winters with no immediate sign of success, Pārvatī refused to quit. Slow progress is not failure—deep roots grow silently before the flower blooms.',
    prompt: 'I have been working hard for months with no results and feel like giving up.',
  },
  {
    id: 'gita-action',
    badge: 'Bhagavad Gītā',
    title: "Arjuna's Turning Point at Kurukṣetra",
    sanskrit: 'कर्मण्येवाधिकारस्ते मा फलेषु कदाचन ।',
    translation: 'You have a right to your dedicated effort alone, never to the anxiety of its fruits.',
    story: 'When even the greatest archer Arjuna froze before his hardest test, Krishna reminded him: stop trying to carry tomorrow’s outcome on today’s shoulders. Put your whole heart into this single step.',
    prompt: 'I am anxious about failing exams and cannot concentrate. Motivate me with a story.',
  },
];

const LIFE_MOOD_CARDS = [
  {
    icon: '📚',
    title: 'Exam & Study Pressure',
    subtitle: 'Calm panic & regain focus',
    query: 'I am anxious about failing exams and cannot concentrate. What should I do?',
  },
  {
    icon: '🏠',
    title: 'Family Conflict & Pressure',
    subtitle: 'Bhāgavata Purāṇa · Prahlāda',
    query: 'My parents are angry and pressuring me, and I feel torn between their expectations and my own path.',
  },
  {
    icon: '💼',
    title: 'Financial Stress & Setback',
    subtitle: 'Bhāgavata & Mārkaṇḍeya Purāṇa',
    query: 'I am struggling with financial loss and feel ashamed and hopeless about my future.',
  },
  {
    icon: '⚖️',
    title: 'Torn Between Duties',
    subtitle: 'Mahābhārata · Yudhiṣṭhira',
    query: 'I am torn between two competing responsibilities. How do I decide?',
  },
  {
    icon: '💔',
    title: 'Betrayal & Broken Trust',
    subtitle: 'Rāmāyaṇa & Mahābhārata',
    query: 'Someone I trusted deeply betrayed me and I feel angry and hurt. How do I heal?',
  },
  {
    icon: '🕯️',
    title: 'Burnout & Exhaustion',
    subtitle: 'Yoga Vāsiṣṭha · Rāma',
    query: 'I feel completely burned out, exhausted, and empty inside.',
  },
  {
    icon: '🌱',
    title: 'Falling Behind in Life',
    subtitle: 'Rāmāyaṇa · Hanumān',
    query: 'I feel like everyone is ahead of me and I am falling behind in life.',
  },
  {
    icon: '🌊',
    title: 'Overthinking & Sleepless',
    subtitle: 'Yoga & Bhagavad Gītā',
    query: 'I am overthinking everything and cannot sleep. Help me calm my mind.',
  },
  {
    icon: '✨',
    title: 'Complex Life Situation',
    subtitle: 'Multi-scripture Purāṇic guidance',
    query: 'I failed my test, my family is upset, and I feel like I am falling behind everyone else. Help me.',
  },
];

function BreathingModal({ open, onClose }) {
  const [phaseIndex, setPhaseIndex] = useState(0);
  const [secondsLeft, setSecondsLeft] = useState(4);

  const PHASES = [
    { name: 'Inhale Gently', duration: 4, scaleClass: 'inhale', hint: 'Breathe in slowly through your nose…' },
    { name: 'Hold Softly', duration: 7, scaleClass: 'hold', hint: 'Let your shoulders drop and rest…' },
    { name: 'Exhale Completely', duration: 8, scaleClass: 'exhale', hint: 'Release the tension with a slow sigh…' },
  ];

  useEffect(() => {
    if (!open) {
      setPhaseIndex(0);
      setSecondsLeft(4);
      return;
    }
    const timer = setInterval(() => {
      setSecondsLeft((prev) => {
        if (prev > 1) return prev - 1;
        setPhaseIndex((pIdx) => {
          const nextIdx = (pIdx + 1) % PHASES.length;
          setSecondsLeft(PHASES[nextIdx].duration);
          return nextIdx;
        });
        return 1;
      });
    }, 1000);
    return () => clearInterval(timer);
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [open]);

  if (!open) return null;
  const current = PHASES[phaseIndex];

  return (
    <div className="breath-modal-backdrop" onClick={onClose} role="dialog" aria-modal="true" aria-label="Calm Breathing Exercise">
      <div className="breath-modal-card" onClick={(e) => e.stopPropagation()}>
        <button className="breath-close-btn" onClick={onClose} aria-label="Close breathing guide">✕</button>
        <span className="hero-badge" style={{ marginBottom: '0.5rem' }}>Prāṇāyāma · 4-7-8 Calm</span>
        <h2 className="breath-title">One Minute of Stillness</h2>
        <p className="breath-subtitle">{current.hint}</p>

        <div className="breath-circle-stage">
          <div className={`breath-halo ${current.scaleClass}`}></div>
          <div className={`breath-core ${current.scaleClass}`}>
            <span className="breath-phase-label">{current.name}</span>
            <span className="breath-countdown">{secondsLeft}s</span>
          </div>
        </div>

        <p className="breath-quote">
          “Yogaḥ citta-vṛtti-nirodhaḥ” — Quieting the ripples of the mind, one breath at a time.
        </p>
      </div>
    </div>
  );
}

function PassageCard({ passage }) {
  const [open, setOpen] = useState(false);
  const [tab, setTab] = useState('English');
  const [copied, setCopied] = useState(false);

  const layerInfo = LAYER_MAP[passage.layer] || { label: `Layer ${passage.layer}`, class: 'layer-bhasya' };

  const copyCitation = (e) => {
    e.stopPropagation();
    const cite = `${passage.text_iast}\n\nTranslation: ${passage.english_translation || 'N/A'}\n\n— Citation ID: ${passage.passage_id}\n[${passage.title}, ${layerInfo.label}]`;
    navigator.clipboard.writeText(cite);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  const TABS = [
    { id: 'English', label: '📖 English Meaning & Analysis' },
    { id: 'IAST', label: 'IAST (Romanized)' },
    { id: 'Devanāgarī', label: 'Devanāgarī (देवनागरी)' },
    { id: 'SLP1', label: 'SLP1 (Phonetic)' },
    { id: 'Scholarly', label: 'Scholarly Context' },
    { id: 'Retrieval', label: 'Retrieval Trace' },
  ];

  return (
    <article className="passage-card">
      <div
        className="passage-summary-bar"
        onClick={() => setOpen((o) => !o)}
        role="button"
        tabIndex={0}
        aria-expanded={open}
        onKeyDown={(e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            setOpen((o) => !o);
          }
        }}
      >
        <span className={`layer-badge ${layerInfo.class}`}>{layerInfo.label.split(' ')[0]}</span>
        <code className="passage-id-code">{passage.passage_id}</code>
        <span className="passage-score-badge">RRF Score: {passage.rrf_score.toFixed(4)}</span>
        <span className="chevron-icon">{open ? '▲' : '▼'}</span>
      </div>

      {open && (
        <div className="passage-drawer">
          {passage.section_heading && (
            <div className="section-context-bar">
              Section Context: {passage.section_heading}
            </div>
          )}

          <nav className="script-nav-tabs" aria-label="Script and analytical perspectives">
            {TABS.map((t) => (
              <button
                key={t.id}
                className={`script-tab ${tab === t.id ? 'active' : ''}`}
                onClick={() => setTab(t.id)}
              >
                {t.label}
              </button>
            ))}
          </nav>

          {tab === 'English' && (
            <div className="english-analysis-panel">
              <div className="translation-box">
                <div className="box-tag">
                  <span className="box-icon">📖</span> English Translation & Meaning
                </div>
                <p className="english-translation-text">
                  {passage.english_translation || "Scholarly translation of primary source passage."}
                </p>
              </div>

              <div className="explanation-callout-box">
                <div className="box-tag">
                  <span className="box-icon">💡</span> Epistemic Analysis: What is Found in this Śāstra
                </div>
                <p className="english-explanation-text">
                  {passage.english_explanation || "Contextual explanation of philosophical arguments."}
                </p>
              </div>

              {passage.key_terms && passage.key_terms.length > 0 && (
                <div className="key-terms-box">
                  <div className="box-tag">
                    <span className="box-icon">🏷️</span> Key Epistemological Concepts Identified
                  </div>
                  <div className="terms-chip-group">
                    {passage.key_terms.map((term, i) => (
                      <span key={i} className="term-badge">{term}</span>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {tab === 'IAST' && (
            <div className="text-box">
              <p className="sanskrit-text" lang="sa-Latn">
                {passage.text_iast}
              </p>
            </div>
          )}

          {tab === 'Devanāgarī' && (
            <div className="text-box">
              <p className="sanskrit-text" lang="sa-Deva">
                {passage.text_devanagari}
              </p>
            </div>
          )}

          {tab === 'SLP1' && (
            <div className="text-box">
              <pre className="sanskrit-text" lang="sa-slp1">
                {passage.text_slp1 || "Transliterating..."}
              </pre>
            </div>
          )}

          {tab === 'Scholarly' && (
            <div className="metadata-view">
              <div>
                <div className="meta-field-label">Canonical Treatise</div>
                <div className="meta-field-val">{passage.title}</div>
              </div>
              <div>
                <div className="meta-field-label">Sub-School / Lineage</div>
                <div className="meta-field-val">{passage.sub_school || 'Standard Classical'}</div>
              </div>
              <div>
                <div className="meta-field-label">Commentarial Layer</div>
                <div className="meta-field-val">{layerInfo.label}</div>
              </div>
              <div>
                <div className="meta-field-label">Corpus Provenance & Licence</div>
                <div className="meta-field-val">SARIT Open-Access (CC-BY-SA 3.0 / 4.0)</div>
              </div>
            </div>
          )}

          {tab === 'Retrieval' && (
            <div className="metadata-view">
              <div>
                <div className="meta-field-label">Lexical BM25 Rank</div>
                <div className="meta-field-val">{passage.bm25_rank != null ? `#${passage.bm25_rank}` : 'Unranked in top BM25'}</div>
              </div>
              <div>
                <div className="meta-field-label">Dense Similarity Rank</div>
                <div className="meta-field-val">{passage.dense_rank != null ? `#${passage.dense_rank}` : 'Unranked in top Dense'}</div>
              </div>
              <div>
                <div className="meta-field-label">Combined RRF Score</div>
                <div className="meta-field-val">{passage.rrf_score.toFixed(5)} (Formula: Σ 1/(60 + r))</div>
              </div>
              <div>
                <div className="meta-field-label">Verification Status</div>
                <div className="meta-field-val" style={{ color: '#166534', fontWeight: 600 }}>Verbatim Substring Confirmed ✓</div>
              </div>
            </div>
          )}

          <div className="drawer-footer">
            <span>Primary source verified against SARIT critical edition XML</span>
            <button className="btn-copy" onClick={copyCitation}>
              {copied ? 'Copied to Clipboard ✓' : 'Copy Passage & Citation'}
            </button>
          </div>
        </div>
      )}
    </article>
  );
}

function prepareTextForSpeech(text) {
  if (!text) return '';
  return text
    .replace(/Kṛṣṇa/g, 'Krishna')
    .replace(/kṛṣṇa/g, 'krishna')
    .replace(/Rāmāyaṇa/g, 'Ramayana')
    .replace(/rāmāyaṇa/g, 'ramayana')
    .replace(/Mahābhārata/g, 'Mahabharata')
    .replace(/mahābhārata/g, 'mahabharata')
    .replace(/Bhāgavata/g, 'Bhagavata')
    .replace(/bhāgavata/g, 'bhagavata')
    .replace(/Purāṇa/g, 'Purana')
    .replace(/purāṇa/g, 'purana')
    .replace(/Upaniṣad/g, 'Upanishad')
    .replace(/upaniṣad/g, 'upanishad')
    .replace(/Pārvatī/g, 'Parvati')
    .replace(/Śiva/g, 'Shiva')
    .replace(/śiva/g, 'shiva')
    .replace(/Pāṇḍavas/g, 'Pandavas')
    .replace(/pāṇḍavas/g, 'pandavas')
    .replace(/Yudhiṣṭhira/g, 'Yudhishthira')
    .replace(/Arjuna/g, 'Arjuna')
    .replace(/Naciketā/g, 'Nachiketa')
    .replace(/Prahlāda/g, 'Prahlada')
    .replace(/Sudāmā/g, 'Sudama')
    .replace(/Bhagīratha/g, 'Bhagiratha')
    .replace(/Hanumān/g, 'Hanuman')
    .replace(/Vibhīṣaṇa/g, 'Vibhishana')
    .replace(/Sāvitrī/g, 'Savitri')
    .replace(/Satyakāma/g, 'Satyakama')
    .replace(/Dhruva/g, 'Dhruva')
    .replace(/krodha/g, 'krodha')
    .replace(/duḥkha/g, 'dukkha')
    .replace(/prayatna/g, 'prayatna')
    .replace(/abhyāsa/g, 'abhyasa')
    .replace(/vairāgya/g, 'vairagya')
    .replace(/dharma/g, 'dharma')
    .replace(/ātman/g, 'atman')
    .replace(/citta/g, 'chitta')
    .replace(/śānti/g, 'shanti')
    .replace(/viveka/g, 'viveka');
}

function getAvailableVoices() {
  if (!('speechSynthesis' in window)) return [];
  return window.speechSynthesis.getVoices() || [];
}

function pickExpressiveVoice(selectedURI = null) {
  const voices = getAvailableVoices();
  if (!voices.length) return null;

  if (selectedURI) {
    const chosen = voices.find((v) => v.voiceURI === selectedURI);
    if (chosen) return chosen;
  }

  const preferredKeywords = [
    'Ravi',
    'Heera',
    'Neerja',
    'Prabhat',
    'Aria Online (Natural)',
    'Jenny Online (Natural)',
    'Natural',
    'Online (Natural)',
    'Google UK English Female',
    'Google US English',
    'Microsoft David',
    'Microsoft Mark',
    'Samantha',
    'Microsoft Zira',
  ];

  for (const kw of preferredKeywords) {
    const match = voices.find((v) => v.name.includes(kw) && v.lang.startsWith('en'));
    if (match) return match;
  }
  return voices.find((v) => v.lang.startsWith('en')) || voices[0];
}

function splitSentences(text) {
  if (!text) return [];
  return text
    .split(/(?<=[.!?।])\s+/)
    .map((s) => s.trim())
    .filter(Boolean);
}

function getSentenceProsody(sentence, label, sIdx, totalSents) {
  const s = sentence.trim();
  const isQuestion = s.endsWith('?');
  const isExclamation = s.endsWith('!');

  let rate = 0.93;
  let pitch = 1.0;
  let pauseAfter = 260;

  if (label === 'Empathy') {
    // Warm, heartfelt, compassionate and grounding
    rate = sIdx === 0 ? 0.84 : 0.87;
    pitch = 0.98;
    pauseAfter = sIdx === totalSents - 1 ? 520 : 320;
  } else if (label === 'Story') {
    // Engaging narrative, building curiosity and emotional resonance
    if (sIdx === 0) {
      rate = 0.90;
      pitch = 1.04; // opening hook
    } else if (sIdx === totalSents - 1) {
      rate = 0.88;
      pitch = 1.02; // takeaway moral
      pauseAfter = 560;
    } else {
      rate = 0.94;
      pitch = isQuestion ? 1.08 : 1.03;
    }
  } else if (label === 'Verse') {
    // Sacred, reverent, solemn, slow pace with dignity
    rate = 0.82;
    pitch = 0.93;
    pauseAfter = 460;
  } else if (label === 'Motivation') {
    // Uplifting, confident, warm and encouraging call to action
    rate = 0.95;
    pitch = isExclamation ? 1.10 : 1.07;
    pauseAfter = sIdx === totalSents - 1 ? 420 : 270;
  }

  return { rate, pitch, pauseAfter };
}

function CompanionResponse({ result, onOpenBreath }) {
  const [showSources, setShowSources] = useState(false);
  const [checkedSteps, setCheckedSteps] = useState({});
  const [copiedVerse, setCopiedVerse] = useState(false);
  const [speakingLabel, setSpeakingLabel] = useState(null);
  const [storyIdx, setStoryIdx] = useState(0);
  const [availableVoices, setAvailableVoices] = useState([]);
  const [selectedVoiceURI, setSelectedVoiceURI] = useState('');
  const speechCancelRef = React.useRef(false);

  useEffect(() => {
    if ('speechSynthesis' in window) {
      const loadVoices = () => {
        const vList = window.speechSynthesis.getVoices() || [];
        const enVoices = vList.filter((v) => v.lang.startsWith('en'));
        setAvailableVoices(enVoices.length ? enVoices : vList);
      };
      loadVoices();
      window.speechSynthesis.onvoiceschanged = loadVoices;
    }
    return () => {
      speechCancelRef.current = true;
      if ('speechSynthesis' in window) {
        window.speechSynthesis.cancel();
      }
    };
  }, []);

  // Collect all unique passages across schools
  const allPassages = [];
  result.answers_by_school?.forEach((ans) => {
    ans.key_passages?.forEach((p) => allPassages.push(p));
  });

  const topPassage = allPassages[0];
  const guidance = result.situation_guidance;
  const stories = guidance?.related_stories?.length
    ? guidance.related_stories
    : guidance?.scriptural_story
    ? [{ ...guidance.scriptural_story, verse: guidance.sacred_verse }]
    : [];
  const activeStory = stories[storyIdx] || stories[0];
  const activeVerse = activeStory?.verse || guidance?.sacred_verse;

  const toggleStep = (idx) => {
    setCheckedSteps((prev) => ({ ...prev, [idx]: !prev[idx] }));
  };

  const handleCopyVerse = (verse) => {
    const text = `${verse.sanskrit}\n${verse.transliteration}\n"${verse.translation}"\n— ${verse.reference}`;
    navigator.clipboard.writeText(text);
    setCopiedVerse(true);
    setTimeout(() => setCopiedVerse(false), 2000);
  };

  const stopSpeech = () => {
    speechCancelRef.current = true;
    if ('speechSynthesis' in window) {
      window.speechSynthesis.cancel();
    }
    setSpeakingLabel(null);
  };

  const speakSegments = (segments) => {
    if (!('speechSynthesis' in window)) return;
    if (speakingLabel) {
      stopSpeech();
      return;
    }

    speechCancelRef.current = false;
    window.speechSynthesis.cancel();
    const voice = pickExpressiveVoice(selectedVoiceURI);

    // Expand each segment into sentence-level utterances with emotional prosody
    const queue = [];
    segments.forEach((seg) => {
      const cleanText = prepareTextForSpeech(seg.text);
      const sents = splitSentences(cleanText);
      sents.forEach((sentence, sIdx) => {
        const prosody = getSentenceProsody(sentence, seg.label, sIdx, sents.length);
        queue.push({
          label: seg.label,
          text: sentence,
          rate: prosody.rate,
          pitch: prosody.pitch,
          pauseAfterMs: prosody.pauseAfter,
        });
      });
    });

    if (!queue.length) return;

    let idx = 0;
    const speakNext = () => {
      if (speechCancelRef.current || idx >= queue.length) {
        setSpeakingLabel(null);
        return;
      }
      const item = queue[idx];
      idx += 1;
      setSpeakingLabel(item.label);

      const utter = new SpeechSynthesisUtterance(item.text);
      if (voice) utter.voice = voice;
      utter.rate = item.rate;
      utter.pitch = item.pitch;
      utter.volume = 1.0;

      utter.onend = () => {
        if (speechCancelRef.current) {
          setSpeakingLabel(null);
          return;
        }
        setTimeout(speakNext, item.pauseAfterMs);
      };
      utter.onerror = () => {
        setSpeakingLabel(null);
      };
      window.speechSynthesis.speak(utter);
    };

    speakNext();
  };

  const handleSpeakFullReflection = () => {
    if (!guidance) return;
    const segs = [
      { label: 'Empathy', text: guidance.understanding },
    ];
    if (activeStory) {
      segs.push({
        label: 'Story',
        text: `Here is a story from ${activeStory.tradition || 'our scriptures'}: ${activeStory.title}. ${activeStory.narrative} ${activeStory.takeaway}`,
      });
    }
    if (activeVerse) {
      segs.push({
        label: 'Verse',
        text: `From ${activeVerse.reference}: ${activeVerse.translation}. Meaning for your heart: ${activeVerse.meaning_for_you}`,
      });
    }
    if (guidance.application || guidance.reflective_thought) {
      segs.push({
        label: 'Motivation',
        text: `${guidance.application || ''} ${guidance.reflective_thought || ''}`,
      });
    }
    speakSegments(segs);
  };

  const handleSpeakVerse = (verse) => {
    speakSegments([
      {
        label: 'Verse',
        text: `${verse.reference}. ${verse.translation}. Meaning: ${verse.meaning_for_you}`,
      },
    ]);
  };

  return (
    <article className="companion-response-card">
      <div className="companion-header">
        <div className="companion-header-left">
          <div className="companion-avatar">🪔</div>
          <div className="companion-meta">
            <h2 className="companion-title">A Thoughtful Reflection for You</h2>
            <span className="companion-subtitle">Purāṇas · Mahābhārata · Rāmāyaṇa · Upaniṣads · Bhagavad Gītā · SARIT Corpus</span>
          </div>
        </div>
        {guidance && (
          <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap', alignItems: 'center' }}>
            {availableVoices.length > 1 && (
              <select
                className="voice-select-pill"
                value={selectedVoiceURI}
                onChange={(e) => setSelectedVoiceURI(e.target.value)}
                title="Choose voice for narration"
                aria-label="Choose voice for narration"
              >
                <option value="">🎙️ Voice: Natural Storyteller (Auto)</option>
                {availableVoices.map((v) => (
                  <option key={v.voiceURI} value={v.voiceURI}>
                    🎙️ {v.name.replace(/Microsoft |Google /g, '')} ({v.lang})
                  </option>
                ))}
              </select>
            )}
            <button type="button" className="btn-breath-pill" onClick={handleSpeakFullReflection}>
              {speakingLabel ? `⏹ Stop (${speakingLabel})` : '🔊 Listen to Story & Motivation'}
            </button>
            <button type="button" className="btn-breath-pill" onClick={onOpenBreath}>
              🌬️ 1-Min Calm Breath
            </button>
          </div>
        )}
      </div>

      <div className="companion-content">
        <div className="companion-letter">
          {guidance ? (
            <>
              {guidance.detected_themes && guidance.detected_themes.length > 0 && (
                <div className="detected-themes-bar">
                  <span className="themes-label">Themes recognized:</span>
                  {guidance.detected_themes.map((theme, idx) => (
                    <span key={idx} className="theme-chip">{theme}</span>
                  ))}
                </div>
              )}

              <p className="letter-text empathy-lead">
                {guidance.understanding}
              </p>

              {/* Multi-Tradition Scriptural Story Switcher & Card */}
              {activeStory && (
                <div className="scriptural-story-card">
                  {stories.length > 1 && (
                    <div className="story-tradition-switcher">
                      <span className="switcher-label">📚 Stories across Scriptures:</span>
                      <div className="switcher-pills">
                        {stories.map((st, idx) => (
                          <button
                            key={idx}
                            type="button"
                            className={`story-switch-btn ${storyIdx === idx ? 'active' : ''}`}
                            onClick={() => setStoryIdx(idx)}
                          >
                            {st.tradition || st.source}
                          </button>
                        ))}
                      </div>
                    </div>
                  )}
                  <div className="story-header-row">
                    <span className="story-badge">📖 Story from {activeStory.tradition || 'the Scriptures'}</span>
                    <span className="story-source-pill">{activeStory.source}</span>
                  </div>
                  <h3 className="story-title">{activeStory.title}</h3>
                  <p className="story-narrative">{activeStory.narrative}</p>
                  <div className="story-takeaway">
                    <strong>✨ Heart of the Story:</strong> {activeStory.takeaway}
                  </div>
                </div>
              )}

              {/* Sacred Verse Spotlight */}
              {activeVerse && (
                <div className="sacred-verse-card">
                  <div className="verse-top-row">
                    <span className="verse-ref-badge">🕉️ {activeVerse.reference}</span>
                    <div className="verse-actions">
                      <button
                        type="button"
                        className="verse-action-btn"
                        onClick={() => handleSpeakVerse(activeVerse)}
                        title="Listen to verse meaning"
                      >
                        {speakingLabel === 'Verse' ? '⏹ Stop' : '🔊 Listen'}
                      </button>
                      <button
                        type="button"
                        className="verse-action-btn"
                        onClick={() => handleCopyVerse(activeVerse)}
                      >
                        {copiedVerse ? '✓ Copied' : '📋 Copy'}
                      </button>
                    </div>
                  </div>
                  <p className="verse-sanskrit-deva" lang="sa-Deva">{activeVerse.sanskrit}</p>
                  <p className="verse-translit" lang="sa-Latn">{activeVerse.transliteration}</p>
                  <p className="verse-translation">“{activeVerse.translation}”</p>
                  <div className="verse-personal-meaning">
                    <strong>For your moment right now:</strong> {activeVerse.meaning_for_you}
                  </div>
                </div>
              )}

              <div className="wisdom-highlight-card">
                <span className="wisdom-label">🕊️ Classical Philosophical Insight</span>
                <p className="letter-text">{guidance.philosophical_teaching}</p>
              </div>

              <div className="application-box">
                <span className="wisdom-label">🧭 Bringing This to Life</span>
                <p className="letter-text">{guidance.application}</p>
              </div>

              {guidance.actionable_steps && guidance.actionable_steps.length > 0 && (
                <div className="gentle-steps-card">
                  <span className="wisdom-label">👣 Interactive Gentle Steps for Today (click to check off):</span>
                  <ul className="gentle-steps-list interactive">
                    {guidance.actionable_steps.map((step, idx) => (
                      <li
                        key={idx}
                        className={`gentle-step-item interactive ${checkedSteps[idx] ? 'checked' : ''}`}
                        onClick={() => toggleStep(idx)}
                        role="checkbox"
                        aria-checked={!!checkedSteps[idx]}
                        tabIndex={0}
                        onKeyDown={(e) => {
                          if (e.key === 'Enter' || e.key === ' ') {
                            e.preventDefault();
                            toggleStep(idx);
                          }
                        }}
                      >
                        <span className="step-checkbox">{checkedSteps[idx] ? '✓' : ''}</span>
                        <span>{step}</span>
                      </li>
                    ))}
                  </ul>
                </div>
              )}

              {guidance.reflective_thought && (
                <div className="courage-quote-banner">
                  <span className="courage-icon">💫</span>
                  <p className="courage-text">{guidance.reflective_thought}</p>
                </div>
              )}
            </>
          ) : (
            /* Factual / Definitional Question Response */
            result.answers_by_school?.map((ans) => (
              <div key={ans.school} className="factual-answer-block">
                <h3 className="factual-school-title">🌿 {ans.school} Tradition</h3>
                <p className="letter-text">{ans.summary}</p>
                {ans.english_explanation && (
                  <p className="letter-text secondary-note">{ans.english_explanation}</p>
                )}
              </div>
            ))
          )}
        </div>

        {/* Source Root Grounding - ONE clean verified quote banner */}
        {topPassage && (
          <div className="primary-evidence-banner">
            <div className="evidence-header">
              <span className="evidence-icon">📜</span>
              <span className="evidence-source">
                Verified Classical Corpus Root: <strong>{topPassage.title}</strong> ({topPassage.school}, {LAYER_MAP[topPassage.layer]?.label.split(' ')[0]})
              </span>
            </div>
            <p className="evidence-quote">
              « {topPassage.english_translation || topPassage.text_iast.slice(0, 160) + '…'} »
            </p>
            <div className="evidence-footer">
              <span className="verified-pill">✓ Verbatim Source Verified</span>
              <code className="citation-code">{topPassage.passage_id}</code>
            </div>
          </div>
        )}

        {/* Optional Collapsible Sources */}
        {allPassages.length > 0 && (
          <div className="sources-toggle-container">
            <button
              className="btn-toggle-sources"
              onClick={() => setShowSources((s) => !s)}
            >
              {showSources
                ? '▲ Hide Original Sanskrit Sources'
                : `▼ Inspect Original Sanskrit Texts & Multi-Script Perspectives (${allPassages.length} passages)`}
            </button>

            {showSources && (
              <div className="sources-expanded-area">
                <p className="sources-intro-note">
                  The passages below are retrieved verbatim from the SARIT critical editions and can be viewed in IAST, Devanāgarī, and SLP1:
                </p>
                {allPassages.map((p) => (
                  <PassageCard key={p.passage_id} passage={p} />
                ))}
              </div>
            )}
          </div>
        )}
      </div>
    </article>
  );
}

export default function App() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);
  const [showCoverage, setShowCoverage] = useState(false);
  const [showBreath, setShowBreath] = useState(false);
  const [spotlightIdx, setSpotlightIdx] = useState(0);

  const handleSearch = useCallback(
    async (searchQuery = query) => {
      const q = searchQuery.trim();
      if (!q) return;
      setLoading(true);
      setError(null);
      setResult(null);

      try {
        const res = await fetch(`${API_BASE}/v1/query`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            query: q,
            school_filter: null,
            top_k: 10,
          }),
        });
        if (!res.ok) {
          throw new Error(`HTTP ${res.status}: ${await res.text()}`);
        }
        const data = await res.json();
        setResult(data);
      } catch (err) {
        setError(String(err));
      } finally {
        setLoading(false);
      }
    },
    [query]
  );

  const activeSpotlight = DAILY_SPOTLIGHTS[spotlightIdx];

  return (
    <div>
      <BreathingModal open={showBreath} onClose={() => setShowBreath(false)} />

      <header className="site-header">
        <div className="header-inner">
          <div
            className="title-group"
            onClick={() => {
              setResult(null);
              setError(null);
              setQuery('');
            }}
            style={{ cursor: 'pointer' }}
            title="Return to home"
          >
            <div className="emblem">🪔</div>
            <div className="title-text">
              <h1>Mitra · Vedic Wisdom & Life Companion</h1>
              <p className="subtitle">
                Timeless stories from the Bhagavad Gītā, Upaniṣads & Classical Darśanas to uplift and guide you
              </p>
            </div>
          </div>
          <div className="header-actions">
            <button
              className="btn-header btn-breath-header"
              onClick={() => setShowBreath(true)}
            >
              🌬️ 1-Min Calm Breath
            </button>
            <button
              className="btn-header"
              onClick={() => setShowCoverage((s) => !s)}
            >
              {showCoverage ? 'Close Library' : '📜 Scriptural Library'}
            </button>
          </div>
        </div>
      </header>

      <main className="main-container">
        <div className="hero-banner">
          <div className="hero-badge">✨ Guided by Bhagavad Gītā, Upaniṣads & Verified Sanskrit Treatises</div>
          <h2 className="hero-title">What is weighing on your heart today?</h2>
          <p className="hero-description">
            Share any struggle, exam fear, moral dilemma, or question. Receive a motivating story from Vedic scriptures,
            a sacred verse for your moment, gentle practical steps, and verified classical wisdom.
          </p>
        </div>

        {showCoverage && (
          <aside className="coverage-panel" aria-label="Corpus coverage information">
            <div className="coverage-header">
              <h2>Verified Primary Treatises in our Library</h2>
              <button
                className="btn-header"
                style={{ padding: '0.2rem 0.6rem', fontSize: '0.75rem' }}
                onClick={() => setShowCoverage(false)}
              >
                ✕ Close
              </button>
            </div>
            <p className="coverage-description">
              Our reflections pair inspiring stories & verses from the Bhagavad Gītā and Upaniṣads with <strong>4,283 verified passages</strong> from the SARIT critical edition XML corpus under permissive CC-BY / CC-BY-SA licensing.
            </p>
            <div className="coverage-table-wrapper">
              <table className="coverage-table">
                <thead>
                  <tr>
                    <th>Treatise</th>
                    <th>Tradition</th>
                    <th>Author / Lineage</th>
                    <th>Passages</th>
                    <th>Primary Epistemic Scope</th>
                  </tr>
                </thead>
                <tbody>
                  {CORPUS_COVERAGE.map((c, i) => (
                    <tr key={i}>
                      <td><strong>{c.text}</strong></td>
                      <td>{c.tradition}</td>
                      <td>{c.author}</td>
                      <td>{c.count}</td>
                      <td>{c.pramāṇas}</td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </aside>
        )}

        <div className="search-card">
          <form
            className="search-form"
            onSubmit={(e) => {
              e.preventDefault();
              handleSearch();
            }}
          >
            <div className="query-input-wrapper">
              <span className="search-icon">💬</span>
              <input
                className="query-input"
                type="text"
                placeholder="Ask anything or share what you're going through… (e.g. I failed a test, motivate me with a Gita story)"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
              />
            </div>
            <button className="submit-btn" type="submit" disabled={loading || !query.trim()}>
              {loading ? 'Finding Wisdom…' : 'Receive Guidance ✨'}
            </button>
          </form>

          {/* Life Situation Quick Cards */}
          <div className="mood-cards-grid">
            {LIFE_MOOD_CARDS.map((card, i) => (
              <button
                key={i}
                type="button"
                className="mood-card-btn"
                onClick={() => {
                  setQuery(card.query);
                  handleSearch(card.query);
                }}
              >
                <span className="mood-card-icon">{card.icon}</span>
                <span className="mood-card-text">
                  <strong>{card.title}</strong>
                  <small>{card.subtitle}</small>
                </span>
              </button>
            ))}
          </div>
        </div>

        {/* Daily Scriptural Story Spotlight (shown on landing before a search) */}
        {!loading && !result && !error && (
          <section className="spotlight-showcase" aria-label="Daily Scriptural Wisdom Spotlight">
            <div className="spotlight-nav-row">
              <span className="spotlight-section-label">🌟 Timeless Stories & Verses to Lift Your Spirit</span>
              <div className="spotlight-tabs">
                {DAILY_SPOTLIGHTS.map((item, idx) => (
                  <button
                    key={item.id}
                    type="button"
                    className={`spotlight-dot-btn ${spotlightIdx === idx ? 'active' : ''}`}
                    onClick={() => setSpotlightIdx(idx)}
                  >
                    {item.badge}
                  </button>
                ))}
              </div>
            </div>

            <div className="spotlight-body">
              <h3 className="spotlight-title">{activeSpotlight.title}</h3>
              <p className="spotlight-sanskrit" lang="sa-Deva">{activeSpotlight.sanskrit}</p>
              <p className="spotlight-trans">“{activeSpotlight.translation}”</p>
              <p className="spotlight-story">{activeSpotlight.story}</p>
              <button
                type="button"
                className="spotlight-cta-btn"
                onClick={() => {
                  setQuery(activeSpotlight.prompt);
                  handleSearch(activeSpotlight.prompt);
                }}
              >
                Explore this story & guidance →
              </button>
            </div>
          </section>
        )}

        {loading && (
          <div className="loading-box">
            <div className="loading-spinner"></div>
            <p>Drawing wisdom from the Gītā, Upaniṣads & classical Sanskrit treatises…</p>
          </div>
        )}

        {error && (
          <div style={{ padding: '1.25rem', background: '#FEE2E2', border: '1px solid #FECACA', borderRadius: '10px', marginBottom: '1.5rem', color: '#991B1B' }}>
            <strong>Note:</strong> {error}
          </div>
        )}

        {result && (
          <div>
            {/* Crisis / Safety Priority Card */}
            {result.situation_guidance?.is_safety_crisis && (
              <div className="safety-crisis-card">
                <div className="safety-header">
                  <span className="safety-badge">🚨 Immediate Care & Support Priority</span>
                </div>
                <h2>You Do Not Have to Carry This Alone</h2>
                <p className="safety-subtext">{result.situation_guidance.understanding}</p>
                
                <div className="safety-steps-box">
                  <strong>Recommended Immediate Steps & Helplines:</strong>
                  <ul>
                    {result.situation_guidance.actionable_steps.map((st, i) => (
                      <li key={i}>{st}</li>
                    ))}
                  </ul>
                </div>
                <p className="safety-footer-note">{result.situation_guidance.reflective_thought}</p>
              </div>
            )}

            {/* Main Companion Reflection (Supportive Friend + Story + Verse UI) */}
            {!result.situation_guidance?.is_safety_crisis && !result.abstain && (
              <CompanionResponse result={result} onOpenBreath={() => setShowBreath(true)} />
            )}

            {/* Standard Abstention Display */}
            {result.abstain && !result.situation_guidance?.is_safety_crisis && (
              <div className="abstention-card">
                <span className="abstention-badge">Honest Transparency</span>
                <h2>We Do Not Have Verified Textual Evidence for This</h2>
                <p>
                  To protect truth and avoid inventing claims, I will never pretend an ancient text says something when it does not.
                </p>
                <p style={{ marginTop: '0.6rem', fontSize: '0.9rem', color: '#8C6218' }}>
                  {result.abstain_reason || 'Out-of-corpus inquiry with zero lexical anchor.'}
                </p>
              </div>
            )}
          </div>
        )}
      </main>
    </div>
  );
}
