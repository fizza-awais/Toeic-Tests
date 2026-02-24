# Feedback & Explanation System — TOEIC L&R

## Purpose
This file defines the feedback framework for every TOEIC L&R item. Every question generates structured, pedagogically sound feedback that helps students understand WHY the correct answer is correct and WHY each distractor is wrong. The system supports three feedback modes: Instant (practice), Post-exam (mock), and AI Coach (premium).

---

## 1. FEEDBACK ARCHITECTURE

```
Student answers a question
         ↓
┌─────────────────────────────────┐
│  FEEDBACK ENGINE                │
│                                 │
│  ├── Correctness verdict        │  → ✅ Correct / ❌ Incorrect
│  ├── Correct answer reveal      │  → "The answer is B"
│  ├── Explanation (WHY)          │  → Structured reasoning
│  ├── Distractor analysis        │  → Why each wrong answer is wrong
│  ├── Skill tag                  │  → Grammar point / listening skill tested
│  ├── Difficulty context         │  → "This was a hard item. 38% of test takers..."
│  ├── Learning tip               │  → Actionable study advice
│  └── Related practice link      │  → "Practice more Part 5 word form items"
│                                 │
└─────────────────────────────────┘
```

---

## 2. FEEDBACK MODES

### Mode 1: Instant Feedback (Practice Mode)
- Shown immediately after each answer
- Full explanation visible
- Student can review before moving on
- Includes "Try similar question" button

### Mode 2: Post-Exam Review (Mock Test Mode)
- NO feedback during the exam (simulates real test)
- Full review available after submission
- Organized by part, with filters: "Show incorrect only" / "Show all"
- Includes section-level and part-level analytics

### Mode 3: AI Coach (Premium Feature)
- Conversational AI explains the answer
- Student can ask follow-up questions ("Why is C wrong?" / "Can you give me another example?")
- Generates personalized study plans based on error patterns
- Adapts explanation depth to student's demonstrated level

---

## 3. EXPLANATION STRUCTURE BY PART

### Part 1: Photographs

```json
{
  "question_number": 3,
  "student_answer": "B",
  "correct_answer": "D",
  "is_correct": false,
  "feedback": {
    "correct_answer_explanation": {
      "text": "The correct answer is (D): 'A man is loading boxes onto a truck.' The photograph shows a man in a warehouse placing cardboard boxes into the back of a delivery truck. The key action is 'loading' — putting items INTO a vehicle.",
      "image_evidence": "The man's arms are extended toward the truck bed, and he is holding a box. The truck's rear door is open."
    },
    "distractor_analysis": {
      "A": {
        "text": "'A man is unloading boxes from a truck.' — This is the OPPOSITE action. 'Unloading' means taking OUT, but the man is putting boxes IN. This is a common trap: the scene involves boxes and a truck, but the direction of the action is reversed.",
        "trap_type": "opposite_action",
        "common_mistake": true
      },
      "B": {
        "text": "'A man is stacking boxes on a shelf.' — While there are boxes visible, the man is not placing them on a shelf — he's placing them in a truck. The word 'stacking' and 'shelf' don't match the image.",
        "trap_type": "wrong_location",
        "common_mistake": false
      },
      "C": {
        "text": "'A man is opening a box on the ground.' — The man is holding a closed box and moving it, not opening one. No box is being opened in the photograph.",
        "trap_type": "wrong_action",
        "common_mistake": false
      }
    },
    "skill_tested": "Visual matching — identifying the correct action and objects in a photograph",
    "tip": "For Part 1, focus on the MAIN ACTION in the photo. Watch out for answers that describe the right objects but the wrong action (like 'loading' vs 'unloading').",
    "difficulty_note": "This is a medium-difficulty item. The key challenge is distinguishing 'loading' from 'unloading' based on the visual direction of movement."
  }
}
```

### Part 2: Question-Response

```json
{
  "question_number": 15,
  "student_answer": "C",
  "correct_answer": "A",
  "is_correct": false,
  "feedback": {
    "question_analysis": {
      "question_text": "Where did you put the quarterly report?",
      "question_type": "WH-question (Where)",
      "what_it_asks_for": "This is a WHERE question, so the correct answer must indicate a LOCATION or PLACE."
    },
    "correct_answer_explanation": {
      "choice": "A",
      "text": "'It's on your desk.' — This directly answers WHERE by providing a specific location (on your desk). It's a natural, conversational response to a 'Where' question.",
      "response_type": "Direct location answer"
    },
    "distractor_analysis": {
      "B": {
        "text": "'The report was very thorough.' — This talks ABOUT the report (its quality) but doesn't answer WHERE it is. It uses the word 'report' from the question to seem relevant, but it's a topic shift.",
        "trap_type": "repeated_word_topic_shift",
        "why_tempting": "The word 'report' makes it sound related to the question."
      },
      "C": {
        "text": "'I'll finish it by Friday.' — This answers WHEN something will be done, not WHERE something is. It confuses a 'Where' question with a 'When' question.",
        "trap_type": "wrong_question_type_when_vs_where",
        "why_tempting": "It's a reasonable workplace statement, but it answers the wrong type of question."
      }
    },
    "skill_tested": "Question-type recognition — matching WH-word to appropriate response type",
    "tip": "Always identify the question word first (Who, What, Where, When, Why, How). The correct answer MUST match that question type. 'Where' → location. 'When' → time. 'Who' → person. Don't get distracted by answers that share vocabulary with the question.",
    "strategy": "Listen for the FIRST WORD of the question — it tells you what kind of answer to expect."
  }
}
```

### Part 3: Conversations

```json
{
  "question_number": 44,
  "student_answer": "A",
  "correct_answer": "C",
  "is_correct": false,
  "feedback": {
    "conversation_context": "Two colleagues discussing a project deadline extension",
    "correct_answer_explanation": {
      "choice": "C",
      "text": "'He will contact the client to request more time.' — In the conversation, the man says 'I'll give the client a call and see if we can push the deadline back a week.' This directly states his next action: calling the client to request an extension.",
      "evidence_quote": "Key line: 'I'll give the client a call and see if we can push the deadline back.'",
      "evidence_timestamp": "Turn 5 of the conversation"
    },
    "distractor_analysis": {
      "A": {
        "text": "'He will hire additional staff.' — While the woman mentions they're short-staffed, the man never says he will hire anyone. This detail is mentioned as a problem, not as a planned solution.",
        "trap_type": "mentioned_but_not_the_answer",
        "reasoning": "Being short-staffed is mentioned as context, but the man's actual ACTION is to call the client."
      },
      "B": {
        "text": "'He will cancel the project.' — Nothing in the conversation suggests cancellation. They're discussing extending the timeline, not stopping work.",
        "trap_type": "extreme_inference",
        "reasoning": "This goes far beyond what's stated. Asking for more time ≠ canceling."
      },
      "D": {
        "text": "'He will work overtime this weekend.' — The woman suggests this possibility, but the man doesn't agree to it. His stated plan is to call the client first.",
        "trap_type": "wrong_speaker_attribution",
        "reasoning": "This was the woman's suggestion, not the man's commitment."
      }
    },
    "skill_tested": "Specific detail — identifying a stated action/plan from a conversation",
    "tip": "For 'What will the speaker do next?' questions, listen for explicit commitments: 'I'll...', 'I'm going to...', 'Let me...'. Be careful not to confuse suggestions made by OTHER speakers with the actions of the person asked about.",
    "listening_strategy": "Pay attention to WHO says WHAT. Write the speaker initial (M/F) next to key information in your test book."
  }
}
```

### Part 4: Talks

```json
{
  "feedback": {
    "talk_context": {
      "talk_type": "Voicemail message",
      "setting": "Business — supplier communication",
      "purpose_summary": "A supplier calling to inform about a shipping delay and offer alternatives"
    },
    "correct_answer_explanation": {
      "choice": "B",
      "text": "'To inform the listener about a delivery delay.' — The speaker says 'I'm calling to let you know that your order will be delayed by approximately three days.' This is the main purpose of the call.",
      "evidence_quote": "Opening line: 'I'm calling to let you know that your order will be delayed.'"
    },
    "distractor_analysis": {
      "A": { "text": "'To request payment for an order.' — No payment is discussed.", "trap_type": "unrelated_business_topic" },
      "C": { "text": "'To cancel an existing order.' — The order is delayed, not canceled.", "trap_type": "related_but_wrong_action" },
      "D": { "text": "'To schedule a meeting with the listener.' — No meeting is proposed.", "trap_type": "unrelated_action" }
    },
    "skill_tested": "Main purpose identification in monologue",
    "tip": "For talks, the PURPOSE is usually stated in the first 2-3 sentences. Listen carefully to the opening: 'I'm calling to...', 'The purpose of this announcement is...', 'I'd like to inform you...'"
  }
}
```

### Part 5: Incomplete Sentences

```json
{
  "question_number": 105,
  "student_answer": "A",
  "correct_answer": "C",
  "is_correct": false,
  "feedback": {
    "sentence": "The marketing team ------- completed the campaign analysis before the deadline.",
    "grammar_category": "word_form",
    "correct_answer_explanation": {
      "choice": "C",
      "word": "successfully",
      "text": "'Successfully' is the correct answer because an ADVERB is needed here to modify the verb 'completed.' The structure is: Subject + adverb + verb + object. 'Successfully completed' = they completed it with success.",
      "grammar_rule": "Adverbs modify verbs. When a word appears between the subject and the main verb, it's typically an adverb.",
      "pattern": "[Subject] + [ADVERB] + [verb] + [object]"
    },
    "distractor_analysis": {
      "A": {
        "word": "success",
        "part_of_speech": "noun",
        "text": "'Success' is a NOUN. You cannot place a noun between a subject and verb to modify the verb. 'The team success completed...' is grammatically incorrect.",
        "error_type": "wrong_part_of_speech"
      },
      "B": {
        "word": "successful",
        "part_of_speech": "adjective",
        "text": "'Successful' is an ADJECTIVE. Adjectives modify nouns, not verbs. You would say 'a successful campaign' but not 'successful completed.'",
        "error_type": "wrong_part_of_speech"
      },
      "D": {
        "word": "succeed",
        "part_of_speech": "verb",
        "text": "'Succeed' is a VERB. You cannot have two main verbs together without a conjunction or auxiliary. 'The team succeed completed...' has a double-verb error.",
        "error_type": "wrong_part_of_speech"
      }
    },
    "skill_tested": "Word form — choosing the correct part of speech",
    "grammar_lesson": {
      "title": "Parts of Speech: Adverbs vs. Adjectives",
      "rule": "Use ADVERBS (-ly) to modify verbs, adjectives, and other adverbs. Use ADJECTIVES to modify nouns.",
      "examples": [
        "She spoke {stress:clearly}. (adverb modifying verb 'spoke')",
        "It was a {stress:clear} explanation. (adjective modifying noun 'explanation')"
      ],
      "common_roots": "success → successful (adj) → successfully (adv)"
    },
    "tip": "When you see a blank between the subject and the verb, you almost always need an ADVERB. Look for the -ly ending as a quick check.",
    "related_practice": "Practice more word form items: noun/adjective/adverb/verb distinctions"
  }
}
```

### Part 6: Text Completion

```json
{
  "feedback": {
    "text_context": "Email from HR about updated parking policy",
    "blank_type": "sentence_insertion",
    "correct_answer_explanation": {
      "choice": "B",
      "text": "'Registration will be available starting February 15th.' — This sentence logically follows the previous statement about employees needing to register their vehicles through the online portal. It provides the WHEN for the registration process just mentioned.",
      "cohesion_logic": "Previous sentence introduces the registration requirement → This sentence provides the timeline → Next sentence discusses priority rules. The logical flow is: What → When → Who."
    },
    "distractor_analysis": {
      "A": {
        "text": "'The construction project is expected to be completed by December.' — While construction IS mentioned earlier in the email, inserting this sentence here breaks the flow. The paragraph is about the registration process, not construction timelines.",
        "trap_type": "related_topic_wrong_position",
        "cohesion_break": "Shifts from registration topic to construction topic mid-paragraph"
      },
      "C": {
        "text": "'Our company was founded over twenty years ago.' — Completely irrelevant to the parking policy discussion. This is a non-sequitur.",
        "trap_type": "irrelevant_content"
      },
      "D": {
        "text": "'The parking garage has three levels.' — While about parking, this descriptive fact doesn't connect logically to the registration process being discussed. It's a random detail that doesn't advance the email's purpose.",
        "trap_type": "related_topic_no_logical_connection"
      }
    },
    "skill_tested": "Text cohesion — identifying logical sentence flow in a paragraph",
    "tip": "For sentence-insertion questions, read the sentence BEFORE and AFTER the blank. Ask: 'Does the inserted sentence create a logical bridge between them?' Check for topic continuity and logical progression (cause→effect, problem→solution, general→specific).",
    "strategy": "Read the full text first to understand the overall message. Then test each option by reading the paragraph with each sentence inserted. Only ONE will maintain smooth logical flow."
  }
}
```

### Part 7: Reading Comprehension

```json
{
  "feedback": {
    "passage_context": {
      "passage_type": "double_passage",
      "text_1_type": "Job advertisement",
      "text_2_type": "Cover letter responding to the ad"
    },
    "correct_answer_explanation": {
      "choice": "D",
      "text": "'Five years of project management experience.' — The job ad (Text 1) requires 'minimum 5 years experience in project management.' The cover letter (Text 2) states 'I have over six years of experience managing large-scale IT projects.' This cross-reference shows the applicant meets the experience requirement.",
      "evidence_text_1": "Requirement: 'Minimum 5 years project management experience'",
      "evidence_text_2": "Qualification: 'Over six years managing large-scale IT projects'",
      "cross_reference_type": "requirement_match"
    },
    "distractor_analysis": {
      "A": {
        "text": "'A master's degree in business.' — The ad lists this as 'preferred but not required.' The cover letter doesn't mention a master's degree. This is NOT a requirement the applicant addresses.",
        "trap_type": "mentioned_but_not_matched"
      },
      "B": {
        "text": "'Fluency in three languages.' — Neither text mentions language requirements or abilities.",
        "trap_type": "not_mentioned"
      },
      "C": {
        "text": "'Previous experience at a Fortune 500 company.' — The cover letter mentions working at 'GlobalTech Solutions' but nothing indicates this is a Fortune 500 company, and the ad doesn't require this.",
        "trap_type": "unsupported_inference"
      }
    },
    "skill_tested": "Cross-text reference — matching information across two related documents",
    "tip": "For multiple-passage questions that ask about connections between texts, identify the KEY information in each text first. Then look for where they OVERLAP. Common patterns: ad requirement ↔ applicant qualification, email question ↔ reply answer, notice ↔ response.",
    "reading_strategy": "Quickly scan both passages to identify their relationship (ad+application, email+reply, notice+response). Then for each question, determine if you need Text 1, Text 2, or BOTH."
  }
}
```

---

## 4. ANALYTICS & PERFORMANCE TRACKING

### Per-Question Metrics (tracked for each student)
```json
{
  "question_id": "TOEIC-LR-042-P5-Q105",
  "student_id": "student_abc",
  "is_correct": false,
  "time_spent_seconds": 45,
  "student_answer": "A",
  "correct_answer": "C",
  "skill_tag": "word_form_adverb",
  "difficulty": "medium",
  "part": 5,
  "attempt_number": 1
}
```

### Aggregated Feedback (Post-Exam Report)

```json
{
  "exam_id": "TOEIC-LR-042",
  "student_id": "student_abc",
  "summary": {
    "total_correct": 156,
    "total_questions": 200,
    "estimated_scaled_score": {
      "listening": 380,
      "reading": 345,
      "total": 725
    },
    "time_used": {
      "listening": "45:00",
      "reading": "68:32"
    }
  },
  "part_breakdown": {
    "part_1": {"correct": 5, "total": 6, "accuracy": 0.83},
    "part_2": {"correct": 20, "total": 25, "accuracy": 0.80},
    "part_3": {"correct": 30, "total": 39, "accuracy": 0.77},
    "part_4": {"correct": 23, "total": 30, "accuracy": 0.77},
    "part_5": {"correct": 25, "total": 30, "accuracy": 0.83},
    "part_6": {"correct": 12, "total": 16, "accuracy": 0.75},
    "part_7": {"correct": 41, "total": 54, "accuracy": 0.76}
  },
  "skill_analysis": {
    "strongest": ["main_idea", "vocabulary_word_form", "specific_detail"],
    "weakest": ["inference", "sentence_insertion", "phonetic_distractors"],
    "error_patterns": [
      {
        "pattern": "repeated_word_trap",
        "occurrences": 4,
        "parts_affected": [2, 3],
        "recommendation": "You tend to choose answers that share words with the question. Focus on MEANING, not matching words."
      },
      {
        "pattern": "wrong_speaker_attribution",
        "occurrences": 3,
        "parts_affected": [3],
        "recommendation": "You sometimes confuse which speaker said what. Try noting M/F next to key details while listening."
      }
    ]
  },
  "study_plan": {
    "priority_1": "Part 3 inference questions — practice identifying implied meaning",
    "priority_2": "Part 6 sentence insertion — work on text cohesion skills",
    "priority_3": "Part 2 phonetic distractors — practice distinguishing similar-sounding words",
    "recommended_practice_sets": [
      {"part": 3, "focus": "inference", "count": 20},
      {"part": 6, "focus": "sentence_insertion", "count": 10},
      {"part": 2, "focus": "phonetic_traps", "count": 15}
    ]
  }
}
```

---

## 5. AI COACH CONVERSATION TEMPLATES

### When Student Gets Answer Wrong

```
🔴 That's not quite right. The correct answer is (C).

Let me explain: [Concise explanation of WHY C is correct]

You chose (A), which is a common trap because [explain WHY it's tempting but wrong].

💡 Quick tip: [One actionable strategy for this question type]

Would you like me to:
• Explain more about this grammar point?
• Give you a similar practice question?
• Move on to the next question?
```

### When Student Gets Answer Right

```
🟢 Correct! Nice work.

[Brief explanation confirming WHY the answer is right — even correct answers deserve explanation]

⚡ Pro tip: [Advanced insight or test-taking strategy]
```

### When Student Asks "Why is [X] wrong?"

```
Great question! Let's look at option (X):

"[Quote the distractor text]"

This is wrong because: [Clear, specific reason]

The trap here is: [Explain what makes it tempting]

Compare with the correct answer (Y): [Show the contrast]
```

### When Student Asks for Study Advice

```
Based on your recent performance, here's what I notice:

📊 Your accuracy by part:
[Mini chart or list]

🎯 Your top 3 areas to improve:
1. [Area] — [Specific advice]
2. [Area] — [Specific advice]
3. [Area] — [Specific advice]

I recommend focusing on [Area 1] first because [reason].

Want me to create a practice set targeting these areas?
```

---

## 6. FEEDBACK GENERATION RULES

### Quality Standards
1. **Every explanation must cite specific evidence** from the passage, conversation, or sentence
2. **Never say "obviously wrong"** — explain WHY it's wrong specifically
3. **Grammar explanations must include the rule name** and a generalizable pattern
4. **Tips must be actionable** — not "study harder" but "listen for the first word of the question"
5. **Distractor analysis must explain WHY the student might have chosen it** (empathy, not judgment)
6. **Language must be encouraging** — celebrate correct answers, frame mistakes as learning opportunities

### Anti-Hallucination Rules for Feedback
1. ✅ Never claim a grammar rule that doesn't exist
2. ✅ Never misquote the passage or conversation
3. ✅ Never say a distractor "could also be correct" — it can't, by design
4. ✅ Never reference question content that wasn't in the generated item
5. ✅ Grammar terminology must be standard (subject, verb, adjective, etc.)
6. ✅ Example sentences in grammar lessons must be grammatically correct
7. ✅ Score estimates must use realistic TOEIC scaled score ranges (5-495 per section)

### Localization Notes
- Feedback text is in English (this is an English proficiency test)
- BUT: UI labels, navigation, and AI Coach can optionally support the student's native language
- Grammar terminology should avoid overly technical linguistic jargon
- Use examples the target demographic (international professionals) can relate to
