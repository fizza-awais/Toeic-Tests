# Part 4: Talks

## Official Specification
- **Questions:** 30 per exam (FIXED) = 10 talks × 3 questions each
- **Format:** Listen to a short talk by ONE speaker. Answer 3 questions per talk. Questions and 4 answer choices (A-D) are printed in the test book.
- **Audio:** Talk spoken ONCE. Questions also spoken after the talk.
- **Graphics:** Some talks (2-3 per exam) include a graphic the test taker must reference.
- **Answer choices:** A, B, C, D (printed + spoken)

## Generation Rules

### Talk Types (distribute across 10 talks)

| Type | Count | Description |
|------|-------|-------------|
| **Announcements** | 2-3 | Store announcement, office notice, event update |
| **Voicemail/phone messages** | 1-2 | Business inquiry, appointment change, order update |
| **News/radio broadcasts** | 1-2 | Traffic report, weather, business news segment |
| **Meeting excerpts** | 1-2 | Opening remarks, status update, instruction |
| **Introductions/speeches** | 1-2 | Guest speaker intro, award ceremony, orientation |
| **Recorded messages/tours** | 1-2 | Museum guide, phone system, training instructions |
| **Advertisements** | 0-1 | Product/service promotion |

### Talk Structure
- **Single speaker** always (this differentiates Part 4 from Part 3)
- **Length:** 40-70 seconds when spoken at natural pace (8-15 sentences)
- **Opening:** Clear context signal (e.g., "Good morning, everyone" / "Thank you for calling" / "And now for the traffic report")
- **Body:** 3-5 key information points
- **Closing:** Often includes a call to action or next step

### Talks with Graphics (2-3 per exam)
Same graphic types as Part 3:
- Schedule, map, table, chart, form, coupon, advertisement
- One question per graphic talk must require BOTH listening AND reading the graphic

### Question Types per Talk (3 questions each)

| Question Skill | Distribution |
|---------------|-------------|
| **Purpose/topic** | "What is the talk mainly about?" / "Who is the intended audience?" |
| **Specific detail** | "When will the event take place?" / "What should listeners do?" |
| **Inference** | "What can be inferred about the speaker?" |
| **Intent** | "What does the speaker mean when he says, '...'?" |
| **Graphic** | "Look at the graphic. Which option does the speaker recommend?" |
| **Next action** | "What are listeners asked to do?" |

**RULE:** Questions should progress from general (Q1) to specific (Q2-Q3), following the natural order of information in the talk.

### Talk Script Format
```json
{
  "part": 4,
  "talk_number": 3,
  "talk_type": "announcement",
  "has_graphic": false,
  "talk_script": "Good afternoon, shoppers. Thank you for visiting Greenfield Department Store today. We'd like to let you know about a special promotion running this weekend only. All items in our home furnishings department on the third floor are marked down thirty percent. This includes bedding, curtains, and kitchen accessories. Additionally, if you spend over one hundred dollars, you'll receive a complimentary gift basket. Please visit the customer service desk on the first floor for more details. This offer is valid through Sunday evening. Thank you, and enjoy your shopping experience.",
  "questions": [
    {
      "question_number": 71,
      "question_text": "Where is this announcement being made?",
      "question_type": "inference",
      "choices": {
        "A": "At a grocery store",
        "B": "At a department store",
        "C": "At a furniture factory",
        "D": "At a hotel"
      },
      "correct_answer": "B",
      "difficulty": "easy"
    },
    {
      "question_number": 72,
      "question_text": "What is being offered this weekend?",
      "question_type": "specific_detail",
      "choices": {
        "A": "Free delivery on all orders",
        "B": "A new product launch",
        "C": "A discount on home furnishings",
        "D": "Extended store hours"
      },
      "correct_answer": "C",
      "difficulty": "easy"
    },
    {
      "question_number": 73,
      "question_text": "What should customers do to learn more?",
      "question_type": "specific_detail",
      "choices": {
        "A": "Visit the store website",
        "B": "Call the store manager",
        "C": "Go to the third floor",
        "D": "Go to the customer service desk"
      },
      "correct_answer": "D",
      "difficulty": "medium"
    }
  ],
  "topic_tags": ["retail", "promotions", "shopping"],
  "audio_direction": {
    "speaker": {"gender": "female", "accent": "American", "role": "store_announcer"},
    "pace": "clear_moderate",
    "total_duration_seconds": 45
  }
}
```

### Difficulty Calibration
- **Easy talks (3):** Short, clear topic, explicit details, common vocabulary
- **Medium talks (5):** Moderate length, some inference needed, professional vocabulary
- **Hard talks (2):** Longer talks, implied meaning questions, intent questions, technical context

### Anti-Hallucination Checks for Part 4
1. ✅ ONE speaker only per talk (not a conversation)
2. ✅ Exactly 3 questions per talk
3. ✅ Total = 30 questions (10 × 3)
4. ✅ Talk type is realistic and workplace-relevant
5. ✅ Each answer is derivable ONLY from the talk content (+ graphic if applicable)
6. ✅ No question has more than one defensible correct answer
7. ✅ Questions follow the order of information in the talk
8. ✅ Talk length is 8-15 sentences (40-70 seconds spoken)
9. ✅ 2-3 talks include graphics
10. ✅ Talk opening clearly establishes context (listener should know the setting within 2 sentences)
