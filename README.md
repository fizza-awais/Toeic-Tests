# TOEIC Listening & Reading — AI Exam Generator Skill

## ProficientHub Content Engine v1.0

> **What:** A prompt engineering framework (12 structured files) that turns Claude into a production-grade TOEIC L&R exam generator.
> **Output:** Structured JSON — questions, audio scripts, feedback, metadata — ready for database ingestion.
> **Scale:** Up to 100 unique exams (20,000 questions) with deduplication, topic rotation, and difficulty control.

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [File Structure](#file-structure)
3. [Quick Start](#quick-start)
4. [Installation Methods](#installation-methods)
5. [TOEIC L&R Exam Structure (Reference)](#toeic-lr-exam-structure)
6. [Generation Modes & Commands](#generation-modes--commands)
7. [JSON Output Schemas](#json-output-schemas)
8. [AudioScript Pipeline](#audioscript-pipeline)
9. [Feedback System](#feedback-system)
10. [Topic Bank & Deduplication](#topic-bank--deduplication)
11. [Validation & Anti-Hallucination](#validation--anti-hallucination)
12. [API Integration Guide](#api-integration-guide)
13. [n8n Workflow Integration](#n8n-workflow-integration)
14. [Database Schema](#database-schema)
15. [Production Pipeline](#production-pipeline)
16. [Known Limitations](#known-limitations)
17. [Roadmap](#roadmap)

---

## Architecture Overview

This is **not code** — it's a structured prompt engineering system. The 12 files work as specialized instructions that tell Claude exactly how to generate TOEIC content with exam-accurate structure, pedagogical feedback, and audio production metadata.

```
┌─────────────────────────────────────────────────────────────┐
│                     SKILL SYSTEM                            │
│                                                             │
│  SKILL.md (orchestrator)                                    │
│    ├── Determines generation mode                           │
│    ├── Routes to relevant reference files                   │
│    └── Defines output JSON schema                           │
│                                                             │
│  references/                                                │
│    ├── part1-photographs.md ──────┐                         │
│    ├── part2-question-response.md │                         │
│    ├── part3-conversations.md     ├── Content specs         │
│    ├── part4-talks.md             │   per exam part         │
│    ├── part5-incomplete-sentences.md                        │
│    ├── part6-text-completion.md   │                         │
│    ├── part7-reading-comprehension.md                       │
│    │                              │                         │
│    ├── audioscript-system.md ─────┤── Audio pipeline        │
│    ├── feedback-system.md ────────┤── Feedback engine       │
│    ├── topic-bank.md ─────────────┤── Content distribution  │
│    └── anti-hallucination-rules.md┘── Quality validation    │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                   GENERATION OUTPUT                         │
│                                                             │
│  Structured JSON per item containing:                       │
│    ├── content (question text, choices, correct answer)     │
│    ├── audio_script (segments, voices, timing, SSML)        │
│    ├── feedback (explanation, distractor analysis, tips)     │
│    └── metadata (difficulty, topic tags, content hash)       │
└───────────────────────┬─────────────────────────────────────┘
                        │
                        ▼
┌─────────────────────────────────────────────────────────────┐
│                 YOUR PLATFORM PIPELINE                      │
│                                                             │
│  1. Parse JSON → Database (PostgreSQL / Supabase / etc.)    │
│  2. Audio scripts → TTS pipeline (ElevenLabs / OpenAI)      │
│  3. Image descriptions → Image gen (Part 1, graphics)       │
│  4. Teacher review queue → Human QA                         │
│  5. Publish to student-facing platform                      │
└─────────────────────────────────────────────────────────────┘
```

---

## File Structure

```
toeic-lr-exam-generator/
│
├── README.md                                  ← You're here
├── SKILL.md                                   ← Master orchestrator (208 lines)
│
└── references/
    ├── part1-photographs.md                   ← Part 1: Photos (97 lines)
    ├── part2-question-response.md             ← Part 2: Q-R (106 lines)
    ├── part3-conversations.md                 ← Part 3: Conversations (149 lines)
    ├── part4-talks.md                         ← Part 4: Talks (122 lines)
    ├── part5-incomplete-sentences.md          ← Part 5: Incomplete Sentences (87 lines)
    ├── part6-text-completion.md               ← Part 6: Text Completion (131 lines)
    ├── part7-reading-comprehension.md         ← Part 7: Reading Comprehension (213 lines)
    ├── topic-bank.md                          ← 15 domains, 120+ scenarios (162 lines)
    ├── anti-hallucination-rules.md            ← 7-category validation (192 lines)
    ├── audioscript-system.md                  ← TTS pipeline specs (495 lines)
    └── feedback-system.md                     ← Pedagogical feedback (488 lines)

12 files | ~2,450 lines | ~113 KB total
```

---

## Quick Start

### Fastest path: Claude.ai Project

1. Create a new Project in [claude.ai](https://claude.ai)
2. Upload all 12 `.md` files to the project's **Knowledge Base**
3. Open a new conversation inside the project
4. Paste:

```
Generate 5 Part 5 (Incomplete Sentences) items with full feedback.
Difficulty: 2 easy, 2 medium, 1 hard.
Topics: HR, finance.
Output: JSON.
```

5. Claude reads the skill files automatically and returns structured JSON.

### For a full exam:

```
Generate a complete TOEIC L&R mock exam (Exam ID: TOEIC-LR-001).
All 7 parts, 200 questions total.
Include audio scripts for Parts 1-4.
Include feedback for all 200 questions.
Difficulty distribution: 30% easy, 50% medium, 20% hard.
Minimum 8 topic domains.
Output: structured JSON.
```

---

## Installation Methods

### Method 1: Claude.ai Project (recommended for testing)

Best for: Manual generation, testing, small batches.

```
1. Create Project → Upload all .md files to Knowledge
2. Each conversation in the project has access to all files
3. Generate exams interactively
```

### Method 2: Anthropic API (recommended for production)

Best for: Automated generation, CI/CD, batch processing.

```python
import anthropic
import json
from pathlib import Path

client = anthropic.Anthropic()

def load_skill_files(parts: list[int] = None, include_audio: bool = True, 
                     include_feedback: bool = True) -> str:
    """Load relevant skill files based on what you're generating."""
    
    base = Path("toeic-lr-exam-generator")
    
    # Always load these
    files = [
        base / "SKILL.md",
        base / "references" / "anti-hallucination-rules.md",
        base / "references" / "topic-bank.md",
    ]
    
    # Load part-specific references
    part_files = {
        1: "part1-photographs.md",
        2: "part2-question-response.md",
        3: "part3-conversations.md",
        4: "part4-talks.md",
        5: "part5-incomplete-sentences.md",
        6: "part6-text-completion.md",
        7: "part7-reading-comprehension.md",
    }
    
    if parts:
        for p in parts:
            files.append(base / "references" / part_files[p])
    else:
        # Full exam — load all parts
        for f in part_files.values():
            files.append(base / "references" / f)
    
    if include_audio:
        files.append(base / "references" / "audioscript-system.md")
    
    if include_feedback:
        files.append(base / "references" / "feedback-system.md")
    
    return "\n\n---\n\n".join(f.read_text() for f in files)


def generate_items(prompt: str, parts: list[int] = None, 
                   include_audio: bool = True) -> dict:
    """Generate TOEIC items with Claude."""
    
    system = load_skill_files(parts=parts, include_audio=include_audio)
    
    response = client.messages.create(
        model="claude-sonnet-4-20250514",  # or claude-opus-4-6 for highest quality
        max_tokens=16000,
        system=system,
        messages=[{"role": "user", "content": prompt}]
    )
    
    # Extract JSON from response
    text = response.content[0].text
    
    # Parse JSON (Claude may wrap it in ```json blocks)
    if "```json" in text:
        json_str = text.split("```json")[1].split("```")[0]
    elif "```" in text:
        json_str = text.split("```")[1].split("```")[0]
    else:
        json_str = text
    
    return json.loads(json_str)


# --- USAGE EXAMPLES ---

# Generate Part 5 items only
items = generate_items(
    prompt="Generate 30 Part 5 items with feedback. Output JSON.",
    parts=[5],
    include_audio=False
)

# Generate full Listening section
listening = generate_items(
    prompt="""Generate the complete Listening section (100 questions):
    Part 1: 6 photos, Part 2: 25 Q-R, Part 3: 13 conversations, Part 4: 10 talks.
    Include audio scripts and feedback. Exam ID: TOEIC-LR-001. Output JSON.""",
    parts=[1, 2, 3, 4],
    include_audio=True
)

# Batch: Generate Part 7 with cross-exam dedup
for exam_num in range(1, 6):
    exam = generate_items(
        prompt=f"""Generate Part 7 Reading Comprehension (54 questions).
        Exam ID: TOEIC-LR-{exam_num:03d}.
        10 single passage sets (29 Qs) + 2 double (10 Qs) + 3 triple (15 Qs).
        Include feedback. Avoid topics: {previously_used_topics}.
        Output JSON.""",
        parts=[7],
        include_audio=False
    )
    save_to_db(exam)
```

### Method 3: Claude Code (CLI)

Best for: Rapid iteration, local development, scripting.

```bash
# Generate a single part
claude -p "Read the skill at ./toeic-lr-exam-generator/SKILL.md and \
references/part5-incomplete-sentences.md. Generate 30 Part 5 items with \
feedback. Output JSON to stdout." > part5_output.json

# Generate full exam
claude -p "Read all files in ./toeic-lr-exam-generator/. Generate a complete \
TOEIC L&R exam (200 Qs) with audio scripts and feedback. Exam ID: TOEIC-LR-001. \
Output JSON." > exam_001.json
```

### Method 4: n8n Workflow

See [n8n Workflow Integration](#n8n-workflow-integration) section below.

---

## TOEIC L&R Exam Structure

**These numbers are defined by ETS and must never change:**

```
TOEIC Listening & Reading Test
├── 200 multiple-choice questions
├── 2 hours total
│
├── LISTENING (≈45 min, 100 questions)
│   ├── Part 1: Photographs                  6 Qs   (A-D, audio-only options)
│   ├── Part 2: Question-Response           25 Qs   (A-C only! 3 choices, audio-only)
│   ├── Part 3: Conversations               39 Qs   (13 conv × 3 Qs, 2-3 have graphics)
│   └── Part 4: Talks                       30 Qs   (10 talks × 3 Qs, 2-3 have graphics)
│
└── READING (75 min, 100 questions)
    ├── Part 5: Incomplete Sentences        30 Qs   (A-D)
    ├── Part 6: Text Completion             16 Qs   (4 texts × 4 blanks each)
    │                                                (exactly 1 sentence-insertion per text)
    └── Part 7: Reading Comprehension       54 Qs
        ├── Single passages                 29 Qs   (10 sets, 2-4 Qs each)
        ├── Double passages                 10 Qs   (2 sets × 5 Qs)
        └── Triple passages                 15 Qs   (3 sets × 5 Qs)

Scoring: 5-495 Listening + 5-495 Reading = 10-990 Total
```

**Key gotchas your code must enforce:**
- Part 2 has **3 choices (A-C)**, not 4. Everything else has 4 (A-D).
- Part 6 must have **exactly 1 sentence-insertion blank per text** (not 0, not 2).
- Part 7 multi-passage: **exactly 2 double + 3 triple** passage sets.
- Full exam = **exactly 200 questions**. Validate this before saving.

---

## Generation Modes & Commands

### Mode 1: Single Item (for testing)

```
Generate 1 Part 2 (Question-Response) item.
Include audio script and feedback.
Output JSON.
```

### Mode 2: Practice Set (for a specific part)

```
Generate a Part 3 practice set:
- 5 conversations (3×2-speaker, 2×3-speaker)
- 1 conversation with graphic (schedule)
- 15 questions total
- Audio scripts with accent mix (US, UK, AU, CA)
- Full feedback for every question
- Topics: travel, office, retail
Output JSON.
```

### Mode 3: Full Section

```
Generate the complete Reading section (100 questions):
- Part 5: 30 incomplete sentences
- Part 6: 4 texts × 4 blanks = 16 questions
- Part 7: 10 single (29 Qs) + 2 double (10 Qs) + 3 triple (15 Qs) = 54 Qs
- Full feedback for all 100 questions
- Difficulty: 30% easy, 50% medium, 20% hard
- Minimum 8 topic domains
Output JSON.
```

### Mode 4: Full Mock Exam

```
Generate complete TOEIC L&R exam (Exam ID: TOEIC-LR-001):

LISTENING (100 Qs): Parts 1-4 with audio scripts
READING (100 Qs): Parts 5-7

All 200 questions include:
- Feedback (correct explanation + distractor analysis + tip + skill tag)
- Audio scripts for Parts 1-4 (with speaker configs, timing, SSML)
- Difficulty tagged: 30% easy / 50% medium / 20% hard
- Minimum 8 topic domains from topic bank

Output: structured JSON.
```

### Mode 5: Batch (multiple exams)

```
BATCH GENERATION — Exams TOEIC-LR-001 through TOEIC-LR-005:

Generate 5 complete exams (200 Qs each = 1,000 total).

Deduplication rules:
1. No scenario reused in consecutive exams
2. Rotate character names from name bank
3. Each exam covers minimum 8 of 15 domains
4. No identical question stems across exams
5. Vocabulary: 60% Tier 1, 30% Tier 2, 10% Tier 3

Include audio scripts + feedback for every item.
Output: 5 separate JSON objects + 1 content registry.
```

### Mode 6: Feedback Only (for existing items)

```
I have these Part 5 items already generated: [paste items]

Generate feedback for each following the feedback system:
- Correct answer explanation with grammar rule
- Distractor analysis for every wrong option
- Skill tag, actionable tip, difficulty note

Output JSON.
```

### Mode 7: Audio Scripts Only (for existing Listening items)

```
I have these Part 3 conversations: [paste conversations]

Generate audio scripts following the audioscript system:
- Segment IDs, speaker assignments, accent tags
- Timing/pauses in ms
- SSML markup for TTS
- Pronunciation notes
- Assembly order for track generation

Output JSON.
```

---

## JSON Output Schemas

### Reading Item (Part 5 example)

```json
{
  "exam_id": "TOEIC-LR-001",
  "part": 5,
  "question_number": 105,
  "category": "word_form",
  "difficulty": "medium",
  "topic_tags": ["marketing", "business_strategy"],
  
  "content": {
    "sentence": "The marketing team ------- completed the campaign analysis.",
    "blank_position": 4,
    "choices": {
      "A": "success",
      "B": "successful",
      "C": "successfully",
      "D": "succeed"
    },
    "correct_answer": "C"
  },
  
  "feedback": {
    "correct_answer_explanation": {
      "text": "An adverb is needed to modify the verb 'completed'.",
      "grammar_rule": "adverb_modifies_verb",
      "pattern": "[Subject] + [ADVERB] + [verb] + [object]"
    },
    "distractor_analysis": {
      "A": {
        "text": "'Success' is a noun. Cannot modify a verb.",
        "trap_type": "wrong_part_of_speech",
        "pos": "noun"
      },
      "B": {
        "text": "'Successful' is an adjective. Modifies nouns, not verbs.",
        "trap_type": "wrong_part_of_speech",
        "pos": "adjective"
      },
      "D": {
        "text": "'Succeed' is a verb. Two verbs can't stack without auxiliary.",
        "trap_type": "wrong_part_of_speech",
        "pos": "verb"
      }
    },
    "skill_tag": "word_form_adverb",
    "tip": "Blank between subject and verb → almost always an adverb.",
    "grammar_lesson": {
      "title": "Adverbs vs. Adjectives",
      "rule": "Adverbs (-ly) modify verbs. Adjectives modify nouns.",
      "examples": [
        "She spoke clearly. (adverb → verb)",
        "It was a clear explanation. (adjective → noun)"
      ]
    }
  },
  
  "metadata": {
    "content_hash": "a1b2c3d4e5f6",
    "generation_timestamp": "2026-02-24T12:00:00Z",
    "review_status": "pending"
  }
}
```

### Listening Item (Part 3 example)

```json
{
  "exam_id": "TOEIC-LR-001",
  "part": 3,
  "conversation_number": 5,
  "question_range": [41, 42, 43],
  "speaker_count": 2,
  "has_graphic": false,
  "difficulty": "medium",
  "topic_tags": ["office", "scheduling"],
  
  "content": {
    "conversation_script": [
      {"speaker": "M", "text": "Hi, have you booked a room for our meeting?"},
      {"speaker": "F", "text": "Not yet. Most rooms are taken."},
      {"speaker": "M", "text": "We only need it from nine to ten."},
      {"speaker": "F", "text": "Room B is free. I'll reserve it."}
    ],
    "questions": [
      {
        "question_number": 41,
        "question_text": "What are the speakers discussing?",
        "choices": {"A": "...", "B": "...", "C": "...", "D": "..."},
        "correct_answer": "B",
        "question_type": "main_idea",
        "difficulty": "easy"
      },
      {
        "question_number": 42,
        "question_text": "When will they use the room?",
        "choices": {"A": "...", "B": "...", "C": "...", "D": "..."},
        "correct_answer": "A",
        "question_type": "specific_detail",
        "difficulty": "easy"
      },
      {
        "question_number": 43,
        "question_text": "What will the woman probably do next?",
        "choices": {"A": "...", "B": "...", "C": "...", "D": "..."},
        "correct_answer": "C",
        "question_type": "next_action",
        "difficulty": "medium"
      }
    ]
  },
  
  "audio_script": {
    "segments": [
      {
        "segment_id": "P3_C5_intro",
        "type": "narrator",
        "text": "Questions 41 through 43 refer to the following conversation.",
        "voice": "narrator",
        "pause_after_ms": 1500
      },
      {
        "segment_id": "P3_C5_turn1",
        "type": "dialogue",
        "speaker": "M",
        "voice_config": {
          "accent": "american",
          "gender": "male",
          "age_range": "30-45",
          "speed": "normal"
        },
        "text": "Hi, have you booked a room for our meeting?",
        "pause_after_ms": 300
      },
      {
        "segment_id": "P3_C5_turn2",
        "type": "dialogue",
        "speaker": "F",
        "voice_config": {
          "accent": "british",
          "gender": "female",
          "age_range": "25-40",
          "speed": "normal"
        },
        "text": "Not yet. Most rooms are taken.",
        "pause_after_ms": 300
      },
      {
        "segment_id": "P3_C5_Q41",
        "type": "question_read",
        "text": "Number forty-one. What are the speakers discussing?",
        "voice": "narrator",
        "pause_after_ms": 8000
      }
    ],
    "ssml": "<speak>...</speak>",
    "total_duration_estimate_seconds": 40,
    "track_filename": "TOEIC-LR-001_P3_Q41-43.mp3"
  },
  
  "feedback": {
    "conversation_context": "Two colleagues scheduling a meeting room",
    "questions_feedback": [
      {
        "question_number": 41,
        "correct_answer_explanation": {
          "text": "They are discussing booking a meeting room.",
          "evidence_quote": "Hi, have you booked a room for our meeting?"
        },
        "distractor_analysis": {
          "A": {"text": "...", "trap_type": "related_topic"},
          "C": {"text": "...", "trap_type": "mentioned_but_not_main"},
          "D": {"text": "...", "trap_type": "not_mentioned"}
        },
        "skill_tag": "main_idea",
        "tip": "Main idea questions → focus on what MOST of the conversation is about."
      }
    ]
  },
  
  "metadata": {
    "content_hash": "f7g8h9i0j1k2",
    "generation_timestamp": "2026-02-24T12:00:00Z",
    "review_status": "pending"
  }
}
```

### Full Exam Wrapper

```json
{
  "exam_id": "TOEIC-LR-001",
  "exam_type": "TOEIC_LISTENING_READING",
  "generated_at": "2026-02-24T12:00:00Z",
  "total_questions": 200,
  
  "sections": [
    {
      "section": "LISTENING",
      "time_minutes": 45,
      "total_questions": 100,
      "parts": [
        {"part_number": 1, "part_name": "Photographs", "question_count": 6, "items": [...]},
        {"part_number": 2, "part_name": "Question-Response", "question_count": 25, "items": [...]},
        {"part_number": 3, "part_name": "Conversations", "question_count": 39, "items": [...]},
        {"part_number": 4, "part_name": "Talks", "question_count": 30, "items": [...]}
      ]
    },
    {
      "section": "READING",
      "time_minutes": 75,
      "total_questions": 100,
      "parts": [
        {"part_number": 5, "part_name": "Incomplete Sentences", "question_count": 30, "items": [...]},
        {"part_number": 6, "part_name": "Text Completion", "question_count": 16, "items": [...]},
        {"part_number": 7, "part_name": "Reading Comprehension", "question_count": 54, "items": [...]}
      ]
    }
  ],
  
  "audio_manifest": {
    "total_tracks": 100,
    "full_exam_track": "TOEIC-LR-001_LISTENING_FULL.mp3",
    "individual_tracks": ["TOEIC-LR-001_P1_Q01.mp3", "..."],
    "accent_distribution": {"american": 25, "british": 25, "canadian": 25, "australian": 25},
    "total_duration_estimate_seconds": 2700
  },
  
  "feedback_bundle": {
    "explanations_count": 200,
    "includes_distractor_analysis": true,
    "includes_skill_tags": true,
    "includes_tips": true,
    "ai_coach_ready": true
  },
  
  "metadata": {
    "difficulty_distribution": {"easy": 0.30, "medium": 0.50, "hard": 0.20},
    "topic_domains_used": ["corporate", "finance", "hr", "travel", "retail", "tech", "dining", "health"],
    "generation_seed": "unique-seed-for-reproducibility"
  }
}
```

---

## AudioScript Pipeline

The audio system generates production-ready blueprints for TTS conversion of all Listening content (Parts 1-4).

### What It Produces Per Item

| Field | Description |
|-------|-------------|
| `segments[]` | Ordered list of audio segments (narrator intros, dialogue turns, question reads) |
| `segment_id` | Unique ID per segment (`P3_C5_turn1`) for tracking/assembly |
| `voice_config` | Per-speaker: accent, gender, age_range, speaking_style, speed |
| `pause_after_ms` | Silence duration after each segment (TOEIC-accurate timing) |
| `ssml` | W3C SSML markup for TTS engines supporting it |
| `pronunciation_notes` | Inline tags: `{stress:}`, `{reduce:}`, `{spell:}`, `{number:}`, `{pause:}`, `{tone:}` |
| `track_filename` | Suggested filename: `TOEIC-LR-{exam_id}_P{part}_Q{range}.mp3` |
| `total_duration_estimate_seconds` | Estimated spoken duration |

### Accent Distribution (enforced per exam)

| Accent | Target % | Notes |
|--------|----------|-------|
| American English | 25% | Standard General American |
| British English | 25% | RP or standard |
| Canadian English | 25% | Similar to American with variations |
| Australian/NZ English | 25% | Standard Australian |

Within a single conversation, speakers CAN have different accents (realistic international workplace).

### TOEIC Timing Constants

| Event | Pause (ms) | Notes |
|-------|-----------|-------|
| After each option (Part 1/2) | 5,000 | 8,000 on last option |
| Between dialogue turns | 200-500 | Natural conversation flow |
| After each question read (Part 3/4) | 8,000 | Student marking time |
| Between conversations/talks | 2,000 | Mental reset |
| After part directions | 3,000 | Reading time |

### Supported TTS Providers

| Provider | Quality | Cost/hr | Best For |
|----------|---------|---------|----------|
| ElevenLabs | Premium | ~$11 | Production |
| OpenAI TTS | High | ~$15 | Prototyping |
| Azure Neural TTS | High | ~$16 | SSML support |
| Google Cloud TTS | Good | ~$4 | Bulk/testing |

### Audio Output Specs

```
Format:       MP3 (distribution) + WAV (master)
Sample rate:  44100 Hz
Bit depth:    16-bit (WAV) / 192 kbps (MP3)
Channels:     Mono
Normalization: -16 LUFS (broadcast standard)
Silence:      500ms lead-in, 1000ms lead-out
```

### TTS Integration Pseudocode

```python
from elevenlabs import generate, Voice, VoiceSettings

VOICE_MAP = {
    "narrator": "Rachel",           # Neutral American
    "american_male": "Josh",
    "american_female": "Rachel",
    "british_male": "Harry",
    "british_female": "Charlotte",
    "australian_male": "Liam",
    "australian_female": "Freya",
    "canadian_male": "Ethan",       # Use American with slight pitch shift
    "canadian_female": "Elli",
}

def render_audio_segment(segment: dict) -> bytes:
    """Convert a single audio segment to audio bytes."""
    voice_key = f"{segment['voice_config']['accent']}_{segment['voice_config']['gender']}"
    voice_name = VOICE_MAP.get(voice_key, "Rachel")
    
    audio = generate(
        text=segment["text"],
        voice=voice_name,
        model="eleven_multilingual_v2"
    )
    
    # Add silence after
    silence = generate_silence(segment["pause_after_ms"])
    return audio + silence

def assemble_track(segments: list[dict]) -> bytes:
    """Assemble ordered segments into a single track."""
    return b"".join(render_audio_segment(s) for s in segments)
```

Full specifications: `references/audioscript-system.md`

---

## Feedback System

Every generated item includes structured pedagogical feedback supporting 3 delivery modes.

### Delivery Modes

| Mode | Trigger | Content |
|------|---------|---------|
| **Instant** | Practice mode, after each answer | Full explanation + distractors + tip |
| **Post-Exam** | Mock test, after submission | All explanations + analytics + study plan |
| **AI Coach** | Premium, conversational | Interactive Q&A about any item |

### Feedback Structure Per Item

```typescript
interface ItemFeedback {
  correct_answer_explanation: {
    text: string;               // Why correct answer is correct
    evidence_quote?: string;     // Direct quote from passage/script
    grammar_rule?: string;       // Named grammar rule (Part 5/6)
    pattern?: string;            // Generalizable pattern
  };
  
  distractor_analysis: {
    [choice: string]: {
      text: string;             // Why this choice is wrong
      trap_type: TrapType;      // Categorized trap type
      why_tempting?: string;    // Why students pick this
    };
  };
  
  skill_tag: string;             // e.g., "word_form_adverb", "inference", "main_idea"
  tip: string;                   // Actionable study advice
  difficulty_note?: string;      // Context for self-assessment
  
  grammar_lesson?: {             // Only for Part 5/6
    title: string;
    rule: string;
    examples: string[];
  };
}

type TrapType = 
  | "wrong_part_of_speech"
  | "opposite_action"
  | "wrong_location"
  | "repeated_word_topic_shift"
  | "wrong_question_type"
  | "mentioned_but_not_answer"
  | "extreme_inference"
  | "wrong_speaker_attribution"
  | "related_topic_wrong_position"
  | "similar_sound"
  | "unsupported_inference"
  | "not_mentioned";
```

### Post-Exam Analytics Schema

```typescript
interface ExamAnalytics {
  summary: {
    total_correct: number;       // out of 200
    estimated_scaled_score: {
      listening: number;         // 5-495
      reading: number;           // 5-495
      total: number;             // 10-990
    };
  };
  
  part_breakdown: {
    [part: number]: {
      correct: number;
      total: number;
      accuracy: number;          // 0.0-1.0
    };
  };
  
  skill_analysis: {
    strongest: string[];         // top skill tags
    weakest: string[];           // bottom skill tags
    error_patterns: {
      pattern: string;           // e.g., "repeated_word_trap"
      occurrences: number;
      parts_affected: number[];
      recommendation: string;
    }[];
  };
  
  study_plan: {
    priorities: {
      part: number;
      focus: string;
      recommended_count: number;
    }[];
  };
}
```

Full specifications: `references/feedback-system.md`

---

## Topic Bank & Deduplication

### 15 Domains

| # | Domain | Priority | Exam Coverage |
|---|--------|----------|---------------|
| 1 | Corporate Management | HIGH | Every exam |
| 2 | Finance & Budgeting | HIGH | Every exam |
| 3 | Human Resources | HIGH | Every exam |
| 4 | Marketing & Sales | HIGH | Every exam |
| 5 | Manufacturing & QC | MEDIUM | 70% of exams |
| 6 | Technology & IT | MEDIUM | 70% of exams |
| 7 | Travel & Transportation | HIGH | Every exam |
| 8 | Dining & Entertainment | MEDIUM | 70% of exams |
| 9 | Health & Wellness | MEDIUM | 70% of exams |
| 10 | Real Estate & Facilities | MEDIUM | 60% of exams |
| 11 | Retail & Shopping | HIGH | Every exam |
| 12 | Media & Communications | MEDIUM | 60% of exams |
| 13 | Legal & Compliance | LOW | 40-60% of exams |
| 14 | Education & Training | MEDIUM | 70% of exams |
| 15 | Environment & Sustainability | LOW | 40-60% of exams |

### Deduplication Rules (3 levels)

```
Level 1: Domain Rotation
  → Min 8 domains per exam, max 25% from any single domain
  → HIGH domains in every exam, LOW domains rotate in blocks of 10

Level 2: Scenario Deduplication
  → Same scenario cannot appear in consecutive exams
  → Min 5-exam gap before reusing a scenario
  → When recycling: change names, company, location, numbers

Level 3: Content Fingerprinting
  → Hash: domain + scenario + key_noun + key_verb + correct_answer
  → Flag if >80% similar to any previous item
  → If flagged → regenerate with different angle
```

### Content Registry (for batch tracking)

```json
{
  "exam_id": "TOEIC-LR-042",
  "domains_used": ["corporate", "travel", "retail", "HR", "finance", "tech", "dining", "health"],
  "scenarios_used": [
    {"domain": "travel", "scenario": "flight_booking", "last_used_in": "TOEIC-LR-037"},
    {"domain": "HR", "scenario": "onboarding", "last_used_in": "TOEIC-LR-035"}
  ],
  "names_used": ["Sarah Mitchell", "Wei Zhang", "Marco Rossi"],
  "tier3_vocabulary_used": ["contingency", "procurement"],
  "content_hashes": ["a1b2c3...", "d4e5f6..."]
}
```

Full specifications: `references/topic-bank.md`

---

## Validation & Anti-Hallucination

7 validation categories. Every item must pass all checks before being saved.

### Hard Constraints (auto-reject on failure)

| Check | Rule |
|-------|------|
| Structural | Question counts per part must be exact (6/25/39/30/30/16/54) |
| Structural | Part 2 = 3 choices (A-C), all other parts = 4 choices (A-D) |
| Structural | Full exam = exactly 200 questions |
| Answer | Exactly 1 correct answer per question (no ambiguity) |
| Answer | All distractors must be unambiguously wrong |
| Content | No real company/people names |
| Content | No copyrighted ETS content |

### Soft Constraints (flag for review)

| Check | Rule |
|-------|------|
| Linguistic | Answer choices should be ±30% same length |
| Linguistic | No "always/never" language traps |
| Difficulty | Distribution should be ~30/50/20 (easy/medium/hard) |
| Topic | Min 8 domains, max 25% per domain |
| Repetition | No identical stems across exams in batch |

### Validation Pseudocode

```python
def validate_exam(exam: dict) -> list[str]:
    """Returns list of validation errors. Empty = valid."""
    errors = []
    
    # Structural checks
    total_qs = sum(p["question_count"] for s in exam["sections"] for p in s["parts"])
    if total_qs != 200:
        errors.append(f"HARD: Total questions = {total_qs}, expected 200")
    
    for section in exam["sections"]:
        for part in section["parts"]:
            expected = {1: 6, 2: 25, 3: 39, 4: 30, 5: 30, 6: 16, 7: 54}
            pn = part["part_number"]
            if part["question_count"] != expected[pn]:
                errors.append(f"HARD: Part {pn} has {part['question_count']} Qs, expected {expected[pn]}")
            
            # Part 2: must be 3 choices
            if pn == 2:
                for item in part["items"]:
                    if len(item["content"]["choices"]) != 3:
                        errors.append(f"HARD: Part 2 Q{item['question_number']} has {len(item['content']['choices'])} choices, expected 3")
    
    # Answer validity
    for item in get_all_items(exam):
        correct = item["content"]["correct_answer"]
        if correct not in item["content"]["choices"]:
            errors.append(f"HARD: Q{item['question_number']} correct answer '{correct}' not in choices")
    
    # Difficulty distribution
    difficulties = [item["difficulty"] for item in get_all_items(exam)]
    easy_pct = difficulties.count("easy") / len(difficulties)
    if not (0.25 <= easy_pct <= 0.35):
        errors.append(f"SOFT: Easy items = {easy_pct:.0%}, expected ~30%")
    
    return errors
```

Full specifications: `references/anti-hallucination-rules.md`

---

## API Integration Guide

### Recommended Models

| Model | Use Case | Token Budget | Quality |
|-------|----------|-------------|---------|
| `claude-sonnet-4-20250514` | Batch generation, individual parts | 16K output | High |
| `claude-opus-4-6` | Full exams, complex Part 7 | 32K output | Highest |

### Token Budget Planning

| Generation Task | Input (skill files) | Output | Total |
|----------------|-------------------|--------|-------|
| 5 items (any part) | ~15K | ~4K | ~19K |
| 30 Part 5 items + feedback | ~20K | ~12K | ~32K |
| Full Listening section (100 Qs) | ~40K | ~30K | ~70K |
| Full Reading section (100 Qs) | ~35K | ~25K | ~60K |
| Full exam (200 Qs) | ~60K | ~50K | ~110K |

**For full exams:** Generate Listening and Reading sections in separate API calls, then merge. This keeps each call within token limits.

### Chunking Strategy for Large Generations

```python
async def generate_full_exam(exam_id: str) -> dict:
    """Generate full exam by chunking into section-level calls."""
    
    # Generate Listening (4 parts, ~45K tokens)
    listening = await generate_items(
        prompt=f"Generate Listening section for {exam_id}. Parts 1-4, 100 Qs total. JSON.",
        parts=[1, 2, 3, 4],
        include_audio=True
    )
    
    # Generate Reading (3 parts, ~35K tokens)
    reading = await generate_items(
        prompt=f"Generate Reading section for {exam_id}. Parts 5-7, 100 Qs total. JSON.",
        parts=[5, 6, 7],
        include_audio=False
    )
    
    # Merge
    return {
        "exam_id": exam_id,
        "sections": [listening, reading],
        "total_questions": 200,
        "generated_at": datetime.utcnow().isoformat()
    }
```

### Cost Estimation

| Task | Tokens (est.) | Cost (Sonnet) | Cost (Opus) |
|------|--------------|---------------|-------------|
| 1 full exam | ~110K | ~$0.55 | ~$2.75 |
| 10 exams | ~1.1M | ~$5.50 | ~$27.50 |
| 100 exams | ~11M | ~$55 | ~$275 |

---

## n8n Workflow Integration

### Basic Workflow: Generate → Validate → Store

```
[Schedule Trigger] (daily/weekly)
       │
       ▼
[Read Binary Files] → Load skill .md files
       │
       ▼
[AI Agent: Claude] 
  System: skill files content
  Prompt: "Generate 30 Part 5 items. JSON."
       │
       ▼
[Code Node: Parse JSON]
  - Extract items array
  - Validate structure
  - Add generation metadata
       │
       ▼
[IF: Validation Pass?]
  ├── YES → [Supabase/PostgreSQL: Insert Items]
  │              │
  │              ▼
  │         [Slack Notification: "30 items generated and saved"]
  │
  └── NO  → [Slack Alert: "Validation failed: {errors}"]
```

### Advanced Workflow: Full Exam Pipeline

```
[Webhook Trigger] POST /generate-exam { exam_id, parts }
       │
       ▼
[Code Node] → Build prompt from parameters
       │
       ▼
[Claude: Generate Listening] → JSON
       │
       ▼
[Claude: Generate Reading] → JSON
       │
       ▼
[Code Node: Merge + Validate]
       │
       ├── [Supabase: Save Exam]
       ├── [ElevenLabs: Queue Audio TTS] (from audio_scripts)
       ├── [Queue: Teacher Review] (flagged items)
       └── [Webhook Response: { exam_id, status, question_count }]
```

---

## Database Schema

### Suggested Tables (PostgreSQL / Supabase)

```sql
-- Core exam structure
CREATE TABLE exams (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    exam_id VARCHAR(20) UNIQUE NOT NULL,  -- "TOEIC-LR-001"
    exam_type VARCHAR(50) NOT NULL DEFAULT 'TOEIC_LISTENING_READING',
    status VARCHAR(20) DEFAULT 'draft',   -- draft, review, production
    difficulty_distribution JSONB,
    topic_domains TEXT[],
    generated_at TIMESTAMPTZ DEFAULT NOW(),
    published_at TIMESTAMPTZ
);

-- Individual questions
CREATE TABLE items (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    exam_id UUID REFERENCES exams(id),
    part_number INTEGER NOT NULL CHECK (part_number BETWEEN 1 AND 7),
    question_number INTEGER NOT NULL,
    category VARCHAR(50),                 -- "word_form", "vocabulary", "inference"
    difficulty VARCHAR(10),               -- "easy", "medium", "hard"
    topic_tags TEXT[],
    content JSONB NOT NULL,               -- question text, choices, correct answer
    feedback JSONB,                       -- explanation, distractors, tip
    audio_script JSONB,                   -- segments, voices, timing (Parts 1-4)
    content_hash VARCHAR(64),             -- for deduplication
    review_status VARCHAR(20) DEFAULT 'pending',
    reviewer_notes TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    UNIQUE(exam_id, question_number)
);

-- Passage groups (Part 3 conversations, Part 6 texts, Part 7 passages)
CREATE TABLE passage_groups (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    exam_id UUID REFERENCES exams(id),
    part_number INTEGER NOT NULL,
    group_number INTEGER NOT NULL,        -- conversation_number, text_number, passage_set_number
    passage_type VARCHAR(30),             -- "conversation", "talk", "email", "double", "triple"
    content JSONB NOT NULL,               -- passage text, graphic description
    has_graphic BOOLEAN DEFAULT FALSE,
    graphic_type VARCHAR(30),
    speaker_count INTEGER,                -- for Parts 3-4
    audio_script JSONB                    -- full conversation/talk audio blueprint
);

-- Content registry for cross-exam deduplication
CREATE TABLE content_registry (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    exam_id UUID REFERENCES exams(id),
    domain VARCHAR(50),
    scenario VARCHAR(100),
    content_hash VARCHAR(64),
    names_used TEXT[],
    tier3_vocabulary TEXT[],
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Student performance tracking
CREATE TABLE student_responses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    student_id UUID NOT NULL,
    item_id UUID REFERENCES items(id),
    student_answer CHAR(1),
    is_correct BOOLEAN,
    time_spent_seconds INTEGER,
    attempt_number INTEGER DEFAULT 1,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_items_exam ON items(exam_id);
CREATE INDEX idx_items_part ON items(part_number);
CREATE INDEX idx_items_hash ON items(content_hash);
CREATE INDEX idx_registry_hash ON content_registry(content_hash);
CREATE INDEX idx_responses_student ON student_responses(student_id);
```

---

## Production Pipeline

```
1. GENERATE (Claude API + this skill)
   → Structured JSON with content + audio scripts + feedback
   
2. VALIDATE (automated)
   → Run validation checks
   → Flag items that need human review
   
3. TEACHER REVIEW (human)
   → Review flagged items in admin dashboard
   → Approve / reject / edit
   
4. AUDIO PRODUCTION (TTS pipeline)
   → Feed audio_script segments to TTS provider
   → Assemble individual tracks + full exam track
   → Normalize, format, validate audio
   
5. IMAGE PRODUCTION (Part 1 photos + graphics)
   → Feed image_descriptions to image gen pipeline
   → Generate Part 1 photographs
   → Generate graphic assets (schedules, maps, tables)
   
6. QA (automated + spot-check)
   → Automated: total questions, answer validity, audio completeness
   → Human: random 10% spot-check per exam
   
7. PUBLISH
   → Set exam status = "production"
   → Items available to students via API
```

---

## Known Limitations

| Limitation | Impact | Workaround |
|-----------|--------|------------|
| Claude context window | Can't generate 200 Qs in single call | Split into Listening + Reading calls |
| Audio is text-only | Skill produces scripts, not actual audio | Pipe to TTS provider |
| Images are descriptions | Skill describes photos, doesn't create them | Pipe to image gen |
| No real scoring curve | Estimated scores, not ETS-calibrated | Build your own score mapping table |
| Batch dedup is stateless | Claude doesn't remember previous exams | Pass content registry in prompt |
| Teacher review required | AI can generate edge-case ambiguity | Always QA before production |

---

## Roadmap

### v1.0 — TOEIC L&R (this release)
- [x] 7 part-specific generation specs
- [x] AudioScript pipeline (Parts 1-4)
- [x] Feedback system (Parts 1-7, 3 modes)
- [x] Topic bank (15 domains, 120+ scenarios)
- [x] Anti-hallucination (7 categories)
- [x] JSON output schemas
- [x] Support for 100 unique exams

### v1.1 — Production Tooling
- [ ] Python CLI for batch generation
- [ ] JSON schema validator (automated)
- [ ] Integration tests against Claude API
- [ ] Content registry dashboard
- [ ] Auto-retry on validation failure

### v2.0 — TOEIC Speaking & Writing
- [ ] Speaking Parts S1-S6 (11 tasks)
- [ ] Writing Parts W1-W3 (8 tasks)
- [ ] AI Speaking examiner agent
- [ ] Writing scoring rubrics
- [ ] Voice recording pipeline

### v3.0 — Adaptive Intelligence
- [ ] Adaptive difficulty (based on student performance)
- [ ] Spaced repetition for weak skill areas
- [ ] Cross-exam progress tracking
- [ ] Predictive score estimation
- [ ] Personalized study path generation

---

*ProficientHub — TOEIC L&R Exam Generator v1.0*
*February 2026*
