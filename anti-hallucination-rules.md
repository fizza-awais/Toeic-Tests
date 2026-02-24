# Anti-Hallucination & Quality Control Rules

## Purpose
This file defines the validation rules that EVERY generated TOEIC item must pass before being accepted. These rules prevent the most common AI-generation failures: hallucinated facts, ambiguous answers, structural errors, and unrealistic content.

## RULE CATEGORIES

---

## 1. STRUCTURAL INTEGRITY (Non-Negotiable)

These rules are HARD CONSTRAINTS. Any violation = item rejected.

| Rule | Description | Applies to |
|------|-------------|-----------|
| S1 | Exact question count per part (6/25/39/30/30/16/54) | All parts |
| S2 | Part 2 has EXACTLY 3 choices (A-C), all others have 4 (A-D) | All parts |
| S3 | Part 3 = exactly 13 conversations × 3 questions | Part 3 |
| S4 | Part 4 = exactly 10 talks × 3 questions | Part 4 |
| S5 | Part 6 = exactly 4 texts × 4 blanks, each text has exactly 1 sentence-insertion blank | Part 6 |
| S6 | Part 7 single = 10 sets totaling 29 Qs | Part 7 |
| S7 | Part 7 double = 2 sets × 5 Qs = 10 Qs | Part 7 |
| S8 | Part 7 triple = 3 sets × 5 Qs = 15 Qs | Part 7 |
| S9 | Full exam total = exactly 200 questions | Full exam |
| S10 | Every question has exactly 1 correct answer marked | All |

---

## 2. ANSWER VALIDITY (Critical)

The #1 risk with AI-generated exams is ambiguous or multiply-correct answers.

### Rule A1: Single Correct Answer Test
For EVERY question, apply this test:
1. Read the question with answer A filled in. Is it correct? Mark YES/NO.
2. Repeat for B, C, (D if applicable).
3. EXACTLY ONE answer should be marked YES.
4. If 0 or 2+ are YES → **REJECT and regenerate.**

### Rule A2: Distractor Validity Test
For EVERY distractor (wrong answer):
1. Can a reasonable native English speaker argue this answer is also correct?
2. If YES → **REVISE the distractor** to make it clearly wrong, OR revise the question/passage.
3. The distractor must be wrong for a CLEAR, ARTICULABLE reason — not just "slightly less good."

### Rule A3: Answer Key Consistency
- For reading passages: re-read the passage with the answer key and verify each answer is explicitly supported.
- For listening scripts: re-read the conversation/talk script and verify each answer is derivable.
- For grammar items: verify the sentence is grammatically correct with the key and incorrect with each distractor.

### Rule A4: No Trick Questions
TOEIC is NOT a trick test. Questions should test English ability, not:
- General knowledge (e.g., "What is the capital of Peru?")
- Cultural knowledge specific to one country
- Math or logical reasoning beyond simple comprehension
- Specialized technical knowledge

---

## 3. CONTENT REALISM (Important)

### Rule C1: Workplace Authenticity
- All scenarios must reflect realistic international workplace situations
- No fantasy, fiction, or implausible business scenarios
- Emails should look like real emails (appropriate greetings, signatures, subject lines)
- Phone messages should sound like real phone messages
- Advertisements should look like real advertisements

### Rule C2: Factual Accuracy
- **No real company names** — use fictional but realistic names (Meridian Corp, Greenfield Hotels, Apex Solutions)
- **No real people** — all characters are fictional
- **No real addresses** — use plausible but fictional addresses
- **Numbers must be internally consistent** — if a sale is "30% off $200," any mention of the discounted price must be $140
- **Dates must be consistent** — if an event is "next Tuesday, March 5," March 5 doesn't need to actually be a Tuesday (TOEIC doesn't check calendars), but dates within a passage must be consistent

### Rule C3: No Copyrighted Content
- Never reproduce ETS sample questions, even paraphrased closely
- No excerpts from published TOEIC preparation books
- Original content only — inspired by TOEIC structure, not copied from TOEIC sources

### Rule C4: Cultural Sensitivity
- No stereotypes (gender, nationality, ethnicity, age, religion)
- International diversity in names and settings
- No politically sensitive content
- No references to alcohol, drugs, violence, or controversial topics
- Professional contexts only (no personal/romantic scenarios)

---

## 4. LINGUISTIC QUALITY (Important)

### Rule L1: Grammar Correctness
- All text (passages, conversations, questions, answer choices) must be grammatically correct English
- Exception: intentional errors in Part 5/6 distractors, which must be wrong by design
- Conversations may include natural contractions and fragments (realistic speech)

### Rule L2: Register Consistency
- Formal texts (emails to bosses, official notices) → formal register
- Casual conversations (colleagues, friends) → informal register
- Don't mix registers within the same text/conversation
- Questions are always in standard/formal English

### Rule L3: Answer Choice Parallelism
- All answer choices for a question should be:
  - Approximately the same length (±30% word count)
  - Same grammatical structure (all noun phrases, all sentences, all clauses)
  - Same level of specificity
- The correct answer should NOT stand out by being longer, more specific, or more detailed

### Rule L4: No "Always/Never" Trap
- Avoid answer choices with absolute language ("always", "never", "all", "none") unless the passage explicitly supports it
- These are test-taking tricks, not English comprehension tests

---

## 5. CONTROLLED REPETITION (TOEIC-Authentic)

Real TOEIC exams have deliberate repetition patterns. Our generator should mirror this:

### Within a Single Exam
- **Same grammar point CAN appear 2-3 times** in Part 5 (e.g., 2 word-form questions)
- **Same topic CAN appear across parts** (e.g., "travel" topic in Part 3 conversation AND Part 7 passage) — this is realistic
- **Same character name should NOT appear** across different parts/passages (unless they're in a multi-passage set)
- **Same distractor pattern should NOT appear** more than 3 times (e.g., "repeated word trap" max 3× in Part 2)

### Across Multiple Exams
- **Same passage topic** can reappear after 5+ exam gap with different details
- **Same question stem** should NEVER be reused verbatim
- **Same answer explanation** can be reused (grammar rules are grammar rules)
- **Similar-structure conversations** can reappear with different content every 3+ exams

---

## 6. VALIDATION CHECKLIST

Run this checklist for every generated item before accepting:

### Per-Item Checklist
```
□ Correct answer is unambiguously correct
□ All distractors are unambiguously wrong
□ Content is workplace-appropriate
□ No copyrighted or real-entity references
□ Grammar is correct (or intentionally incorrect for grammar items)
□ Difficulty is correctly tagged (easy/medium/hard)
□ Topic tags are accurate
□ No cultural bias or sensitivity issues
```

### Per-Exam Checklist
```
□ Exact question counts for all 7 parts
□ Total = 200 questions
□ Difficulty distribution: ~30% easy, ~50% medium, ~20% hard
□ Minimum 8 topic domains covered
□ No domain exceeds 25% of questions
□ Character names are diverse and non-repetitive
□ Part 3: 2-3 graphic conversations
□ Part 4: 2-3 graphic talks
□ Part 6: every text has 1 sentence-insertion blank
□ Part 7: 2-3 sentence-insertion questions
□ Part 7: correct multi-passage distribution (2 double + 3 triple)
```

### Cross-Exam Checklist (batch generation)
```
□ No identical question stems across exams
□ No passage reuse within 5-exam window
□ Topic distribution is balanced across batch
□ Name bank is rotating properly
□ Vocabulary tiers are distributed correctly
□ Content registry is updated after each exam
```

---

## 7. COMMON AI GENERATION FAILURES (Watch List)

These are the most frequent mistakes when AI generates TOEIC items:

| Failure | Example | Fix |
|---------|---------|-----|
| **Multiple correct answers** | Two answer choices both validly answer the question | Make distractors clearly wrong |
| **Correct answer too obvious** | Correct answer is 2× longer than distractors | Equalize answer lengths |
| **Impossible scenario** | "The company moved to Mars" | Check realism |
| **Internal contradiction** | Passage says "Monday" but question says "Tuesday" | Cross-check all facts |
| **Wrong question count** | Part 3 has 40 questions instead of 39 | Count before submitting |
| **Non-parallel choices** | A: noun, B: sentence, C: adjective, D: verb | Make all choices same type |
| **Cultural/gender bias** | All managers are male, all assistants are female | Rotate roles |
| **Hallucinated vocabulary** | Using a word that doesn't exist in English | Verify every word |
| **Circular reasoning** | Answer is "the meeting" and passage only says "the meeting" | Ensure answer is specific |
| **Over-complicated passages** | Passage has 5 characters and 10 dates | Keep TOEIC-level complexity |
