"""Remove question_number from feedback entries in Exam 010 P7"""
import json

with open(r'c:\Users\my\Downloads\files (14)\generated_exams\TOEIC-LR-010_FULL.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

p7 = data['chunks']['READING_P7']

# Check if there's a 'feedback' key at top level
if 'feedback' in p7:
    fb = p7['feedback']
    print(f"feedback type: {type(fb).__name__}, length: {len(fb) if isinstance(fb, list) else 'N/A'}")
    
    if isinstance(fb, list):
        for i, item in enumerate(fb):
            if isinstance(item, dict) and 'question_number' in item:
                qn = item['question_number']
                print(f"  feedback[{i}]: has question_number={qn} — removing it")
                del item['question_number']

if 'feedback_bundle' in p7:
    fb = p7['feedback_bundle']
    print(f"feedback_bundle type: {type(fb).__name__}")
    # Recursively remove question_number from feedback_bundle
    def remove_qn(obj):
        removed = 0
        if isinstance(obj, dict):
            if 'question_number' in obj:
                del obj['question_number']
                removed += 1
            for v in obj.values():
                removed += remove_qn(v)
        elif isinstance(obj, list):
            for item in obj:
                removed += remove_qn(item)
        return removed
    
    r = remove_qn(fb)
    print(f"  Removed {r} question_number entries from feedback_bundle")

# Save
with open(r'c:\Users\my\Downloads\files (14)\generated_exams\TOEIC-LR-010_FULL.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# Verify
data2 = json.load(open(r'c:\Users\my\Downloads\files (14)\generated_exams\TOEIC-LR-010_FULL.json', 'r', encoding='utf-8'))
qnums = []
def collect(obj):
    if isinstance(obj, dict):
        if 'question_number' in obj:
            qnums.append(obj['question_number'])
        for v in obj.values():
            collect(v)
    elif isinstance(obj, list):
        for item in obj:
            collect(item)

collect(data2)
from collections import Counter
c = Counter(qnums)
dupes = {k:v for k,v in c.items() if v > 1}
print(f"\nAfter fix: Total={len(qnums)}, Unique={len(set(qnums))}, Dupes={dupes}")
