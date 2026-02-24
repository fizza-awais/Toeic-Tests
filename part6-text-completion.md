# Part 6: Text Completion

## Official Specification
- **Questions:** 16 per exam (FIXED) = 4 texts × 4 questions each
- **Format:** A short text (letter, email, memo, notice, advertisement) with 4 blanks. Each blank has 4 choices (A-D). One of the 4 blanks in each text requires inserting a COMPLETE SENTENCE.
- **Printed:** Full text with blanks + 4 choices per blank in the test book
- **Answer choices:** A, B, C, D

## Generation Rules

### Text Types (4 per exam, one of each or mix)

| Type | Description | Typical Length |
|------|-------------|---------------|
| **Email/Letter** | Business correspondence (inquiry, response, confirmation, complaint) | 100-150 words |
| **Memo/Notice** | Internal communication (policy update, event announcement, schedule change) | 80-120 words |
| **Advertisement** | Job posting, product/service ad, event promotion | 80-130 words |
| **Article/Report excerpt** | Newsletter, magazine article, quarterly summary | 100-150 words |

### Blank Types per Text (4 blanks each)

Each text MUST contain exactly these blank types:

| Blank Type | Count per text | What it Tests |
|------------|---------------|---------------|
| **Vocabulary/Word choice** | 1-2 | Right word for the context |
| **Grammar/Word form** | 1-2 | Correct tense, form, preposition, or connector |
| **Sentence insertion** | EXACTLY 1 | Which full sentence fits logically at this point |

**CRITICAL: Every text has exactly ONE sentence-insertion blank. This is a defining feature of Part 6.**

### Sentence Insertion Blank Rules
- The inserted sentence must:
  - Fit grammatically into the surrounding text
  - Maintain logical flow (cohesion with previous and next sentences)
  - Not introduce contradictory information
  - Be the same register/tone as the rest of the text
- Distractors should:
  - Be grammatically correct sentences
  - Be topically related to the text
  - Fail on LOGICAL COHESION — they break the flow or repeat info or contradict

### Text Construction Rules

1. **Realistic formatting:** Include appropriate headers (To/From/Subject for emails, "NOTICE" for memos, company names for ads)
2. **Coherent content:** Text must make complete sense with correct answers filled in
3. **Natural blank placement:** Blanks should be distributed throughout the text, not clustered
4. **No blank should be answerable without reading surrounding context** — each blank requires understanding at least 1-2 surrounding sentences

### Item Format
```json
{
  "part": 6,
  "text_number": 1,
  "text_type": "email",
  "text_with_blanks": "To: All Staff\nFrom: HR Department\nSubject: Updated Parking Policy\n\nDear colleagues,\n\nWe are writing to inform you of changes to our parking policy that will take _______(131) on March 1st. Due to the ongoing construction of the new office wing, the number of available parking spaces will be _______(132) reduced.\n\nStarting next month, employees who wish to use the parking garage must register their vehicles through the online portal. _______(133) Please note that priority will be given to employees who carpool.\n\nWe understand this may cause some _______(134), and we appreciate your patience during the construction period.\n\nBest regards,\nHR Department",
  "questions": [
    {
      "question_number": 131,
      "blank_type": "vocabulary",
      "choices": {
        "A": "effect",
        "B": "effort",
        "C": "offer",
        "D": "affect"
      },
      "correct_answer": "A",
      "explanation": "The phrase 'take effect' means to become operational. 'Take effort/offer/affect' are not standard English collocations.",
      "difficulty": "medium"
    },
    {
      "question_number": 132,
      "blank_type": "grammar_word_form",
      "choices": {
        "A": "signify",
        "B": "significant",
        "C": "significantly",
        "D": "significance"
      },
      "correct_answer": "C",
      "explanation": "An adverb is needed to modify the verb 'reduced'. 'Significantly' (adverb) correctly modifies the past participle.",
      "difficulty": "easy"
    },
    {
      "question_number": 133,
      "blank_type": "sentence_insertion",
      "choices": {
        "A": "The construction project is expected to be completed by December.",
        "B": "Registration will be available starting February 15th.",
        "C": "Our company was founded over twenty years ago.",
        "D": "The parking garage has three levels."
      },
      "correct_answer": "B",
      "explanation": "This sentence logically follows the statement about registering vehicles through the portal by providing the specific start date for registration. A is about construction (off-topic at this point). C is completely unrelated. D is irrelevant detail.",
      "difficulty": "medium"
    },
    {
      "question_number": 134,
      "blank_type": "vocabulary",
      "choices": {
        "A": "inconvenience",
        "B": "incidence",
        "C": "independence",
        "D": "intelligence"
      },
      "correct_answer": "A",
      "explanation": "'Inconvenience' fits the context of apologizing for difficulty caused by parking changes. The expression 'cause some inconvenience' is a standard business phrase.",
      "difficulty": "easy"
    }
  ],
  "topic_tags": ["workplace_policy", "parking", "email_communication"],
  "complete_text_with_answers": "[Full text with blanks filled in for verification]"
}
```

### Difficulty Calibration
- **Easy texts (1):** Simple email/memo, common vocabulary, clear grammar, obvious sentence insertion
- **Medium texts (2):** Business correspondence, moderate vocabulary, 1-2 tricky blanks
- **Hard texts (1):** Formal report/article, advanced collocations, subtle sentence insertion

### Anti-Hallucination Checks for Part 6
1. ✅ Exactly 4 texts with exactly 4 blanks each = 16 questions total
2. ✅ Each text has EXACTLY ONE sentence-insertion blank
3. ✅ Text reads naturally and coherently with all correct answers filled in
4. ✅ Text does NOT read correctly with any distractor in place
5. ✅ Text type (email, memo, ad, article) has appropriate formatting
6. ✅ Blanks are distributed throughout the text, not clustered
7. ✅ No blank can be answered without reading context
8. ✅ All sentence-insertion distractors are grammatically correct sentences (they fail on logic, not grammar)
9. ✅ Text length is 80-150 words (excluding blanks)
10. ✅ Content is workplace-appropriate and realistic
