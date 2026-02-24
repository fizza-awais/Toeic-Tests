
# Part 5: Incomplete Sentences

## Official Specification
- **Questions:** 30 per exam (FIXED)
- **Format:** A sentence with ONE blank. Select the best word/phrase from 4 choices (A-D) to complete the sentence.
- **Printed:** Sentence + 4 choices in the test book
- **Time pressure:** Part of the 75-minute Reading section. Test takers should spend ~30 seconds per item.

## Generation Rules

### Grammar/Vocabulary Categories (distribute across 30 items)

| Category | Count | What it Tests |
|----------|-------|--------------|
| **Vocabulary (word choice)** | 8-10 | Choosing the right word for context |
| **Word form (parts of speech)** | 6-8 | noun/verb/adjective/adverb from same root |
| **Verb tense/form** | 4-5 | Present, past, future, perfect, passive, gerund, infinitive |
| **Prepositions** | 2-3 | Correct preposition for context |
| **Pronouns/determiners** | 2-3 | Relative pronouns, possessives, reflexives |
| **Conjunctions/connectors** | 2-3 | Although, despite, whereas, unless |
| **Subject-verb agreement** | 1-2 | Singular/plural matching |
| **Comparatives/superlatives** | 1-2 | More/most, -er/-est |

### Sentence Context Rules
- Every sentence must be about a **workplace or business context**
- Sentences should be 15-30 words long (one complete sentence, no fragments)
- The blank should be positioned naturally — not always at the beginning or end
- Context before and after the blank must be sufficient to determine the answer

### Choice Design Rules

**For vocabulary items:**
- 4 different words that could grammatically fit but only ONE makes semantic sense
- At least one choice should be a "close meaning" distractor

**For word form items:**
- 4 forms of the SAME root word (e.g., "develop", "development", "developing", "developed")
- Only ONE form is grammatically correct in the sentence

**For grammar items:**
- 4 grammatically different options where only ONE creates a correct sentence
- Distractors should represent common learner errors

### Item Format
```json
{
  "part": 5,
  "question_number": 101,
  "category": "word_form",
  "sentence": "The company's new marketing strategy has been extremely ------- in attracting younger customers.",
  "blank_position": "after_adverb",
  "choices": {
    "A": "success",
    "B": "successful",
    "C": "successfully",
    "D": "succeed"
  },
  "correct_answer": "B",
  "explanation": "After the adverb 'extremely' and linking verb 'has been', an adjective is needed. 'Successful' (adjective) correctly completes 'has been extremely successful.' A (noun), C (adverb), D (verb) don't fit grammatically.",
  "grammar_point": "adjective_after_linking_verb",
  "difficulty": "easy",
  "topic_tags": ["marketing", "business_strategy"]
}
```

### Vocabulary Level Guidelines
- **TOEIC vocabulary range:** B1-C1 CEFR (intermediate to upper-intermediate)
- **Workplace domains:** Finance, HR, marketing, IT, manufacturing, retail, hospitality, travel
- **Avoid:** Highly technical jargon, slang, idioms that are too regional, archaic words
- **Include:** Common collocations (submit a report, place an order, meet a deadline)

### Difficulty Calibration
- **Easy (9 items):** Common words, clear grammar, short sentences, obvious answer
- **Medium (15 items):** Business vocabulary, moderate grammar complexity, 1-2 close distractors
- **Hard (6 items):** Advanced collocations, subtle grammar distinctions, all distractors plausible at first glance

### Anti-Hallucination Checks for Part 5
1. ✅ Sentence is grammatically correct when the right answer is inserted
2. ✅ Sentence is grammatically INCORRECT or semantically wrong with each distractor
3. ✅ Only ONE answer is unambiguously correct
4. ✅ All 4 choices are real English words (no invented words)
5. ✅ Sentence has a clear workplace context
6. ✅ Blank position is natural (not awkward or forced)
7. ✅ Explanation accurately describes why the answer is correct and why others aren't
8. ✅ Word form items use 4 forms of the same root word
9. ✅ No sentence requires specialized knowledge outside of general workplace English
10. ✅ Sentence length is 15-30 words
