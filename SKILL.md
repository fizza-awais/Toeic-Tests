---
name: toeic-lr-exam-generator
description: |
  Premium TOEIC Listening & Reading exam content generator for ProficientHub. Generates exam-accurate practice items and full mock tests (Parts 1-7) with topic bank control, anti-hallucination validation, and controlled repetition. Use this skill whenever generating TOEIC L&R content: practice questions, mock exams, question banks, or batch content generation. Also trigger for TOEIC content review, quality checks, or exam structure validation. Covers all 7 parts of the TOEIC Listening & Reading test with exact ETS-compliant structure.
---

# TOEIC Listening & Reading Exam Generator

## Overview

This skill generates premium-quality TOEIC Listening & Reading exam content for ProficientHub's B2B platform. It supports generating up to 100 complete mock exams (20,000 unique questions) with controlled topic distribution, zero hallucination, and exam-authentic structure.

**Target exam:** TOEIC Listening & Reading (the most widely taken TOEIC — ~7M candidates/year)
**NOT covered here:** TOEIC Speaking & Writing (separate skill needed later)

## TOEIC L&R Official Structure (IMMUTABLE)

```
TOEIC Listening & Reading Test
├── Total: 200 multiple-choice questions, 2 hours
│
├── LISTENING SECTION (≈45 min, 100 questions)
│   ├── Part 1: Photographs          →   6 questions
│   ├── Part 2: Question-Response    →  25 questions
│   ├── Part 3: Conversations        →  39 questions (13 sets × 3 Qs)
│   └── Part 4: Talks                →  30 questions (10 sets × 3 Qs)
│
└── READING SECTION (75 min, 100 questions)
    ├── Part 5: Incomplete Sentences  →  30 questions
    ├── Part 6: Text Completion       →  16 questions (4 texts × 4 Qs)
    └── Part 7: Reading Comprehension →  54 questions
        ├── Single passages           →  29 questions (10 sets, 2-4 Qs each)
        └── Multiple passages         →  25 questions (5 sets of 2-3 passages, 5 Qs each)
```

**CRITICAL: These numbers are FIXED by ETS. Never deviate from this structure in a full mock test.**

## How to Use This Skill

### Step 1: Determine Generation Mode

When asked to generate TOEIC content, first determine the mode:

| Mode | Description | Instruction |
|------|-------------|-------------|
| `practice` | Individual part practice sets | Read the relevant part reference file |
| `mock_exam` | Full 200-question exam | Read ALL part reference files |
| `batch` | Multiple exams at once | Read all parts + topic-bank.md for distribution |
| `single_item` | One question for testing/demo | Read the relevant part reference file |

### Step 2: Read the Reference Files

Before generating ANY content, read the appropriate reference file(s):

- **Part 1 (Photographs):** `references/part1-photographs.md`
- **Part 2 (Question-Response):** `references/part2-question-response.md`
- **Part 3 (Conversations):** `references/part3-conversations.md`
- **Part 4 (Talks):** `references/part4-talks.md`
- **Part 5 (Incomplete Sentences):** `references/part5-incomplete-sentences.md`
- **Part 6 (Text Completion):** `references/part6-text-completion.md`
- **Part 7 (Reading Comprehension):** `references/part7-reading-comprehension.md`
- **Topic Bank & Distribution:** `references/topic-bank.md`
- **Anti-Hallucination & Quality Rules:** `references/anti-hallucination-rules.md`
- **AudioScript Pipeline (Parts 1-4):** `references/audioscript-system.md`
- **Feedback & Explanations (All Parts):** `references/feedback-system.md`

**ALWAYS read `anti-hallucination-rules.md` regardless of generation mode.**
**ALWAYS read `feedback-system.md` when generating items with explanations.**
**ALWAYS read `audioscript-system.md` when generating Listening content (Parts 1-4).**

### Step 3: Apply Topic Bank Controls

For batch generation (multiple exams), read `references/topic-bank.md` to ensure:
- No topic over-representation across exams
- Controlled repetition of structures (as in real TOEIC)
- Balanced difficulty distribution
- Workplace context variety

### Step 4: Generate with Validation

Every generated item must pass the validation checklist in `anti-hallucination-rules.md` before output.

## Output Format

All generated content should be output as structured JSON for direct database ingestion:

```json
{
  "exam_id": "TOEIC-LR-001",
  "exam_type": "TOEIC_LISTENING_READING",
  "generated_at": "2026-02-24T00:00:00Z",
  "sections": [
    {
      "section": "LISTENING",
      "time_minutes": 45,
      "total_questions": 100,
      "parts": [
        {
          "part_number": 1,
          "part_name": "Photographs",
          "question_count": 6,
          "items": [...]
        }
      ]
    },
    {
      "section": "READING",
      "time_minutes": 75,
      "total_questions": 100,
      "parts": [...]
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
    "topic_tags": [...],
    "generation_seed": "unique-seed-for-reproducibility"
  }
}
```

## Scaling to 100 Exams

To generate 100 unique exams:
- Each exam = 200 questions = 20,000 total questions needed
- Topic bank has 15 domains × 8-12 scenarios each = 120-180 base scenarios
- Each scenario supports 5-10 variations = 600-1,800 unique contexts
- Difficulty must follow: 30% easy, 50% medium, 20% hard (across each exam)
- Cross-exam deduplication: track used stems, passages, and distractors

### Batch Generation Protocol

1. Generate exams sequentially (Exam 001 → 100)
2. Maintain a running `used_content_registry` tracking:
   - Used passage topics and contexts
   - Used question stems (hashed)
   - Used distractor patterns
3. Each new exam draws from UNUSED topic-scenario combinations first
4. When recycling topics (inevitable after ~40 exams), change:
   - Character names and roles
   - Company/location names
   - Specific numbers and dates
   - Question angles (even if same passage topic)

## Quality Tiers

| Tier | Use Case | Validation Level |
|------|----------|-----------------|
| Draft | Internal testing | Basic structure check |
| Review | Teacher review queue | Full anti-hallucination check |
| Production | Student-facing | Full check + manual approval flag |

Always generate at "Review" tier minimum. Mark items needing teacher review.

## Audio Content Notes (Parts 1-4)

Since Parts 1-4 are listening items, the generator produces:
- **Audio scripts** (what would be spoken) — clearly marked as `[AUDIO_SCRIPT]`
- **Audio direction notes** (speaker gender, accent notes, pace) — marked as `[AUDIO_DIRECTION]`
- **Image descriptions** (for Part 1) — marked as `[IMAGE_DESCRIPTION]`

Actual audio/image generation is a separate pipeline step. The skill focuses on generating the textual content that will be converted to audio/images.

## AudioScript System

For every Listening item (Parts 1-4), the generator produces a complete audio blueprint:

- **Script segments** with speaker assignments, timing pauses, and sequence order
- **Voice configs** per speaker: gender, accent (American/British/Canadian/Australian), age range, style
- **SSML markup** for TTS engines (ElevenLabs, OpenAI, Azure, Google)
- **Pronunciation notes** with inline tags: `{stress:}`, `{reduce:}`, `{spell:}`, `{number:}`, `{pause:}`, `{tone:}`
- **Assembly order** for full exam track or individual practice tracks
- **Naming convention:** `TOEIC-LR-{exam_id}_P{part}_Q{range}.mp3`

Read `references/audioscript-system.md` for full specifications including timing tables, accent distribution rules (25% each of 4 accent groups), speed guidelines, and TTS provider integration.

## Feedback & Explanation System

Every generated item includes structured feedback for three delivery modes:

| Mode | When | What |
|------|------|------|
| **Instant** | Practice mode, after each answer | Full explanation + distractors + tip |
| **Post-exam** | Mock test, after submission | All explanations + analytics + study plan |
| **AI Coach** | Premium, conversational | Interactive Q&A about any item |

Each item's feedback includes:
- **Correct answer explanation** with evidence citation (quote from passage/script)
- **Distractor analysis** for EVERY wrong answer: why it's wrong + why it's tempting (trap type)
- **Skill tag** (grammar point, listening strategy, reading skill)
- **Actionable tip** specific to the question type
- **Difficulty context** for student self-assessment
- **Error pattern tracking** for aggregated study plan generation

Read `references/feedback-system.md` for full specifications including per-part feedback templates, AI Coach conversation scripts, analytics schema, and quality rules.
