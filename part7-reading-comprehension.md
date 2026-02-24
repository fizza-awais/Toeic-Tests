# Part 7: Reading Comprehension

## Official Specification
- **Questions:** 54 per exam (FIXED)
  - **Single passages:** 29 questions across 10 sets (2-4 questions each)
  - **Multiple passages (Double/Triple):** 25 questions across 5 sets (5 questions each)
    - 2 double-passage sets (2 related texts, 5 Qs each = 10 Qs)
    - 3 triple-passage sets (3 related texts, 5 Qs each = 15 Qs)
- **Format:** Read one or more related texts, then answer questions. Everything is printed.
- **Special question type:** "Sentence insertion" — choose where in the text a given sentence best fits. Appears 2-3 times across Part 7.
- **Answer choices:** A, B, C, D

## Generation Rules

### Single Passage Types (10 passages, 29 questions)

| Passage Type | Suggested Count | Questions per Set |
|-------------|----------------|-------------------|
| **Email/Letter** | 2-3 | 2-4 |
| **Text message chain** | 1 | 2-3 |
| **Advertisement/Flyer** | 1-2 | 2-3 |
| **Article/Review** | 1-2 | 3-4 |
| **Notice/Memo** | 1-2 | 2-3 |
| **Form/Table/Schedule** | 1 | 2-3 |
| **Web page/Online review** | 1 | 2-4 |

**Question distribution for single passages:** Mix of 2-question sets (shorter texts), 3-question sets (medium), and 4-question sets (longer). Total must = 29.

Example distribution: 2+2+3+3+3+3+3+3+4+3 = 29 ✅

### Multiple Passage Types

**Double passages (2 sets × 5 questions = 10 questions):**
- Set of 2 related texts (e.g., email + reply, ad + review, notice + email response)
- At least 1 question requires cross-referencing BOTH texts

**Triple passages (3 sets × 5 questions = 15 questions):**
- Set of 3 related texts (e.g., email chain, ad + application + reply, notice + schedule + email)
- At least 2 questions require cross-referencing multiple texts

### Passage Content Domains
- Business correspondence (orders, inquiries, confirmations, complaints)
- Company announcements (mergers, events, policy changes, new hires)
- Product/service descriptions and reviews
- Job postings and applications
- Travel and hospitality (hotel, restaurant, airline)
- News articles about business/technology
- Instructions and procedures
- Online forums and customer reviews

### Question Types for Part 7

| Type | Description | Frequency |
|------|-------------|-----------|
| **Main purpose** | "What is the purpose of this email?" | 5-8 per exam |
| **Specific detail** | "According to the notice, when does the event start?" | 12-15 per exam |
| **Inference** | "What is suggested about the company?" | 8-10 per exam |
| **Vocabulary in context** | "The word 'engaged' in paragraph 2 is closest in meaning to..." | 3-5 per exam |
| **Sentence insertion** | "In which of the positions marked [1]-[4] does the following sentence best belong?" | 2-3 per exam |
| **Cross-text reference** | "What can be inferred from both texts?" (multi-passage only) | 5-8 per exam |
| **NOT/EXCEPT** | "What is NOT mentioned as a benefit?" | 2-4 per exam |
| **Speaker/writer intent** | "Why does the writer say, '...'?" | 2-4 per exam |

### Passage Construction Rules

**Single passages:**
- Length: 100-250 words per passage
- Must contain enough information to support all questions
- Include specific details (dates, numbers, names, locations)
- Format appropriately (headers, signatures, bullet points where natural)

**Double passages:**
- Each text: 80-180 words
- Must have a CLEAR relationship (response to, follow-up, related content)
- Some information only in Text 1, some only in Text 2, some overlapping
- At least 1 question requires both texts

**Triple passages:**
- Each text: 60-150 words
- Three texts form a coherent narrative/chain
- Questions should test understanding of individual texts AND relationships between them
- At least 2 questions require cross-referencing

### Sentence Insertion Format
```
[Text with marked positions]

"...first paragraph of text. —[1]— Second sentence continues. Third sentence. —[2]— Fourth sentence.

Next paragraph starts here. —[3]— More content follows. Final sentence. —[4]—"

Question: "In which of the positions marked [1], [2], [3], and [4] does the following sentence best belong?"

"[Sentence to insert]"

(A) [1]
(B) [2]
(C) [3]
(D) [4]
```

### Item Format (Single Passage)
```json
{
  "part": 7,
  "passage_set_number": 1,
  "passage_type": "single",
  "text_type": "email",
  "passage": "From: David Chen <d.chen@meridiantech.com>\nTo: All Department Heads\nSubject: Q3 Budget Review Meeting\nDate: September 5\n\nDear colleagues,\n\nI would like to remind you that our quarterly budget review meeting is scheduled for September 12 at 2:00 P.M. in Conference Room A. Each department head is expected to prepare a brief presentation summarizing their Q3 expenditures and any projected adjustments for Q4.\n\nPlease submit your presentation slides to my assistant, Laura Martinez, by September 10 so that she can compile them into a single file for the meeting.\n\nAdditionally, if you have any requests for additional budget allocation, please include a written justification document. We will have limited time for discussion, so concise submissions are appreciated.\n\nThank you for your cooperation.\n\nBest regards,\nDavid Chen\nChief Financial Officer",
  "questions": [
    {
      "question_number": 147,
      "question_text": "What is the purpose of the email?",
      "question_type": "main_purpose",
      "choices": {
        "A": "To announce a new department head",
        "B": "To remind staff about an upcoming meeting",
        "C": "To request a budget increase",
        "D": "To share quarterly financial results"
      },
      "correct_answer": "B",
      "difficulty": "easy"
    },
    {
      "question_number": 148,
      "question_text": "What are department heads asked to do by September 10?",
      "question_type": "specific_detail",
      "choices": {
        "A": "Submit a budget request",
        "B": "Attend a training session",
        "C": "Send their presentation slides",
        "D": "Complete a quarterly report"
      },
      "correct_answer": "C",
      "difficulty": "easy"
    },
    {
      "question_number": 149,
      "question_text": "Who is Laura Martinez?",
      "question_type": "inference",
      "choices": {
        "A": "A department head",
        "B": "The CEO of the company",
        "C": "Mr. Chen's assistant",
        "D": "A new employee"
      },
      "correct_answer": "C",
      "difficulty": "easy"
    }
  ],
  "topic_tags": ["finance", "meetings", "corporate_communication"]
}
```

### Item Format (Multiple Passages)
```json
{
  "part": 7,
  "passage_set_number": 12,
  "passage_type": "double",
  "passages": [
    {
      "text_type": "job_advertisement",
      "text": "[Full job ad text]",
      "label": "Text 1"
    },
    {
      "text_type": "cover_letter",
      "text": "[Full cover letter responding to the ad]",
      "label": "Text 2"
    }
  ],
  "questions": [
    {
      "question_number": 181,
      "question_text": "What position is being advertised?",
      "source": "text_1_only",
      "question_type": "specific_detail"
    },
    {
      "question_number": 182,
      "question_text": "What does the applicant emphasize as relevant experience?",
      "source": "text_2_only",
      "question_type": "specific_detail"
    },
    {
      "question_number": 183,
      "question_text": "What requirement in Text 1 does the applicant address in Text 2?",
      "source": "cross_reference",
      "question_type": "cross_text_reference"
    }
  ]
}
```

### Difficulty Calibration
- **Easy passages (3-4 single):** Short texts, explicit info, direct questions
- **Medium passages (4-5 single + 1-2 multi):** Moderate length, some inference, vocabulary-in-context
- **Hard passages (1-2 single + 2-3 multi):** Long texts, multiple cross-references, sentence insertion, NOT/EXCEPT

### Anti-Hallucination Checks for Part 7
1. ✅ Total = 54 questions (29 single + 25 multiple)
2. ✅ Single passages = 10 sets totaling 29 questions
3. ✅ Double passages = 2 sets × 5 questions = 10
4. ✅ Triple passages = 3 sets × 5 questions = 15
5. ✅ Every answer is supported by explicit text in the passage(s)
6. ✅ For cross-reference questions, answer requires information from multiple texts
7. ✅ Sentence insertion positions are logically distinct (not arbitrary)
8. ✅ Vocabulary-in-context words have multiple meanings, and the tested meaning is the PASSAGE meaning
9. ✅ NOT/EXCEPT questions: 3 choices ARE mentioned, 1 is NOT
10. ✅ No passage contains anachronistic or culturally insensitive content
11. ✅ All texts are realistic workplace documents with appropriate formatting
12. ✅ Multi-passage sets have a clear, logical relationship between texts
