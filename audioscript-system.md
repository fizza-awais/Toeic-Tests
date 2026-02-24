# AudioScript System — TOEIC Listening Audio Pipeline

## Purpose
This file defines the complete audio production system for TOEIC Listening Parts 1-4. Every listening item requires audio content. This system specifies how to generate audio scripts, direction metadata, TTS parameters, and quality controls to produce exam-authentic audio.

## Architecture Overview

```
Content Generation (this skill)
        ↓
┌─────────────────────────────┐
│  AUDIO SCRIPT LAYER         │
│  ├── Script text            │
│  ├── Speaker metadata       │
│  ├── Timing/pacing marks    │
│  └── Pronunciation notes    │
└────────────┬────────────────┘
             ↓
┌─────────────────────────────┐
│  AUDIO DIRECTION LAYER      │
│  ├── Voice selection        │
│  ├── Accent assignment      │
│  ├── Emotion/tone tags      │
│  └── Sound effects/ambience │
└────────────┬────────────────┘
             ↓
┌─────────────────────────────┐
│  TTS / RECORDING LAYER      │
│  ├── AI TTS (ElevenLabs,    │
│  │   OpenAI, Google, Azure) │
│  ├── Human recording        │
│  │   (premium tier)         │
│  └── Hybrid (AI + review)   │
└────────────┬────────────────┘
             ↓
┌─────────────────────────────┐
│  POST-PROCESSING LAYER      │
│  ├── Silence insertion      │
│  ├── Audio normalization    │
│  ├── Format conversion      │
│  └── Quality validation     │
└─────────────────────────────┘
```

---

## 1. SCRIPT TEXT SPECIFICATIONS

### Part 1: Photographs (6 items)

**What gets spoken:**
- Directions (once at start of Part 1)
- 4 statement options (A-D) per photograph — spoken only, not printed

**Script format:**
```json
{
  "part": 1,
  "item": 1,
  "directions": false,
  "audio_segments": [
    {
      "segment_id": "P1_Q1_intro",
      "type": "narrator",
      "text": "Number one. Look at the picture marked number one in your test book.",
      "voice": "narrator",
      "pause_after_ms": 2000
    },
    {
      "segment_id": "P1_Q1_A",
      "type": "option",
      "label": "A",
      "text": "A woman is arranging flowers on a table.",
      "voice": "speaker_1",
      "pause_after_ms": 5000
    },
    {
      "segment_id": "P1_Q1_B",
      "type": "option",
      "label": "B",
      "text": "A woman is watering plants in a garden.",
      "voice": "speaker_1",
      "pause_after_ms": 5000
    },
    {
      "segment_id": "P1_Q1_C",
      "type": "option",
      "label": "C",
      "text": "A woman is setting dishes on a counter.",
      "voice": "speaker_1",
      "pause_after_ms": 5000
    },
    {
      "segment_id": "P1_Q1_D",
      "type": "option",
      "label": "D",
      "text": "A woman is hanging paintings on a wall.",
      "voice": "speaker_1",
      "pause_after_ms": 8000
    }
  ]
}
```

### Part 2: Question-Response (25 items)

**What gets spoken:**
- The question/statement
- 3 response options (A-C) — different voice from the question

**Script format:**
```json
{
  "part": 2,
  "item": 8,
  "audio_segments": [
    {
      "segment_id": "P2_Q8_intro",
      "type": "narrator",
      "text": "Number eight.",
      "voice": "narrator",
      "pause_after_ms": 500
    },
    {
      "segment_id": "P2_Q8_question",
      "type": "question",
      "text": "When does the new policy take effect?",
      "voice": "speaker_1",
      "speaker_gender": "male",
      "pause_after_ms": 1500
    },
    {
      "segment_id": "P2_Q8_A",
      "type": "option",
      "label": "A",
      "text": "Starting next Monday.",
      "voice": "speaker_2",
      "speaker_gender": "female",
      "pause_after_ms": 5000
    },
    {
      "segment_id": "P2_Q8_B",
      "type": "option",
      "label": "B",
      "text": "I think it's very effective.",
      "voice": "speaker_2",
      "speaker_gender": "female",
      "pause_after_ms": 5000
    },
    {
      "segment_id": "P2_Q8_C",
      "type": "option",
      "label": "C",
      "text": "The human resources department.",
      "voice": "speaker_2",
      "speaker_gender": "female",
      "pause_after_ms": 8000
    }
  ]
}
```

### Part 3: Conversations (13 conversations)

**What gets spoken:**
- Full conversation between 2-3 speakers
- Then 3 questions (also spoken by narrator)

**Script format:**
```json
{
  "part": 3,
  "conversation_number": 5,
  "audio_segments": [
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
      "voice": "speaker_male_1",
      "text": "Hi, I'm calling about the conference room reservation for Thursday.",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn2",
      "type": "dialogue",
      "speaker": "F",
      "voice": "speaker_female_1",
      "text": "Of course. Which room did you need?",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn3",
      "type": "dialogue",
      "speaker": "M",
      "voice": "speaker_male_1",
      "text": "The large one on the fifth floor, if it's available.",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn4",
      "type": "dialogue",
      "speaker": "F",
      "voice": "speaker_female_1",
      "text": "Let me check... It looks like it's booked in the morning, but free after two P.M.",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn5",
      "type": "dialogue",
      "speaker": "M",
      "voice": "speaker_male_1",
      "text": "That works perfectly. We only need it for a couple of hours.",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn6",
      "type": "dialogue",
      "speaker": "F",
      "voice": "speaker_female_1",
      "text": "Great. I'll reserve it from two to four. Shall I set up the projector as well?",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn7",
      "type": "dialogue",
      "speaker": "M",
      "voice": "speaker_male_1",
      "text": "Yes, please. And could you arrange for some refreshments?",
      "pause_after_ms": 300
    },
    {
      "segment_id": "P3_C5_turn8",
      "type": "dialogue",
      "speaker": "F",
      "voice": "speaker_female_1",
      "text": "Sure, I'll take care of that.",
      "pause_after_ms": 2000
    },
    {
      "segment_id": "P3_C5_Q41",
      "type": "question_read",
      "text": "Number forty-one. Why is the man calling?",
      "voice": "narrator",
      "pause_after_ms": 8000
    },
    {
      "segment_id": "P3_C5_Q42",
      "type": "question_read",
      "text": "Number forty-two. When will the speakers use the room?",
      "voice": "narrator",
      "pause_after_ms": 8000
    },
    {
      "segment_id": "P3_C5_Q43",
      "type": "question_read",
      "text": "Number forty-three. What does the woman offer to do?",
      "voice": "narrator",
      "pause_after_ms": 8000
    }
  ]
}
```

### Part 4: Talks (10 talks)

**What gets spoken:**
- Full monologue by single speaker
- Then 3 questions by narrator

**Script format:**
Same as Part 3 but with single speaker + narrator for questions. Introduction line changes to: "Questions X through Y refer to the following [talk type]."

Talk type labels (used in intro):
- "announcement" / "telephone message" / "voicemail" / "excerpt from a meeting" / "radio broadcast" / "advertisement" / "introduction" / "news report" / "recorded message" / "tour guide narration"

---

## 2. SPEAKER & VOICE SPECIFICATIONS

### Voice Roles

| Role | Usage | Characteristics |
|------|-------|----------------|
| **Narrator** | Part intros, question numbers, question reading | Neutral, clear, moderate pace, no accent variation |
| **Speaker Male 1** | Dialogue/options | Natural, workplace-appropriate |
| **Speaker Female 1** | Dialogue/options | Natural, workplace-appropriate |
| **Speaker Male 2** | 3-person conversations | Different timbre from Male 1 |
| **Speaker Female 2** | 3-person conversations | Different timbre from Female 1 |

### Accent Distribution (across full Listening section)

TOEIC uses a mix of 4 accent groups. Distribution per exam:

| Accent | % of Speakers | Parts |
|--------|--------------|-------|
| **American English** | 25% | All |
| **British English** | 25% | All |
| **Canadian English** | 25% | All |
| **Australian/NZ English** | 25% | All |

**Rules:**
- Within a single conversation (Part 3), speakers can have DIFFERENT accents (realistic international workplace)
- Part 2: Question asker and responders should have different accents
- Narrator is always neutral American English
- Accent tags must be included in every audio segment for TTS voice selection

### Accent Tag Format
```json
"voice_config": {
  "accent": "british",
  "gender": "female",
  "age_range": "30-45",
  "speaking_style": "professional",
  "speed": "normal"
}
```

---

## 3. TIMING & PACING SPECIFICATIONS

### Standard TOEIC Pauses

| Event | Pause Duration | Notes |
|-------|---------------|-------|
| After part directions | 3000ms | Gives time to read directions |
| After "Number X" | 500ms | Brief pause before content |
| Between dialogue turns | 200-500ms | Natural conversation flow |
| After last option (Part 1) | 5000ms → 8000ms on last | Time to mark answer |
| After last option (Part 2) | 5000ms → 8000ms on last | Time to mark answer |
| Between question reading and next question (Part 3/4) | 8000ms | Time to read + answer |
| After entire conversation/talk before Q1 | 2000ms | Transition to questions |
| Between conversations/talks | 2000ms | Mental reset |

### Speaking Speed

| Context | Words Per Minute | Equivalent |
|---------|-----------------|------------|
| Narrator | 140-150 wpm | Clear, measured |
| Normal dialogue | 150-170 wpm | Natural conversational |
| Fast dialogue (hard items) | 170-190 wpm | Brisk but understandable |
| Announcements | 130-150 wpm | Clear, public-address style |
| Phone messages | 150-170 wpm | Natural phone pace |

---

## 4. PRONUNCIATION & SPEECH NOTES

### Notation System for Scripts

Use inline tags for special pronunciation guidance:

| Tag | Meaning | Example |
|-----|---------|---------|
| `{stress:WORD}` | Emphasize this word | "I said {stress:Tuesday}, not Thursday." |
| `{reduce:WORD}` | Natural reduction | "{reduce:going to} → gonna" |
| `{spell:WORD}` | Spell out letters | "It's model {spell:X T 200}." |
| `{number:FORMAT}` | How to read numbers | "{number:phone} 555-0134" → "five five five, zero one three four" |
| `{pause:ms}` | Inline pause | "Well... {pause:500} I'm not sure about that." |
| `{tone:TYPE}` | Emotional tone | "{tone:hesitant} I think it might be delayed." |

### Number Reading Rules
- Phone numbers: read digit by digit ("five five five, zero one three four")
- Years: "two thousand twenty-six" or "twenty twenty-six" (either acceptable)
- Currency: "one hundred fifty dollars" (not "one five zero dollars")
- Percentages: "thirty percent" (not "thirty per cent")
- Times: "two thirty P.M." or "half past two" (British variant)
- Addresses: "one twenty-three Main Street" (not "one two three")

### Elision & Natural Speech (Part 2/3 only)
Include natural speech patterns in dialogue:
- "going to" → "gonna" (casual contexts)
- "want to" → "wanna" (casual)
- "I would have" → "I would've" (contractions always OK)
- "Do you" → "D'you" (fast speech, hard items only)
- Sentence fragments: "Down the hall." / "Not until Friday." / "Could you?"

---

## 5. TTS INTEGRATION SPECIFICATIONS

### Supported TTS Providers

| Provider | Quality | Cost | Best For |
|----------|---------|------|----------|
| **ElevenLabs** | Premium | High | Final production, accent variety |
| **OpenAI TTS** | High | Medium | Draft generation, good accents |
| **Google Cloud TTS** | Good | Low | Bulk generation, testing |
| **Azure Neural TTS** | High | Medium | Good accent range, SSML support |

### SSML Output (for TTS engines that support it)

Generate SSML alongside plain text for TTS engines:

```xml
<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="en-US">
  <voice name="en-US-JennyNeural">
    <prosody rate="medium" pitch="medium">
      Questions forty-one through forty-three refer to the following conversation.
    </prosody>
  </voice>
  <break time="1500ms"/>
  <voice name="en-US-GuyNeural">
    <prosody rate="medium">
      Hi, I'm calling about the conference room reservation for Thursday.
    </prosody>
  </voice>
  <break time="300ms"/>
  <voice name="en-GB-SoniaNeural">
    <prosody rate="medium">
      Of course. Which room did you need?
    </prosody>
  </voice>
</speak>
```

### Audio Output Requirements

| Parameter | Value |
|-----------|-------|
| Format | MP3 (distribution) + WAV (master) |
| Sample rate | 44100 Hz |
| Bit depth | 16-bit (WAV) / 192kbps (MP3) |
| Channels | Mono (single speaker) |
| Normalization | -16 LUFS (broadcast standard) |
| Silence at start | 500ms |
| Silence at end | 1000ms |

---

## 6. FULL EXAM AUDIO ASSEMBLY

### Track Structure

A complete TOEIC Listening section audio file is assembled in this order:

```
1. [GENERAL_DIRECTIONS]     ~60 seconds
2. [PART_1_DIRECTIONS]      ~30 seconds
3. [Part 1: 6 items]        ~5 minutes
4. [PART_2_DIRECTIONS]      ~25 seconds  
5. [Part 2: 25 items]       ~10 minutes
6. [PART_3_DIRECTIONS]      ~25 seconds
7. [Part 3: 13 conversations] ~17 minutes
8. [PART_4_DIRECTIONS]      ~25 seconds
9. [Part 4: 10 talks]       ~13 minutes
10. [END_OF_LISTENING]       ~5 seconds
─────────────────────────────
TOTAL:                       ~45 minutes
```

### Individual Track Files (for Practice Mode)

For practice mode, also generate individual track files:
- `part1_q01.mp3` through `part1_q06.mp3`
- `part2_q07.mp3` through `part2_q31.mp3`
- `part3_conv01.mp3` through `part3_conv13.mp3` (each includes conversation + 3 questions)
- `part4_talk01.mp3` through `part4_talk10.mp3` (each includes talk + 3 questions)

### Naming Convention
```
TOEIC-LR-{exam_id}_P{part}_Q{question_range}.mp3
Example: TOEIC-LR-042_P3_Q41-43.mp3
```

---

## 7. AUDIO QUALITY VALIDATION

### Automated Checks
```
□ Total Listening audio length: 43-47 minutes (±2 min tolerance)
□ No silence gaps longer than 10 seconds (except between parts)
□ No audio clipping (peak < -1 dB)
□ Consistent volume across all speakers (±3 dB)
□ All segments present (no missing questions)
□ Correct sequence order verified
□ Accent distribution verified (25% each)
□ Gender distribution balanced
□ Speed within acceptable range per segment type
```

### Human Review Flags
Flag for human review if:
- TTS pronunciation sounds unnatural on a specific word
- Accent rendering is unconvincing
- Timing feels rushed or too slow
- Ambiguity in spoken content (homophone confusion)
