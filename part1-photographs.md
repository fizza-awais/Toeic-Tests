# Part 1: Photographs

## Official Specification
- **Questions:** 6 per exam (FIXED)
- **Format:** Test taker sees a photograph. Four short audio statements (A-D) describe what could be in the photo. Only ONE correctly describes the photograph.
- **Audio:** Statements spoken ONCE, NOT printed in the test book
- **Answer choices:** A, B, C, D (all audio, not written)

## Generation Rules

### Photograph Description (what the image shows)
Generate a detailed `[IMAGE_DESCRIPTION]` that a designer/photographer can recreate. Each photo must depict a **workplace or daily-life scene** featuring:

**Photo Categories (distribute evenly across 6 questions):**
1. **Person performing an action** — someone working, reading, writing, carrying something
2. **Two+ people interacting** — meeting, shaking hands, discussing, serving
3. **Objects/scene without people** — office setup, street scene, equipment, vehicles
4. **Person with objects** — using a computer, holding papers, operating machinery
5. **Outdoor workplace scene** — construction, delivery, market, parking
6. **Indoor professional scene** — restaurant, store, hospital, office

### Correct Answer Statement
- Must accurately and completely describe what is visible in the image
- Uses present continuous tense primarily ("A man is typing on a computer")
- Must be unambiguous — only ONE statement can be correct
- Describes observable actions, positions, or states

### Distractor Statements (3 wrong answers)
Each wrong answer must use ONE of these distractor strategies:

| Strategy | Example (if photo shows man reading newspaper at desk) |
|----------|-------------------------------------------------------|
| **Wrong action** | "A man is writing a letter." |
| **Wrong object** | "A man is reading a book." |
| **Wrong location/position** | "A man is standing by the window." |
| **Plausible but unseen** | "A man is waiting for a meeting." (can't confirm from photo) |
| **Similar-sounding word** | "A man is leading a discussion." (reading vs leading) |
| **Partially correct** | "A man is sitting at a table." (it's a desk, not table — or vice versa) |

**RULES FOR DISTRACTORS:**
- Never use obviously absurd statements ("A man is swimming in the office")
- At least ONE distractor should be CLOSE to correct (near-miss) — this is what makes TOEIC challenging
- Phonetic distractors (similar sounds) should appear in 1-2 questions per exam
- All four statements must be grammatically correct
- All statements must be approximately the same length (5-12 words)

### Audio Script Format
```json
{
  "part": 1,
  "question_number": 1,
  "image_description": "[Detailed scene description for image generation]",
  "audio_script": {
    "A": "A woman is pouring coffee into a cup.",
    "B": "A woman is pointing at the screen.",
    "C": "A woman is putting on her jacket.",
    "D": "A woman is placing dishes on the table."
  },
  "correct_answer": "A",
  "distractor_strategies": {
    "B": "similar_sound_pour_point",
    "C": "wrong_action",
    "D": "wrong_object_and_location"
  },
  "difficulty": "medium",
  "topic_tags": ["office", "beverages", "daily_routine"],
  "audio_direction": {
    "speaker": "female",
    "accent": "American",
    "pace": "moderate",
    "pause_between_options": "5_seconds"
  }
}
```

### Difficulty Calibration
- **Easy (30%):** Clear single action, obvious distractors, no phonetic traps
- **Medium (50%):** Multiple elements in photo, 1 near-miss distractor, possible phonetic trap
- **Hard (20%):** Complex scene, 2 near-miss distractors, phonetic + semantic traps

### Anti-Hallucination Checks for Part 1
1. ✅ Image description must be physically possible and realistic
2. ✅ Correct answer must match image description EXACTLY
3. ✅ No distractor can also be correct for the described image
4. ✅ All statements use present continuous or present simple (appropriate for photo description)
5. ✅ No cultural stereotypes or bias in images or descriptions
6. ✅ No brand names or copyrighted content in images
7. ✅ Statements are 5-12 words each (TOEIC standard length)

### Common Workplace Scenes for Part 1
See `topic-bank.md` for the full topic matrix. Part 1 photos should draw from:
- Offices (desks, computers, meetings, filing)
- Restaurants/cafes (serving, ordering, cooking)
- Retail (shopping, displaying, stocking shelves)
- Transportation (airports, trains, loading, driving)
- Construction/outdoors (building, landscaping, repairing)
- Medical/professional (examining, presenting, consulting)
