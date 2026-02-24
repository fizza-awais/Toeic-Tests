# Part 2: Question-Response

## Official Specification
- **Questions:** 25 per exam (FIXED)
- **Format:** One question/statement spoken, followed by 3 possible responses (A-C). Pick the best response.
- **Audio:** Everything spoken ONCE. Nothing printed. Choices are A, B, C only (NOT D).
- **Answer choices:** A, B, C (3 choices, not 4 — this is unique to Part 2)

## Generation Rules

### Question/Statement Types (distribute across 25 items)

| Type | Count | Examples |
|------|-------|----------|
| **WH-questions** | 8-10 | "Where is the meeting room?" / "When does the store close?" |
| **Yes/No questions** | 5-7 | "Is the report ready?" / "Did you call the client?" |
| **Choice questions (or)** | 3-4 | "Should we take the bus or walk?" |
| **Tag questions** | 2-3 | "You're coming to the party, aren't you?" |
| **Statements (requiring response)** | 3-4 | "I can't find my badge." / "The printer is out of paper." |
| **Requests/offers** | 2-3 | "Could you pass me that folder?" / "Would you like some coffee?" |

### WH-Question Distribution
- **Where:** 2-3 items
- **When:** 2-3 items
- **Who:** 1-2 items
- **What:** 2-3 items
- **Why:** 1-2 items
- **How:** 1-2 items (including "How long", "How many", "How much")

### Correct Response Rules
The correct answer must:
- **Directly and naturally answer** the question asked
- Sound like a **real workplace conversation**
- Not simply repeat words from the question
- Be an appropriate register (formal/informal matching the question)

**For WH-questions:** Answer the specific WH-element
- "Where is the copy room?" → "It's down the hall on the left." ✅
- "Where is the copy room?" → "Yes, it is." ❌ (answers wrong question type)

**For Yes/No questions:** Can answer yes/no OR give an indirect but valid response
- "Is the conference room available?" → "I think it's booked until 3." ✅ (indirect no)
- "Have you met the new manager?" → "Not yet, but I'm meeting her tomorrow." ✅

**For statements:** Response should acknowledge, offer help, or relate naturally
- "The elevator seems to be broken." → "Let's take the stairs then." ✅

### Distractor Response Rules (2 wrong answers)

| Strategy | Description | Example |
|----------|-------------|---------|
| **Wrong question type** | Answers a different WH or yes/no | Q: "Where..." → A: "At 3 o'clock" (when) |
| **Topic shift** | Related topic but doesn't answer | Q: "When is the deadline?" → "The project is going well." |
| **Repeated words trap** | Uses words from the question misleadingly | Q: "Where did you park the car?" → "I don't like parking garages." |
| **Plausible but off** | Sounds natural but doesn't fit | Q: "Who's organizing the event?" → "About 50 people are attending." |
| **Similar sound** | Phonetic confusion | Q: "Did you check the files?" → "I wrote the check yesterday." (files/check) |

**CRITICAL DISTRACTOR RULES:**
- At least 5 of 25 items should have a similar-sound/word distractor
- Neither wrong answer should be arguably correct — only ONE answer works
- Wrong answers must be grammatically correct English
- Wrong answers should be roughly the same length as the correct answer (3-10 words)

### Audio Script Format
```json
{
  "part": 2,
  "question_number": 8,
  "question_type": "wh_where",
  "audio_script": {
    "question": "Where can I find the financial reports?",
    "A": "They're in the filing cabinet near the entrance.",
    "B": "The finances are looking good this quarter.",
    "C": "I find them very useful, too."
  },
  "correct_answer": "A",
  "distractor_strategies": {
    "B": "topic_shift_repeated_word_financial",
    "C": "repeated_word_find"
  },
  "difficulty": "medium",
  "topic_tags": ["office", "documents", "directions"],
  "audio_direction": {
    "question_speaker": "male",
    "response_speakers": ["female", "male", "female"],
    "accent": "mixed_American_British",
    "pace": "natural",
    "pause_after_question": "3_seconds",
    "pause_between_responses": "5_seconds"
  }
}
```

### Difficulty Calibration
- **Easy (30%):** Direct WH-questions with obvious answer, clearly wrong distractors
- **Medium (50%):** Indirect responses, one near-miss distractor, or statements requiring inference
- **Hard (20%):** Indirect answers to yes/no, phonetic traps, subtle topic shifts, tag questions with unexpected responses

### Anti-Hallucination Checks for Part 2
1. ✅ Question is a natural workplace English utterance
2. ✅ Correct answer directly and appropriately responds to the question
3. ✅ Neither distractor could reasonably answer the question
4. ✅ No distractor is ambiguously correct
5. ✅ Question type is correctly tagged (WH/YesNo/Choice/Tag/Statement/Request)
6. ✅ Response lengths are balanced (no answer stands out by length alone)
7. ✅ Only 3 answer choices (A, B, C) — NOT 4
