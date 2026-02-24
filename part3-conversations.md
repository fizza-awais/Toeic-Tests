# Part 3: Conversations

## Official Specification
- **Questions:** 39 per exam (FIXED) = 13 conversations × 3 questions each
- **Format:** Listen to a conversation between 2-3 speakers. Answer 3 questions per conversation. Questions and 4 answer choices (A-D) are printed in the test book.
- **Audio:** Conversation spoken ONCE. Questions are also spoken after the conversation.
- **Graphics:** Some conversations (2-3 per exam) include a graphic (table, chart, map, schedule, form) that test takers must reference.
- **Answer choices:** A, B, C, D (printed + spoken)

## Generation Rules

### Conversation Structure

Each conversation consists of:
- **2 speakers:** 8-9 conversations (mix of M-F, M-M, F-F)
- **3 speakers:** 4-5 conversations (mix of genders)
- **Turns per conversation:** 6-12 turns total (realistic back-and-forth)
- **Length:** 30-60 seconds when spoken at natural pace

### Conversation Types (distribute across 13 conversations)

| Type | Count | Examples |
|------|-------|---------|
| **Workplace discussion** | 3-4 | Project update, scheduling, task assignment |
| **Customer service** | 2-3 | Hotel check-in, store inquiry, complaint handling |
| **Planning/logistics** | 2-3 | Event planning, travel arrangements, meeting setup |
| **Problem-solving** | 2-3 | Equipment malfunction, order error, staffing issue |
| **Casual workplace** | 1-2 | Lunch plans, new employee introduction, weekend chat |

### Conversations with Graphics (2-3 per exam)
These conversations reference a visual element. Types:
- **Schedule/timetable:** Flight times, meeting agenda, store hours
- **Map/floor plan:** Office layout, directions, venue map
- **Table/chart:** Price list, comparison chart, survey results
- **Form/order:** Booking form, order form, registration form
- **Coupon/advertisement:** Discount details, event poster

The graphic question always has ONE question that requires BOTH listening AND reading the graphic to answer correctly.

### Question Types per Conversation (3 questions each)

For each conversation, the 3 questions should test different skills:

| Question Skill | Examples |
|---------------|----------|
| **Main idea/purpose** | "What are the speakers discussing?" / "Why is the man calling?" |
| **Specific detail** | "What time will the meeting start?" / "Where does the woman work?" |
| **Inference/implied** | "What does the woman imply when she says...?" / "What will the man probably do next?" |
| **Speaker intent** | "What does the man mean when he says, '...'?" |
| **Graphic reference** | "Look at the graphic. Which room will they use?" |
| **Next action** | "What will the speakers probably do next?" |

**RULE:** Each 3-question set should include at least 2 different question types. Never have 3 "detail" questions for the same conversation.

### Conversation Script Rules

1. **Natural dialogue:** Use contractions, fillers ("Well,", "Actually,", "I think"), and natural interruptions
2. **Speaker variety:** Vary speaker roles (manager/employee, colleagues, customer/staff, vendor/client)
3. **Accents (noted for audio):** Mix American, British, Australian, Canadian accents across conversations
4. **Elisions and fragments:** Include natural speech ("Gonna", "Could you?", "Down the hall")
5. **Context clues:** Conversation must contain enough information to answer all 3 questions
6. **No ambiguity:** Each question must have exactly ONE correct answer derivable from the conversation

### Audio Script Format
```json
{
  "part": 3,
  "conversation_number": 5,
  "speaker_count": 2,
  "has_graphic": true,
  "graphic_type": "schedule",
  "graphic_description": "[TABLE: Conference Room Schedule showing Room A (9am-11am: Marketing), Room B (9am-10am: Available, 10am-12pm: Sales), Room C (All day: Maintenance)]",
  "conversation_script": [
    {"speaker": "M", "text": "Hi Sarah, have you booked a room for our team meeting tomorrow morning?"},
    {"speaker": "F", "text": "Not yet. I was just looking at the schedule. Most rooms are taken."},
    {"speaker": "M", "text": "We only need it from nine to ten. Is anything available?"},
    {"speaker": "F", "text": "Let me check... Room B is free at that time. I'll reserve it."},
    {"speaker": "M", "text": "Perfect. And could you send out the agenda before the end of today?"},
    {"speaker": "F", "text": "Sure, I'll have it ready by five."}
  ],
  "questions": [
    {
      "question_number": 13,
      "question_text": "What are the speakers mainly discussing?",
      "question_type": "main_idea",
      "choices": {
        "A": "Preparing a presentation",
        "B": "Arranging a meeting room",
        "C": "Reviewing a project schedule",
        "D": "Hiring a new team member"
      },
      "correct_answer": "B",
      "difficulty": "easy"
    },
    {
      "question_number": 14,
      "question_text": "Look at the graphic. Which room will the speakers use?",
      "question_type": "graphic_reference",
      "choices": {
        "A": "Room A",
        "B": "Room B",
        "C": "Room C",
        "D": "Room D"
      },
      "correct_answer": "B",
      "difficulty": "medium"
    },
    {
      "question_number": 15,
      "question_text": "What does the woman say she will do?",
      "question_type": "specific_detail",
      "choices": {
        "A": "Cancel another meeting",
        "B": "Contact a client",
        "C": "Send out an agenda",
        "D": "Reserve a restaurant"
      },
      "correct_answer": "C",
      "difficulty": "easy"
    }
  ],
  "topic_tags": ["office", "scheduling", "meetings"],
  "audio_direction": {
    "speakers": [
      {"id": "M", "gender": "male", "accent": "American", "role": "manager"},
      {"id": "F", "gender": "female", "accent": "British", "role": "assistant"}
    ],
    "pace": "natural",
    "total_duration_seconds": 35
  }
}
```

### Difficulty Calibration
- **Easy conversations (3-4):** Clear topic, explicit information, simple vocabulary
- **Medium conversations (6-7):** Some inference needed, natural speech patterns, 1 tricky distractor
- **Hard conversations (2-3):** Implied meaning questions, 3 speakers, fast pace, indirect answers

### Anti-Hallucination Checks for Part 3
1. ✅ Conversation has exactly 2 or 3 speakers (not more)
2. ✅ Exactly 3 questions per conversation
3. ✅ Total = 39 questions (13 × 3)
4. ✅ Each answer is derivable ONLY from the conversation (and graphic if applicable)
5. ✅ No question has more than one defensible correct answer
6. ✅ Graphic information is consistent with conversation content
7. ✅ Speaker roles and genders are consistent throughout
8. ✅ Conversation is realistic workplace English (no textbook stilted dialogue)
9. ✅ 2-3 conversations include graphics (not more, not fewer)
10. ✅ All 4 answer choices are plausible and grammatically parallel
