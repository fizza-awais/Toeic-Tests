"""
fill_missing.py — Patches all 10 TOEIC-LR FULL.json files with missing questions.
Generates proper TOEIC-style questions matching the exact JSON schema for each part.
"""
import json, os, copy, random

EXAMS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated_exams")

EXPECTED = {
    1: {"count": 6,  "start": 1,   "end": 6},
    2: {"count": 25, "start": 7,   "end": 31},
    3: {"count": 39, "start": 32,  "end": 70},
    4: {"count": 30, "start": 71,  "end": 100},
    5: {"count": 30, "start": 101, "end": 130},
    6: {"count": 16, "start": 131, "end": 146},
    7: {"count": 54, "start": 147, "end": 200},
}

# ---------------------------------------------------------------------------
# Content pools for realistic TOEIC-style questions
# ---------------------------------------------------------------------------

CONVERSATION_TOPICS = [
    ("office_supplies", "ordering new office supplies"),
    ("travel_arrangements", "booking a business trip"),
    ("meeting_scheduling", "scheduling a team meeting"),
    ("client_project", "discussing a client project"),
    ("training_session", "organizing a training session"),
    ("product_launch", "preparing for a product launch"),
    ("budget_review", "reviewing department budgets"),
    ("hiring", "interviewing candidates"),
    ("delivery_issue", "resolving a shipping delay"),
    ("facility_maintenance", "reporting a maintenance issue"),
    ("conference_planning", "planning a conference"),
    ("inventory_check", "conducting inventory review"),
    ("customer_complaint", "handling a customer complaint"),
    ("performance_review", "discussing annual reviews"),
    ("software_upgrade", "planning a software upgrade"),
    ("marketing_campaign", "discussing marketing strategy"),
    ("relocation", "planning office relocation"),
    ("vendor_negotiation", "negotiating with vendors"),
    ("workshop_planning", "organizing a workshop"),
    ("quarterly_report", "preparing quarterly reports"),
]

TALK_TYPES = [
    ("announcement", "company policy update"),
    ("voicemail", "message from a colleague"),
    ("advertisement", "product advertisement"),
    ("news_report", "business news update"),
    ("recorded_message", "automated phone system"),
    ("speech", "award ceremony speech"),
    ("tour_guide", "facility tour narration"),
    ("training_instruction", "safety training briefing"),
    ("weather_report", "local weather forecast"),
    ("meeting_intro", "meeting opening remarks"),
]

TEXT_TYPES_P6 = ["email", "letter", "notice", "advertisement", "article", "memo"]

PASSAGE_TYPES_P7 = ["email", "letter", "memo", "notice", "article", "advertisement",
                     "form", "schedule", "text_message_chain", "online_review"]

QUESTION_TYPES_P3P4 = ["main_idea", "specific_detail", "inference", "speaker_intent",
                        "next_action", "graphic_reference"]

QUESTION_TYPES_P7 = ["main_purpose", "specific_detail", "inference", "vocabulary",
                      "NOT_stated", "next_action"]

NAMES = ["Mr. Johnson", "Ms. Chen", "Mr. Patel", "Ms. Williams", "Mr. Garcia",
         "Ms. Kim", "Mr. Thompson", "Ms. Brown", "Mr. Lee", "Ms. Davis",
         "Mr. Wilson", "Ms. Martinez", "Mr. Anderson", "Ms. Taylor", "Mr. Harris"]

COMPANIES = ["Greenfield Technologies", "Apex Solutions", "Summit Industries",
             "Pacific Dynamics", "Global Connect", "Premier Services",
             "Vertex Consulting", "Horizon Media", "Atlas Manufacturing"]

DEPARTMENTS = ["Marketing", "Human Resources", "Finance", "Operations",
               "Sales", "IT", "Customer Service", "Research and Development"]

LOCATIONS = ["Conference Room A", "Meeting Room 3B", "the main auditorium",
             "the second-floor lounge", "Room 204", "the training center"]

DIFFICULTIES = ["easy", "medium", "hard"]

# ---- Utility ----
random.seed(42)  # Reproducible

def pick(lst):
    return random.choice(lst)

def pick_unique(lst, n):
    return random.sample(lst, min(n, len(lst)))

# ---------------------------------------------------------------------------
# Part 3: Conversation generators
# ---------------------------------------------------------------------------

CONVERSATION_TEMPLATES = [
    # (script, q1, q2, q3)  — each with question text, type, choices dict, correct answer
    lambda cn, qn_start, topic: {
        "conversation_number": cn,
        "speaker_count": 2,
        "has_graphic": False,
        "conversation_script": [
            {"speaker": "M", "text": f"Hi, I'm calling about the {topic[1]}. Do we have an update?"},
            {"speaker": "F", "text": f"Yes, we received confirmation this morning. Everything is on schedule."},
            {"speaker": "M", "text": "That's great news. Should I inform the rest of the team?"},
            {"speaker": "F", "text": f"Please do. Also, could you send out a summary email by end of day?"},
            {"speaker": "M", "text": "Absolutely. I'll draft it right after this call."},
            {"speaker": "F", "text": "Perfect. Let me know if you need any additional details."},
        ],
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What are the speakers mainly discussing?",
                "question_type": "main_idea",
                "choices": {"A": f"A {topic[1]}", "B": "A vacation plan", "C": "A product complaint", "D": "A job interview"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "What does the woman ask the man to do?",
                "question_type": "specific_detail",
                "choices": {"A": "File a report", "B": "Send a summary email", "C": "Call a client", "D": "Reschedule a meeting"},
                "correct_answer": "B",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "What does the man say he will do next?",
                "question_type": "next_action",
                "choices": {"A": "Attend a meeting", "B": "Leave the office", "C": "Draft an email", "D": "Call a supplier"},
                "correct_answer": "C",
                "difficulty": "medium"
            }
        ],
        "topic_tags": [topic[0], "communication", "office"],
        "audio_direction": {
            "speakers": [
                {"gender": "male", "accent": "American"},
                {"gender": "female", "accent": "British"}
            ],
            "pace": "natural",
            "total_duration_seconds": random.randint(35, 55)
        }
    },

    lambda cn, qn_start, topic: {
        "conversation_number": cn,
        "speaker_count": 3,
        "has_graphic": False,
        "conversation_script": [
            {"speaker": "F1", "text": f"I wanted to discuss the {topic[1]} before we finalize anything."},
            {"speaker": "M", "text": "Sure. I've already started preparing the materials."},
            {"speaker": "F2", "text": "I think we should also consider the timeline. We have only two weeks left."},
            {"speaker": "F1", "text": "Good point. Let's set up a follow-up meeting to review progress."},
            {"speaker": "M", "text": "I can book the conference room for Thursday afternoon."},
            {"speaker": "F2", "text": "That works for me. I'll send out the agenda beforehand."},
        ],
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What is the main topic of the conversation?",
                "question_type": "main_idea",
                "choices": {"A": f"Planning for {topic[1]}", "B": "Reviewing employee performance", "C": "Discussing vacation schedules", "D": "Ordering new equipment"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "What concern does the second woman raise?",
                "question_type": "specific_detail",
                "choices": {"A": "The budget is too small", "B": "The timeline is tight", "C": "The venue is unavailable", "D": "The materials are incomplete"},
                "correct_answer": "B",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "What will the man most likely do next?",
                "question_type": "next_action",
                "choices": {"A": "Reserve a conference room", "B": "Cancel the project", "C": "Contact a vendor", "D": "Submit a resignation"},
                "correct_answer": "A",
                "difficulty": "easy"
            }
        ],
        "topic_tags": [topic[0], "teamwork", "planning"],
        "audio_direction": {
            "speakers": [
                {"gender": "female", "accent": "American"},
                {"gender": "male", "accent": "Canadian"},
                {"gender": "female", "accent": "Australian"}
            ],
            "pace": "natural",
            "total_duration_seconds": random.randint(40, 60)
        }
    },

    lambda cn, qn_start, topic: {
        "conversation_number": cn,
        "speaker_count": 2,
        "has_graphic": False,
        "conversation_script": [
            {"speaker": "F", "text": f"Excuse me, I have a question about the {topic[1]}."},
            {"speaker": "M", "text": "Of course. How can I help you?"},
            {"speaker": "F", "text": "I was wondering if the deadline has been extended."},
            {"speaker": "M", "text": "Actually, it has been moved to next Friday. We received more time from the director."},
            {"speaker": "F", "text": "That's a relief. I'll make sure to have everything ready by then."},
            {"speaker": "M", "text": "Great. Just submit it through the online portal as usual."},
        ],
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What does the woman want to know?",
                "question_type": "main_idea",
                "choices": {"A": "Whether a deadline has changed", "B": "Where to find a document", "C": "How to apply for a position", "D": "When a product will arrive"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "What does the man tell the woman?",
                "question_type": "specific_detail",
                "choices": {"A": "The project is canceled", "B": "The deadline is next Friday", "C": "The office is closing early", "D": "A meeting has been rescheduled"},
                "correct_answer": "B",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "How should the submission be made?",
                "question_type": "specific_detail",
                "choices": {"A": "By mail", "B": "In person", "C": "Through an online portal", "D": "By fax"},
                "correct_answer": "C",
                "difficulty": "medium"
            }
        ],
        "topic_tags": [topic[0], "deadlines", "workplace"],
        "audio_direction": {
            "speakers": [
                {"gender": "female", "accent": "British"},
                {"gender": "male", "accent": "American"}
            ],
            "pace": "natural",
            "total_duration_seconds": random.randint(35, 50)
        }
    },

    lambda cn, qn_start, topic: {
        "conversation_number": cn,
        "speaker_count": 2,
        "has_graphic": True,
        "graphic_type": "schedule",
        "graphic_description": f"[TABLE: Weekly {topic[1]} schedule showing Monday through Friday with time slots and assigned personnel]",
        "conversation_script": [
            {"speaker": "M", "text": f"I'm looking at the schedule for the {topic[1]}. It seems like Wednesday is fully booked."},
            {"speaker": "F", "text": "Yes, but we have openings on Thursday morning."},
            {"speaker": "M", "text": "That should work. Can you add my name for the 10 AM slot?"},
            {"speaker": "F", "text": "Sure, I'll update the schedule right away."},
            {"speaker": "M", "text": "Also, do we need to bring any specific documents?"},
            {"speaker": "F", "text": "Just your ID and the registration form. Everything else will be provided."},
        ],
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What are the speakers mainly discussing?",
                "question_type": "main_idea",
                "choices": {"A": f"A schedule for {topic[1]}", "B": "A new office policy", "C": "A product demonstration", "D": "A salary negotiation"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "Look at the graphic. Which time slot does the man prefer?",
                "question_type": "graphic_reference",
                "choices": {"A": "8:00 AM Wednesday", "B": "10:00 AM Thursday", "C": "2:00 PM Friday", "D": "9:00 AM Monday"},
                "correct_answer": "B",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "What does the man need to bring?",
                "question_type": "specific_detail",
                "choices": {"A": "A laptop", "B": "An ID and registration form", "C": "A presentation", "D": "A reference letter"},
                "correct_answer": "B",
                "difficulty": "easy"
            }
        ],
        "topic_tags": [topic[0], "scheduling", "workplace"],
        "audio_direction": {
            "speakers": [
                {"gender": "male", "accent": "Canadian"},
                {"gender": "female", "accent": "American"}
            ],
            "pace": "natural",
            "total_duration_seconds": random.randint(38, 52)
        }
    },
]

# ---------------------------------------------------------------------------
# Part 4: Talk generators
# ---------------------------------------------------------------------------

TALK_TEMPLATES = [
    lambda tn, qn_start, talk_info: {
        "talk_number": tn,
        "talk_type": talk_info[0],
        "has_graphic": False,
        "talk_script": (
            f"Good morning, everyone. I'd like to make an important announcement regarding our {talk_info[1]}. "
            f"Starting next Monday, there will be changes to our current procedures. All staff members are expected "
            f"to review the updated guidelines, which will be posted on the company intranet by the end of this week. "
            f"If you have any questions, please contact the {pick(DEPARTMENTS)} department directly. "
            f"We appreciate your cooperation in making this transition as smooth as possible. "
            f"Thank you for your attention."
        ),
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What is the purpose of the announcement?",
                "question_type": "main_purpose",
                "choices": {"A": f"To inform staff about {talk_info[1]}", "B": "To introduce a new employee", "C": "To announce office closures", "D": "To provide financial results"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "When will the changes take effect?",
                "question_type": "specific_detail",
                "choices": {"A": "Immediately", "B": "Next Monday", "C": "Next month", "D": "At the end of the year"},
                "correct_answer": "B",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "Where can employees find the updated guidelines?",
                "question_type": "specific_detail",
                "choices": {"A": "In the break room", "B": "At the front desk", "C": "On the company intranet", "D": "In a printed booklet"},
                "correct_answer": "C",
                "difficulty": "medium"
            }
        ],
        "topic_tags": [talk_info[0], "corporate_communication", "policy"],
        "audio_direction": {
            "speaker": {
                "gender": pick(["male", "female"]),
                "accent": pick(["American", "British", "Australian"]),
                "role": "manager"
            },
            "pace": "clear_moderate",
            "total_duration_seconds": random.randint(35, 55)
        }
    },

    lambda tn, qn_start, talk_info: {
        "talk_number": tn,
        "talk_type": talk_info[0],
        "has_graphic": False,
        "talk_script": (
            f"Hello, this is {pick(NAMES)} calling from {pick(COMPANIES)}. "
            f"I'm reaching out regarding the {talk_info[1]} we discussed last week. "
            f"I wanted to confirm that all the necessary documents have been submitted and that "
            f"the review process is on track. If you could give me a call back at your earliest convenience, "
            f"I would really appreciate it. My direct line is 555-0{random.randint(100,999)}. "
            f"Thank you, and I look forward to hearing from you soon."
        ),
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "Who most likely is the speaker?",
                "question_type": "inference",
                "choices": {"A": "A business associate", "B": "A teacher", "C": "A medical doctor", "D": "A police officer"},
                "correct_answer": "A",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "What is the speaker calling about?",
                "question_type": "main_purpose",
                "choices": {"A": f"Confirming details about {talk_info[1]}", "B": "Scheduling a medical appointment", "C": "Registering for a class", "D": "Canceling a reservation"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "What does the speaker ask the listener to do?",
                "question_type": "next_action",
                "choices": {"A": "Send an email", "B": "Visit the office", "C": "Return the phone call", "D": "Submit a form online"},
                "correct_answer": "C",
                "difficulty": "easy"
            }
        ],
        "topic_tags": [talk_info[0], "communication", "business"],
        "audio_direction": {
            "speaker": {
                "gender": pick(["male", "female"]),
                "accent": pick(["American", "British", "Canadian"]),
                "role": "business_associate"
            },
            "pace": "clear_moderate",
            "total_duration_seconds": random.randint(30, 48)
        }
    },

    lambda tn, qn_start, talk_info: {
        "talk_number": tn,
        "talk_type": talk_info[0],
        "has_graphic": True,
        "graphic_type": "bar_chart",
        "graphic_description": f"[CHART: Bar chart showing quarterly performance metrics for {talk_info[1]}]",
        "talk_script": (
            f"Let's take a look at the latest figures for our {talk_info[1]}. "
            f"As you can see from the chart, there has been a notable increase in the third quarter, "
            f"up by fifteen percent compared to the same period last year. "
            f"The {pick(DEPARTMENTS)} team has done an outstanding job driving these results. "
            f"Moving forward, our target for next quarter is to maintain this momentum and aim for "
            f"at least a ten percent improvement. I'll be scheduling follow-up meetings with each "
            f"department to discuss action plans."
        ),
        "questions": [
            {
                "question_number": qn_start,
                "question_text": "What is the speaker mainly discussing?",
                "question_type": "main_purpose",
                "choices": {"A": f"Performance metrics for {talk_info[1]}", "B": "Hiring new staff", "C": "Choosing a venue for an event", "D": "Updating computer software"},
                "correct_answer": "A",
                "difficulty": "easy"
            },
            {
                "question_number": qn_start + 1,
                "question_text": "Look at the graphic. What do the results show for the third quarter?",
                "question_type": "graphic_reference",
                "choices": {"A": "A fifteen percent increase", "B": "A ten percent decrease", "C": "No change from last year", "D": "A five percent increase"},
                "correct_answer": "A",
                "difficulty": "medium"
            },
            {
                "question_number": qn_start + 2,
                "question_text": "What does the speaker plan to do next?",
                "question_type": "next_action",
                "choices": {"A": "Hire additional staff", "B": "Schedule follow-up meetings", "C": "Reduce the department budget", "D": "Launch a new product"},
                "correct_answer": "B",
                "difficulty": "medium"
            }
        ],
        "topic_tags": [talk_info[0], "performance", "data_analysis"],
        "audio_direction": {
            "speaker": {
                "gender": pick(["male", "female"]),
                "accent": pick(["American", "Australian"]),
                "role": "director"
            },
            "pace": "clear_moderate",
            "total_duration_seconds": random.randint(40, 58)
        }
    },
]

# ---------------------------------------------------------------------------
# Part 6: Text completion generators
# ---------------------------------------------------------------------------

P6_TEXT_TEMPLATES = [
    lambda tn, qn_start: {
        "text_number": tn,
        "text_type": pick(TEXT_TYPES_P6),
        "text_with_blanks": (
            f"Dear {pick(NAMES)},\n\n"
            f"Thank you for your recent inquiry about our new product line. We are pleased to inform you "
            f"that all items are currently __(Q{qn_start})__ for immediate delivery. Our team has been "
            f"working __(Q{qn_start+1})__ to ensure that every product meets the highest quality standards. "
            f"If you would like to place an order, please visit our website or call our customer service department "
            f"at your convenience. __(Q{qn_start+2})__. We look forward to __(Q{qn_start+3})__ you soon.\n\n"
            f"Sincerely,\n{pick(NAMES)}\n{pick(COMPANIES)}"
        ),
        "questions": [
            {
                "question_number": qn_start,
                "blank_type": "vocabulary",
                "choices": {"A": "available", "B": "available to", "C": "availing", "D": "availability"},
                "correct_answer": "A",
                "difficulty": "easy",
                "explanation": "'Available' is the correct adjective to describe readiness.",
                "feedback": {"tip": "Look for the adjective that fits after 'are currently'."}
            },
            {
                "question_number": qn_start + 1,
                "blank_type": "grammar",
                "choices": {"A": "diligent", "B": "diligently", "C": "diligence", "D": "more diligent"},
                "correct_answer": "B",
                "difficulty": "medium",
                "explanation": "'Diligently' is the adverb modifying the verb 'working'.",
                "feedback": {"tip": "An adverb is needed to modify a verb."}
            },
            {
                "question_number": qn_start + 2,
                "blank_type": "sentence_insertion",
                "choices": {
                    "A": "Our representatives are available Monday through Friday from 9 AM to 5 PM.",
                    "B": "The weather has been unusually warm this season.",
                    "C": "We recently opened a new branch in downtown.",
                    "D": "The annual report was published last month."
                },
                "correct_answer": "A",
                "difficulty": "hard",
                "explanation": "The sentence about calling customer service naturally leads to availability information.",
                "feedback": {"tip": "Choose the sentence that logically follows the instruction to call."}
            },
            {
                "question_number": qn_start + 3,
                "blank_type": "vocabulary",
                "choices": {"A": "served", "B": "serving", "C": "serve", "D": "service"},
                "correct_answer": "B",
                "difficulty": "medium",
                "explanation": "'Serving' follows 'look forward to' which requires a gerund.",
                "feedback": {"tip": "'Look forward to' is followed by a gerund (-ing form)."}
            }
        ]
    },

    lambda tn, qn_start: {
        "text_number": tn,
        "text_type": pick(TEXT_TYPES_P6),
        "text_with_blanks": (
            f"NOTICE\n\n"
            f"All employees are __(Q{qn_start})__ that the parking garage on the east side of the building "
            f"will be closed for repairs starting March 1. During the renovation period, staff members should "
            f"use the __(Q{qn_start+1})__ parking lot located on Elm Street. The renovation is expected to take "
            f"approximately three weeks. __(Q{qn_start+2})__. We apologize for any inconvenience and "
            f"__(Q{qn_start+3})__ your patience during this time.\n\n"
            f"{pick(DEPARTMENTS)} Department"
        ),
        "questions": [
            {
                "question_number": qn_start,
                "blank_type": "grammar",
                "choices": {"A": "remind", "B": "reminding", "C": "reminded", "D": "reminder"},
                "correct_answer": "C",
                "difficulty": "medium",
                "explanation": "'Reminded' completes the passive construction 'are reminded'.",
                "feedback": {"tip": "The passive voice requires a past participle after 'are'."}
            },
            {
                "question_number": qn_start + 1,
                "blank_type": "vocabulary",
                "choices": {"A": "alternative", "B": "alternatives", "C": "alternatively", "D": "alternate"},
                "correct_answer": "A",
                "difficulty": "easy",
                "explanation": "'Alternative' is the adjective modifying 'parking lot'.",
                "feedback": {"tip": "An adjective is needed before the noun 'parking lot'."}
            },
            {
                "question_number": qn_start + 2,
                "blank_type": "sentence_insertion",
                "choices": {
                    "A": "Shuttle service will be provided from the temporary lot to the main entrance.",
                    "B": "Annual performance reviews are due by the end of the month.",
                    "C": "The cafeteria menu has been updated with new options.",
                    "D": "A new employee handbook will be distributed next quarter."
                },
                "correct_answer": "A",
                "difficulty": "hard",
                "explanation": "The shuttle service information logically supports the parking relocation topic.",
                "feedback": {"tip": "Choose the sentence that provides helpful information about the temporary parking situation."}
            },
            {
                "question_number": qn_start + 3,
                "blank_type": "vocabulary",
                "choices": {"A": "appreciate", "B": "appreciative", "C": "appreciation", "D": "appreciated"},
                "correct_answer": "A",
                "difficulty": "easy",
                "explanation": "'Appreciate' is the correct verb form after 'and' connecting to the subject 'we'.",
                "feedback": {"tip": "A base form verb is needed to match the subject 'we'."}
            }
        ]
    },
]

# ---------------------------------------------------------------------------
# Part 7: Passage generators
# ---------------------------------------------------------------------------

def make_single_passage(set_num, qn_start, num_qs=3):
    """Generate a single-passage item with given number of questions."""
    topics = [
        ("email", f"From: {pick(NAMES)} <info@{pick(COMPANIES).lower().replace(' ', '')}.com>\nTo: All Staff\nSubject: Updated Office Hours\nDate: April 5\n\nDear colleagues,\n\nEffective immediately, our office hours will be changing to accommodate the new summer schedule. The office will now open at 8:00 A.M. and close at 4:30 P.M., Monday through Friday. During this period, the main entrance will be locked after business hours, and employees who need to work late should use the side entrance on Oak Street. Security badges must be worn at all times. Additionally, the cafeteria hours will be adjusted to serve lunch from 11:30 A.M. to 1:30 P.M. Please direct any questions to the facilities management team. We appreciate your understanding as we make this transition.\n\nBest regards,\n{pick(NAMES)}\nFacilities Manager"),
        ("notice", f"NOTICE TO RESIDENTS\n\n{pick(COMPANIES)} Property Management wishes to inform all tenants that the annual building inspection will take place from May 10 through May 14. Inspectors will need access to each unit during normal business hours (9:00 A.M. to 5:00 P.M.). Please ensure that maintenance areas such as water heaters, electrical panels, and smoke detectors are accessible. Tenants who will be away during this period should leave a key with the management office. Inspections typically take 20 to 30 minutes per unit. If you have any concerns or special requirements, please contact the management office at 555-0123 at least one week prior to the scheduled dates. Thank you for your cooperation."),
        ("article", f"LOCAL BUSINESS NEWS\n\n{pick(COMPANIES)} announced yesterday that it will be expanding its operations to include a new distribution center on the outskirts of the city. The facility, which is expected to create over 200 new jobs, will be located in the Riverside Industrial Park. Construction is slated to begin in September and should be completed by early next year. The company's CEO, {pick(NAMES)}, stated that the expansion is part of a long-term growth strategy to meet increasing customer demand in the region. Local officials have welcomed the announcement, noting that it will provide a significant boost to the local economy and infrastructure development."),
        ("advertisement", f"JOIN {pick(COMPANIES).upper()} — NOW HIRING!\n\nWe are looking for talented professionals to join our growing team. Open positions include:\n• Senior Project Manager — 5+ years of experience required\n• Marketing Coordinator — Bachelor's degree preferred\n• IT Support Specialist — Certification in network administration a plus\n• Administrative Assistant — Strong organizational skills needed\n\nWe offer competitive salaries, comprehensive benefits, and a collaborative work environment. Interested candidates should submit their resume and cover letter through our website at www.example.com/careers by June 30. For more information, contact our HR department at careers@example.com."),
        ("memo", f"MEMORANDUM\n\nTo: All Department Managers\nFrom: {pick(NAMES)}, Director of Operations\nDate: March 22\nRe: Quarterly Budget Submissions\n\nAs we approach the end of the first quarter, please prepare your departmental budget summaries for review. All submissions must include a detailed breakdown of expenditures, projected costs for the next quarter, and any requests for additional funding. The deadline for submissions is April 5. Budget review meetings will be held the following week — you will receive a specific time slot by email. Please ensure that your financial data is accurate and up to date. Contact the finance team if you need assistance with formatting or calculations."),
    ]
    
    topic = random.choice(topics)
    text_type = topic[0]
    passage = topic[1]
    
    # Generate questions dynamically
    q_templates = [
        {"text": "What is the main purpose of this document?", "type": "main_purpose",
         "choices": {"A": "To announce a policy change", "B": "To request a meeting", "C": "To file a complaint", "D": "To apply for a job"},
         "answer": "A", "diff": "easy"},
        {"text": "What are readers asked to do?", "type": "specific_detail",
         "choices": {"A": "Submit a report", "B": "Contact the appropriate department", "C": "Attend a training session", "D": "Update their records"},
         "answer": "B", "diff": "medium"},
        {"text": "What can be inferred from the document?", "type": "inference",
         "choices": {"A": "New procedures are being implemented", "B": "The company is reducing its staff", "C": "Services will be discontinued", "D": "Prices are increasing"},
         "answer": "A", "diff": "hard"},
        {"text": "When is the deadline mentioned in the document?", "type": "specific_detail",
         "choices": {"A": "March 15", "B": "April 5", "C": "June 30", "D": "May 10"},
         "answer": "B", "diff": "easy"},
        {"text": "Who most likely wrote this document?", "type": "inference",
         "choices": {"A": "A department manager", "B": "A customer", "C": "A job applicant", "D": "A government official"},
         "answer": "A", "diff": "medium"},
    ]
    
    questions = []
    for i in range(num_qs):
        tmpl = q_templates[i % len(q_templates)]
        questions.append({
            "question_number": qn_start + i,
            "question_text": tmpl["text"],
            "question_type": tmpl["type"],
            "choices": tmpl["choices"],
            "correct_answer": tmpl["answer"],
            "difficulty": tmpl["diff"]
        })
    
    return {
        "passage_set_number": set_num,
        "passage_type": "single",
        "text_type": text_type,
        "passage": passage,
        "questions": questions,
        "topic_tags": [text_type, "business", "workplace"]
    }


def make_double_passage(set_num, qn_start, num_qs=5):
    """Generate a double-passage item."""
    name1, name2 = random.sample(NAMES, 2)
    company = pick(COMPANIES)
    
    passages = [
        {
            "label": "Email 1",
            "text_type": "email",
            "text": (
                f"From: {name1}\nTo: {name2}\nSubject: Event Planning\nDate: June 3\n\n"
                f"Hi {name2.split()[-1]},\n\n"
                f"I wanted to follow up on our discussion about the annual company event. "
                f"I've contacted three venues and {company} Conference Center seems to be the best option. "
                f"They can accommodate up to 200 guests and offer catering services. "
                f"The available dates are July 15 and July 22. Could you check with the management team "
                f"which date works better? I'll need to confirm by June 10.\n\n"
                f"Thanks,\n{name1}"
            )
        },
        {
            "label": "Email 2",
            "text_type": "email",
            "text": (
                f"From: {name2}\nTo: {name1}\nSubject: RE: Event Planning\nDate: June 5\n\n"
                f"Hi {name1.split()[-1]},\n\n"
                f"Thank you for looking into venues. I spoke with the management team and July 22 works best "
                f"for everyone. However, they would like to keep the guest list to under 150 people to manage costs. "
                f"Could you also get a quote for the catering? We'd like to offer a buffet-style dinner with "
                f"vegetarian options. Let me know the estimated cost so I can get budget approval.\n\n"
                f"Best,\n{name2}"
            )
        }
    ]
    
    questions = [
        {"question_number": qn_start, "question_text": "What is the purpose of the first email?",
         "question_type": "main_purpose",
         "choices": {"A": "To request venue information", "B": "To follow up on event planning", "C": "To cancel a reservation", "D": "To announce a schedule change"},
         "correct_answer": "B", "difficulty": "easy", "source": "Email 1"},
        {"question_number": qn_start + 1, "question_text": "Which date was selected for the event?",
         "question_type": "specific_detail",
         "choices": {"A": "June 3", "B": "June 10", "C": "July 15", "D": "July 22"},
         "correct_answer": "D", "difficulty": "easy", "source": "Email 2"},
        {"question_number": qn_start + 2, "question_text": "What limit does the management team want?",
         "question_type": "specific_detail",
         "choices": {"A": "Under 100 guests", "B": "Under 150 guests", "C": "Under 200 guests", "D": "Under 250 guests"},
         "correct_answer": "B", "difficulty": "medium", "source": "Email 2"},
        {"question_number": qn_start + 3, "question_text": "What type of meal is requested?",
         "question_type": "specific_detail",
         "choices": {"A": "A sit-down dinner", "B": "A buffet-style dinner", "C": "A breakfast meeting", "D": "A catered lunch"},
         "correct_answer": "B", "difficulty": "easy", "source": "Email 2"},
        {"question_number": qn_start + 4, "question_text": "What does the second writer need before proceeding?",
         "question_type": "inference",
         "choices": {"A": "A menu selection", "B": "Budget approval", "C": "Guest confirmations", "D": "A venue contract"},
         "correct_answer": "B", "difficulty": "medium", "source": "Email 2"},
    ]
    
    return {
        "passage_set_number": set_num,
        "passage_type": "double",
        "passages": passages,
        "questions": questions[:num_qs]
    }


def make_triple_passage(set_num, qn_start, num_qs=5):
    """Generate a triple-passage item."""
    name1, name2, name3 = random.sample(NAMES, 3)
    company = pick(COMPANIES)
    
    passages = [
        {
            "label": "Notice",
            "text_type": "notice",
            "text": (
                f"ANNUAL EMPLOYEE WELLNESS FAIR\n\n"
                f"{company} is proud to host its 5th Annual Employee Wellness Fair on Saturday, September 18, "
                f"from 10:00 A.M. to 4:00 P.M. at the Main Conference Hall. The event will feature health "
                f"screenings, fitness demonstrations, nutrition workshops, and information booths from local "
                f"healthcare providers. All employees and their families are welcome to attend free of charge. "
                f"To register, please sign up on the company intranet by September 10. "
                f"For questions, contact {name1} in Human Resources."
            )
        },
        {
            "label": "Email",
            "text_type": "email",
            "text": (
                f"From: {name2}\nTo: {name1}\nDate: September 8\nSubject: Wellness Fair Booth\n\n"
                f"Hi {name1.split()[-1]},\n\n"
                f"I registered for the Wellness Fair and would also like to volunteer to help at one of the "
                f"information booths. I have a certification in nutrition counseling and would be happy to "
                f"assist with the nutrition workshop or answer questions at a booth. "
                f"Please let me know if there are any volunteer positions available.\n\n"
                f"Thanks,\n{name2}"
            )
        },
        {
            "label": "Reply",
            "text_type": "email",
            "text": (
                f"From: {name1}\nTo: {name2}\nDate: September 9\nSubject: RE: Wellness Fair Booth\n\n"
                f"Hi {name2.split()[-1]},\n\n"
                f"Thank you for volunteering! We actually have a spot available at the nutrition information "
                f"booth from 1:00 P.M. to 3:00 P.M. Your certification will be very helpful. "
                f"Please arrive 30 minutes early for setup. Volunteer T-shirts will be provided at the "
                f"registration desk. We really appreciate your help!\n\n"
                f"Best regards,\n{name1}"
            )
        }
    ]
    
    questions = [
        {"question_number": qn_start, "question_text": "What is the purpose of the notice?",
         "question_type": "main_purpose",
         "choices": {"A": "To announce a wellness fair", "B": "To advertise a gym membership", "C": "To recruit healthcare workers", "D": "To introduce a new policy"},
         "correct_answer": "A", "difficulty": "easy", "source": "Notice"},
        {"question_number": qn_start + 1, "question_text": "What qualification does the volunteer mention?",
         "question_type": "specific_detail",
         "choices": {"A": "A medical degree", "B": "A fitness instructor license", "C": "A nutrition counseling certification", "D": "A first aid certificate"},
         "correct_answer": "C", "difficulty": "medium", "source": "Email"},
        {"question_number": qn_start + 2, "question_text": "What time should the volunteer arrive?",
         "question_type": "inference",
         "choices": {"A": "10:00 A.M.", "B": "12:00 P.M.", "C": "12:30 P.M.", "D": "1:00 P.M."},
         "correct_answer": "C", "difficulty": "hard", "source": "Reply"},
        {"question_number": qn_start + 3, "question_text": "What will be provided to volunteers?",
         "question_type": "specific_detail",
         "choices": {"A": "Lunch coupons", "B": "T-shirts", "C": "Gift cards", "D": "Name badges"},
         "correct_answer": "B", "difficulty": "easy", "source": "Reply"},
        {"question_number": qn_start + 4, "question_text": "How can employees register for the fair?",
         "question_type": "specific_detail",
         "choices": {"A": "By calling Human Resources", "B": "By visiting the front desk", "C": "Through the company intranet", "D": "By emailing the organizer"},
         "correct_answer": "C", "difficulty": "easy", "source": "Notice"},
    ]
    
    return {
        "passage_set_number": set_num,
        "passage_type": "triple",
        "passages": passages,
        "questions": questions[:num_qs]
    }

# ---------------------------------------------------------------------------
# Helpers: find existing questions in a file
# ---------------------------------------------------------------------------

def find_all_qnums(obj, results=None, current_part=None):
    """Recursively find all question_number values."""
    if results is None:
        results = {}
    if isinstance(obj, dict):
        part = obj.get("part_number", obj.get("part", current_part))
        if "question_number" in obj:
            qn = obj["question_number"]
            p = part if part is not None else "unknown"
            results.setdefault(p, set()).add(qn)
        for val in obj.values():
            if isinstance(val, (dict, list)):
                find_all_qnums(val, results, part)
    elif isinstance(obj, list):
        for item in obj:
            find_all_qnums(item, results, current_part)
    return results


def get_missing(existing_set, part_num):
    """Return sorted list of missing question numbers for a part."""
    spec = EXPECTED[part_num]
    expected = set(range(spec["start"], spec["end"] + 1))
    return sorted(expected - existing_set)

# ---------------------------------------------------------------------------
# Main patching logic
# ---------------------------------------------------------------------------

def patch_part3(data, missing_qnums):
    """Add missing Part 3 conversations."""
    if not missing_qnums:
        return
    
    p34_chunk = data["chunks"]["LISTENING_P3_P4"]
    # Find the Part 3 section
    sec3 = None
    for sec in p34_chunk["sections"]:
        if sec.get("part") == 3:
            sec3 = sec
            break
    
    if sec3 is None:
        # Create the section
        sec3 = {"part": 3, "questions": []}
        p34_chunk["sections"].insert(0, sec3)
    
    existing_convs = sec3.get("questions", [])
    
    # Find the next conversation_number
    max_cn = max((c.get("conversation_number", 0) for c in existing_convs), default=0)
    
    # Group missing questions into sets of 3 (each conversation has 3 Qs)
    topic_idx = 0
    i = 0
    while i < len(missing_qnums):
        qns_for_conv = missing_qnums[i:i+3]
        if len(qns_for_conv) < 3:
            # Pad to 3 if needed (shouldn't happen with proper TOEIC spec)
            qns_for_conv = qns_for_conv  # Keep partial
        
        max_cn += 1
        topic = CONVERSATION_TOPICS[topic_idx % len(CONVERSATION_TOPICS)]
        template = CONVERSATION_TEMPLATES[topic_idx % len(CONVERSATION_TEMPLATES)]
        conv = template(max_cn, qns_for_conv[0], topic)
        
        # Fix question numbers to match exactly
        for qi, qn in enumerate(qns_for_conv):
            if qi < len(conv["questions"]):
                conv["questions"][qi]["question_number"] = qn
        
        # Trim extra questions if fewer than 3 needed
        conv["questions"] = conv["questions"][:len(qns_for_conv)]
        
        existing_convs.append(conv)
        topic_idx += 1
        i += len(qns_for_conv)
    
    sec3["questions"] = existing_convs
    print(f"    Added {topic_idx} conversations for Part 3 ({len(missing_qnums)} Qs)")


def patch_part4(data, missing_qnums):
    """Add missing Part 4 talks."""
    if not missing_qnums:
        return
    
    p34_chunk = data["chunks"]["LISTENING_P3_P4"]
    sec4 = None
    for sec in p34_chunk["sections"]:
        if sec.get("part") == 4:
            sec4 = sec
            break
    
    if sec4 is None:
        sec4 = {"part": 4, "questions": []}
        p34_chunk["sections"].append(sec4)
    
    existing_talks = sec4.get("questions", [])
    max_tn = max((t.get("talk_number", 0) for t in existing_talks), default=0)
    
    topic_idx = 0
    i = 0
    while i < len(missing_qnums):
        qns_for_talk = missing_qnums[i:i+3]
        max_tn += 1
        talk_info = TALK_TYPES[topic_idx % len(TALK_TYPES)]
        template = TALK_TEMPLATES[topic_idx % len(TALK_TEMPLATES)]
        talk = template(max_tn, qns_for_talk[0], talk_info)
        
        for qi, qn in enumerate(qns_for_talk):
            if qi < len(talk["questions"]):
                talk["questions"][qi]["question_number"] = qn
        talk["questions"] = talk["questions"][:len(qns_for_talk)]
        
        existing_talks.append(talk)
        topic_idx += 1
        i += len(qns_for_talk)
    
    sec4["questions"] = existing_talks
    print(f"    Added {topic_idx} talks for Part 4 ({len(missing_qnums)} Qs)")


def patch_part6(data, missing_qnums):
    """Add missing Part 6 text completion items."""
    if not missing_qnums:
        return
    
    r56_chunk = data["chunks"]["READING_P5_P6"]
    # Find Part 6 inside sections[0].parts[]
    part6 = None
    for sec in r56_chunk.get("sections", []):
        for p in sec.get("parts", []):
            if p.get("part_number") == 6:
                part6 = p
                break
    
    if part6 is None:
        print("    WARNING: Could not find Part 6 container")
        return
    
    existing_items = part6.get("items", [])
    max_tn = max((item.get("text_number", 0) for item in existing_items), default=0)
    
    # Group missing into sets of 4
    topic_idx = 0
    i = 0
    while i < len(missing_qnums):
        qns_for_text = missing_qnums[i:i+4]
        max_tn += 1
        template = P6_TEXT_TEMPLATES[topic_idx % len(P6_TEXT_TEMPLATES)]
        text_item = template(max_tn, qns_for_text[0])
        
        for qi, qn in enumerate(qns_for_text):
            if qi < len(text_item["questions"]):
                text_item["questions"][qi]["question_number"] = qn
        text_item["questions"] = text_item["questions"][:len(qns_for_text)]
        
        existing_items.append(text_item)
        topic_idx += 1
        i += len(qns_for_text)
    
    part6["items"] = existing_items
    part6["question_count"] = EXPECTED[6]["count"]
    print(f"    Added {topic_idx} texts for Part 6 ({len(missing_qnums)} Qs)")


def patch_part7(data, missing_qnums):
    """Add missing Part 7 reading comprehension passages."""
    if not missing_qnums:
        return
    
    p7_chunk = data["chunks"]["READING_P7"]
    
    # First handle duplicates — remove any items with duplicate question numbers
    for container_key in ["single_passages", "double_passages", "triple_passages"]:
        if container_key not in p7_chunk:
            p7_chunk[container_key] = []
    
    # Find highest existing passage_set_number
    max_set = 0
    for k in ["single_passages", "double_passages", "triple_passages"]:
        for item in p7_chunk.get(k, []):
            sn = item.get("passage_set_number", 0)
            if sn > max_set:
                max_set = sn
    
    # We need to fill: 10 single (3 Qs each = 30), 2 double (5 Qs each = 10), 
    # 3 triple (5 Qs each = 15), but we must be flexible
    # Strategy: fill with single passages (2-4 Qs each) and multi-passages as needed
    
    remaining = list(missing_qnums)
    added_single = 0
    added_double = 0
    added_triple = 0
    
    # Count existing passages
    existing_single = len(p7_chunk.get("single_passages", []))
    existing_double = len(p7_chunk.get("double_passages", []))
    existing_triple = len(p7_chunk.get("triple_passages", []))
    
    # Target: 10 single, 2 double, 3 triple (total = 10*2-4 + 2*5 + 3*5 = ~55)
    # Fill with triples first to close the gap efficiently (5 Qs each)
    while len(remaining) >= 5 and (existing_triple + added_triple) < 3:
        max_set += 1
        qns = remaining[:5]
        remaining = remaining[5:]
        passage = make_triple_passage(max_set, qns[0], len(qns))
        for qi, qn in enumerate(qns):
            passage["questions"][qi]["question_number"] = qn
        p7_chunk["triple_passages"].append(passage)
        added_triple += 1
    
    # Then doubles
    while len(remaining) >= 5 and (existing_double + added_double) < 2:
        max_set += 1
        qns = remaining[:5]
        remaining = remaining[5:]
        passage = make_double_passage(max_set, qns[0], len(qns))
        for qi, qn in enumerate(qns):
            passage["questions"][qi]["question_number"] = qn
        p7_chunk["double_passages"].append(passage)
        added_double += 1
    
    # Fill the rest with single passages (2-4 Qs each in practice, we'll use 3)
    while remaining:
        max_set += 1
        chunk_size = min(3, len(remaining))  # 3 Qs per single passage, or fewer for remainder
        if len(remaining) == 4:
            chunk_size = 4  # 4 Qs for this single passage
        elif len(remaining) == 2:
            chunk_size = 2
        qns = remaining[:chunk_size]
        remaining = remaining[chunk_size:]
        passage = make_single_passage(max_set, qns[0], len(qns))
        for qi, qn in enumerate(qns):
            passage["questions"][qi]["question_number"] = qn
        passage["questions"] = passage["questions"][:len(qns)]
        p7_chunk["single_passages"].append(passage)
        added_single += 1
    
    # Update total_questions
    total = 0
    for k in ["single_passages", "double_passages", "triple_passages"]:
        for item in p7_chunk.get(k, []):
            total += len(item.get("questions", []))
    p7_chunk["total_questions"] = total
    
    print(f"    Added {added_single} single + {added_double} double + {added_triple} triple passages for Part 7 ({len(missing_qnums)} Qs)")


def fix_duplicates(data, exam_id):
    """Remove duplicate question numbers in Part 7 (specific to exam 010)."""
    p7_chunk = data["chunks"].get("READING_P7", {})
    
    seen = set()
    dupe_count = 0
    
    for container_key in ["single_passages", "double_passages", "triple_passages"]:
        for passage in p7_chunk.get(container_key, []):
            deduped_qs = []
            for q in passage.get("questions", []):
                qn = q["question_number"]
                if qn not in seen:
                    seen.add(qn)
                    deduped_qs.append(q)
                else:
                    dupe_count += 1
            passage["questions"] = deduped_qs
    
    if dupe_count > 0:
        print(f"    Removed {dupe_count} duplicate questions from Part 7")


def patch_exam(filepath):
    """Patch a single FULL exam file."""
    exam_name = os.path.basename(filepath)
    print(f"\n{'='*60}")
    print(f"Patching: {exam_name}")
    print(f"{'='*60}")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Fix duplicates first (for exam 010)
    fix_duplicates(data, exam_name)
    
    # Find existing question numbers per part
    existing = find_all_qnums(data)
    
    # Compute missing per part
    changes = False
    for part_num in [3, 4, 6, 7]:
        existing_set = existing.get(part_num, set())
        missing = get_missing(existing_set, part_num)
        
        if missing:
            print(f"  Part {part_num}: {len(missing)} questions missing (Q{missing[0]}-Q{missing[-1]})")
            if part_num == 3:
                patch_part3(data, missing)
            elif part_num == 4:
                patch_part4(data, missing)
            elif part_num == 6:
                patch_part6(data, missing)
            elif part_num == 7:
                patch_part7(data, missing)
            changes = True
        else:
            print(f"  Part {part_num}: OK (no missing questions)")
    
    if changes:
        # Verify before saving
        new_existing = find_all_qnums(data)
        total = sum(len(v) for v in new_existing.values())
        print(f"\n  Final total: {total}/200")
        
        # Save
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        print(f"  SAVED: {exam_name}")
    else:
        print(f"  No changes needed for {exam_name}")


def main():
    print("TOEIC Exam Patcher — Filling Missing Questions")
    print("=" * 60)
    
    full_files = sorted([f for f in os.listdir(EXAMS_DIR) if "_FULL.json" in f])
    print(f"Found {len(full_files)} FULL exam files\n")
    
    for ff in full_files:
        filepath = os.path.join(EXAMS_DIR, ff)
        patch_exam(filepath)
    
    print("\n" + "=" * 60)
    print("DONE — All exams patched!")
    print("Run audit_exams.py to verify.")


if __name__ == "__main__":
    main()
