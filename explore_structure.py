import json

f = open(r'c:\Users\my\Downloads\files (14)\generated_exams\TOEIC-LR-002_FULL.json', 'r', encoding='utf-8')
d = json.load(f)
f.close()

out = []

# P3/P4 structure
p34 = d['chunks']['LISTENING_P3_P4']
out.append("=== LISTENING_P3_P4 ===")
for si, sec in enumerate(p34['sections']):
    out.append(f"Section {si}: part={sec.get('part')}, keys={list(sec.keys())}")
    qs = sec.get('questions', [])
    out.append(f"  questions count: {len(qs)}")
    if qs:
        out.append(f"  q[0] keys: {sorted(qs[0].keys())}")
        out.append(f"  q[0] part: {qs[0].get('part_number', qs[0].get('part', '?'))}")
        # Check if conversations or individual questions
        if 'conversation_script' in qs[0]:
            out.append(f"  Type: conversation")
            out.append(f"  q[0] speaker_count: {qs[0].get('speaker_count')}")
            out.append(f"  q[0] has questions sub-array: {'questions' in qs[0]}")
            if 'questions' in qs[0]:
                out.append(f"  q[0].questions count: {len(qs[0]['questions'])}")
                out.append(f"  q[0].questions[0] keys: {sorted(qs[0]['questions'][0].keys())}")
        elif 'talk_script' in qs[0]:
            out.append(f"  Type: talk")
            if 'questions' in qs[0]:
                out.append(f"  q[0].questions count: {len(qs[0]['questions'])}")
                out.append(f"  q[0].questions[0] keys: {sorted(qs[0]['questions'][0].keys())}")

# P7 structure
p7 = d['chunks']['READING_P7']
out.append("\n=== READING_P7 ===")
out.append(f"Top keys: {list(p7.keys())}")
for k in ['single_passages', 'double_passages', 'triple_passages']:
    if k in p7:
        items = p7[k]
        out.append(f"\n  {k}: count={len(items)}")
        if items:
            out.append(f"  item[0] keys: {sorted(items[0].keys())}")
            if 'questions' in items[0]:
                out.append(f"  item[0].questions count: {len(items[0]['questions'])}")
                out.append(f"  item[0].questions[0] keys: {sorted(items[0]['questions'][0].keys())}")
            if 'passages' in items[0]:
                out.append(f"  item[0].passages count: {len(items[0]['passages'])}")
                out.append(f"  item[0].passages[0] keys: {sorted(items[0]['passages'][0].keys())}")

# Also dump one real Part 3 conversation and one Part 7 passage for reference
out.append("\n\n=== SAMPLE Part 3 conversation (first item) ===")
sec3 = p34['sections'][0]
out.append(json.dumps(sec3['questions'][0], indent=2)[:2000])

out.append("\n\n=== SAMPLE Part 4 talk (first item) ===")
sec4 = p34['sections'][1]
out.append(json.dumps(sec4['questions'][0], indent=2)[:2000])

out.append("\n\n=== SAMPLE Part 7 single passage (first item) ===")
sp = p7['single_passages'][0]
out.append(json.dumps(sp, indent=2)[:2000])

report = '\n'.join(out)
with open(r'c:\Users\my\Downloads\files (14)\structure_report2.txt', 'w', encoding='utf-8') as f:
    f.write(report)
print("Done, saved to structure_report2.txt")
