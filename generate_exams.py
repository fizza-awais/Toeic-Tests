"""
TOEIC L&R Exam Generator — OpenAI API Batch Script (Async/Fast)
Generates 10 complete TOEIC exams (200 questions each) using GPT-4o.
Each exam splits into 4 parallel API calls to stay within 16K token limit.

Usage:
  1. Install: pip install openai python-dotenv
  2. Put your key in .env file: OPENAI_API_KEY=sk-...
  3. Run: python generate_exams.py
"""

import asyncio
import json
import os
from pathlib import Path
from datetime import datetime, timezone
from dotenv import load_dotenv
from openai import AsyncOpenAI

# Load API key from .env file
load_dotenv()

# ─── CONFIGURATION ───────────────────────────────────────────────
NUM_EXAMS = 10                    # Number of exams to generate (1-100)
MODEL = "gpt-4o"                  # or "gpt-4o-mini" for cheaper/faster
MAX_TOKENS = 16000                # Max output tokens per call (gpt-4o limit: 16384)
OUTPUT_DIR = Path("generated_exams")
SKILL_DIR = Path(".")             # Directory containing the .md files
PARALLEL_EXAMS = 2                # How many exams to generate at the same time
# ─────────────────────────────────────────────────────────────────

# 4 chunks per exam to stay within token limits
CHUNKS = [
    {
        "name": "LISTENING_P1_P2",
        "label": "🎧 Part 1-2",
        "prompt": """Generate TOEIC L&R Listening Parts 1 and 2 ONLY.
Exam ID: {exam_id}.
- Part 1: Photographs — exactly 6 questions (Q1-Q6), A-D choices, with image descriptions and audio scripts.
- Part 2: Question-Response — exactly 25 questions (Q7-Q31), A-C choices (3 choices only), with audio scripts.
Total: 31 questions. Include feedback for all items.
Difficulty: 30% easy, 50% medium, 20% hard.
Minimum 5 topic domains.
Output: structured JSON only, no extra text."""
    },
    {
        "name": "LISTENING_P3_P4",
        "label": "🎧 Part 3-4",
        "prompt": """Generate TOEIC L&R Listening Parts 3 and 4 ONLY.
Exam ID: {exam_id}.
- Part 3: Conversations — exactly 39 questions (Q32-Q70), 13 conversations × 3 questions each, include 2-3 with graphics.
- Part 4: Talks — exactly 30 questions (Q71-Q100), 10 talks × 3 questions each, include 2-3 with graphics.
Total: 69 questions. Include full conversation/talk scripts and feedback for all items.
Difficulty: 30% easy, 50% medium, 20% hard.
Minimum 6 topic domains.
Output: structured JSON only, no extra text."""
    },
    {
        "name": "READING_P5_P6",
        "label": "📖 Part 5-6",
        "prompt": """Generate TOEIC L&R Reading Parts 5 and 6 ONLY.
Exam ID: {exam_id}.
- Part 5: Incomplete Sentences — exactly 30 questions (Q101-Q130), A-D choices.
- Part 6: Text Completion — exactly 16 questions (Q131-Q146), 4 texts × 4 blanks each. Each text must have exactly 1 sentence-insertion blank.
Total: 46 questions. Include feedback for all items.
Difficulty: 30% easy, 50% medium, 20% hard.
Minimum 6 topic domains.
Output: structured JSON only, no extra text."""
    },
    {
        "name": "READING_P7",
        "label": "📖 Part 7",
        "prompt": """Generate TOEIC L&R Reading Part 7 ONLY.
Exam ID: {exam_id}.
- Part 7: Reading Comprehension — exactly 54 questions (Q147-Q200).
  - Single passages: 10 sets totaling 29 questions.
  - Double passages: 2 sets × 5 questions = 10 questions.
  - Triple passages: 3 sets × 5 questions = 15 questions.
Total: 54 questions. Include full passage texts and feedback for all items.
Difficulty: 30% easy, 50% medium, 20% hard.
Minimum 6 topic domains.
Output: structured JSON only, no extra text."""
    },
]


def load_skill_files() -> str:
    """Load all 12 skill .md files as the system prompt."""
    files = [
        "SKILL.md", "part1-photographs.md", "part2-question-response.md",
        "part3-conversations.md", "part4-talks.md", "part5-incomplete-sentences.md",
        "part6-text-completion.md", "part7-reading-comprehension.md",
        "audioscript-system.md", "feedback-system.md", "topic-bank.md",
        "anti-hallucination-rules.md",
    ]
    contents = []
    for f in files:
        path = SKILL_DIR / f
        if path.exists():
            contents.append(f"# === {f} ===\n\n{path.read_text(encoding='utf-8')}")
            print(f"  ✓ {f}")
        else:
            print(f"  ✗ WARNING: {f} not found!")
    return "\n\n---\n\n".join(contents)


def save_json(path: Path, data: dict):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def parse_response(text: str, exam_id: str, chunk_name: str) -> dict:
    """Parse JSON from API response with fallback handling."""
    try:
        return json.loads(text.strip())
    except json.JSONDecodeError:
        pass
    for delimiter in ["```json", "```"]:
        if delimiter in text:
            try:
                json_str = text.split(delimiter, 1)[1].split("```", 1)[0]
                return json.loads(json_str.strip())
            except (json.JSONDecodeError, IndexError):
                pass
    raw_path = OUTPUT_DIR / f"{exam_id}_{chunk_name}_RAW.txt"
    raw_path.write_text(text, encoding='utf-8')
    print(f"  ⚠ {exam_id} {chunk_name}: JSON parse failed → {raw_path.name}")
    return {"raw_response": text, "parse_error": True}


async def generate_chunk(client: AsyncOpenAI, system_prompt: str, exam_id: str, chunk: dict) -> dict:
    """Generate one chunk of an exam."""
    prompt = chunk["prompt"].format(exam_id=exam_id)
    print(f"  {chunk['label']} {exam_id} — calling API...")

    response = await client.chat.completions.create(
        model=MODEL,
        max_tokens=MAX_TOKENS,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.8,
    )

    text = response.choices[0].message.content
    data = parse_response(text, exam_id, chunk["name"])

    path = OUTPUT_DIR / f"{exam_id}_{chunk['name']}.json"
    save_json(path, data)
    print(f"  ✅ {chunk['label']} {exam_id} — done → {path.name}")
    return data


async def generate_one_exam(client: AsyncOpenAI, system_prompt: str, exam_num: int) -> dict:
    """Generate one complete exam (all 4 chunks in parallel)."""
    exam_id = f"TOEIC-LR-{exam_num:03d}"
    print(f"\n{'='*50}")
    print(f"📝 Exam {exam_num}/{NUM_EXAMS}: {exam_id}")
    print(f"{'='*50}")

    # Run ALL 4 chunks at the same time
    results = await asyncio.gather(
        *[generate_chunk(client, system_prompt, exam_id, chunk) for chunk in CHUNKS]
    )

    # Merge into full exam
    full_exam = {
        "exam_id": exam_id,
        "exam_type": "TOEIC_LISTENING_READING",
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "total_questions": 200,
        "chunks": {
            CHUNKS[i]["name"]: results[i] for i in range(len(CHUNKS))
        },
        "metadata": {
            "model": MODEL,
            "difficulty_distribution": {"easy": 0.30, "medium": 0.50, "hard": 0.20}
        }
    }
    full_path = OUTPUT_DIR / f"{exam_id}_FULL.json"
    save_json(full_path, full_exam)
    print(f"  🎉 {exam_id} COMPLETE → {full_path.name}")
    return full_exam


async def main():
    if not os.environ.get("OPENAI_API_KEY"):
        print("=" * 60)
        print("ERROR: OPENAI_API_KEY not set!")
        print("Put your key in .env file: OPENAI_API_KEY=sk-...")
        print("=" * 60)
        return

    OUTPUT_DIR.mkdir(exist_ok=True)
    client = AsyncOpenAI()

    print("\n📚 Loading skill files...")
    system_prompt = load_skill_files()
    print(f"  Total: {len(system_prompt):,} chars\n")

    start_time = datetime.now()
    print(f"🚀 Generating {NUM_EXAMS} exams using {MODEL}")
    print(f"   {PARALLEL_EXAMS} exams at a time × 4 chunks each = {PARALLEL_EXAMS * 4} parallel API calls")
    print(f"   Max tokens per call: {MAX_TOKENS}\n")

    # Process exams in batches
    for batch_start in range(1, NUM_EXAMS + 1, PARALLEL_EXAMS):
        batch_end = min(batch_start + PARALLEL_EXAMS, NUM_EXAMS + 1)
        batch = range(batch_start, batch_end)
        await asyncio.gather(
            *[generate_one_exam(client, system_prompt, i) for i in batch]
        )

    elapsed = datetime.now() - start_time
    print(f"\n{'='*50}")
    print(f"🎉 ALL DONE!")
    print(f"{'='*50}")
    print(f"Generated: {NUM_EXAMS} exams ({NUM_EXAMS * 200:,} questions)")
    print(f"Time: {elapsed.total_seconds() / 60:.1f} minutes")
    print(f"Output: {OUTPUT_DIR.resolve()}")


if __name__ == "__main__":
    asyncio.run(main())
