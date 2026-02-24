import json
import os
import sys

EXAMS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "generated_exams")
REPORT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "audit_report.txt")

EXPECTED = {
    1: {"count": 6, "start": 1, "end": 6, "name": "Photographs"},
    2: {"count": 25, "start": 7, "end": 31, "name": "Question-Response"},
    3: {"count": 39, "start": 32, "end": 70, "name": "Conversations"},
    4: {"count": 30, "start": 71, "end": 100, "name": "Talks"},
    5: {"count": 30, "start": 101, "end": 130, "name": "Incomplete Sentences"},
    6: {"count": 16, "start": 131, "end": 146, "name": "Text Completion"},
    7: {"count": 54, "start": 147, "end": 200, "name": "Reading Comprehension"},
}

def find_all_question_numbers(obj, results=None, current_part=None):
    if results is None:
        results = {}
    if isinstance(obj, dict):
        part = obj.get("part_number", obj.get("part", current_part))
        if "question_number" in obj:
            qn = obj["question_number"]
            p = part if part is not None else "unknown"
            results.setdefault(p, []).append(qn)
        for key, val in obj.items():
            if isinstance(val, (dict, list)):
                find_all_question_numbers(val, results, part)
    elif isinstance(obj, list):
        for item in obj:
            find_all_question_numbers(item, results, current_part)
    return results

def analyze_file(filepath):
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception as e:
        return {"error": str(e)}
    return find_all_question_numbers(data)

def check_numbering(q_numbers, part_num):
    issues = []
    spec = EXPECTED.get(part_num)
    if not spec:
        return [f"Unknown part number: {part_num}"]
    sorted_q = sorted(set(q_numbers))
    if not sorted_q:
        return ["NO QUESTIONS FOUND"]
    
    actual_count = len(q_numbers)
    unique_count = len(sorted_q)
    expected_start = spec["start"]
    expected_end = spec["end"]
    expected_count = spec["count"]
    
    if actual_count != unique_count:
        dupes = sorted(set(q for q in q_numbers if q_numbers.count(q) > 1))
        issues.append(f"DUPLICATES: {dupes}")
    if unique_count != expected_count:
        issues.append(f"Count: {unique_count} (expected {expected_count})")
    if sorted_q[0] != expected_start:
        issues.append(f"Starts at Q{sorted_q[0]} (expected Q{expected_start})")
    if sorted_q[-1] != expected_end:
        issues.append(f"Ends at Q{sorted_q[-1]} (expected Q{expected_end})")
    
    expected_set = set(range(expected_start, expected_end + 1))
    actual_set = set(sorted_q)
    missing = sorted(expected_set - actual_set)
    extra = sorted(actual_set - expected_set)
    if missing:
        issues.append(f"Missing Qs: {missing}")
    if extra:
        issues.append(f"Extra Qs: {extra}")
    return issues

def main():
    out = []
    def p(s=""):
        out.append(s)
    
    files = sorted(os.listdir(EXAMS_DIR))
    full_files = [f for f in files if "_FULL.json" in f]
    part_files = [f for f in files if f.endswith(".json") and "_FULL.json" not in f]
    other_files = [f for f in files if not f.endswith(".json")]
    
    p("=" * 80)
    p("TOEIC EXAM AUDIT REPORT")
    p("=" * 80)
    p(f"Total files: {len(files)}  |  FULL: {len(full_files)}  |  Parts: {len(part_files)}  |  Other: {len(other_files)}")
    if other_files:
        p(f"Non-JSON files: {other_files}")
    
    exams = {}
    for f in files:
        exam_id = f.split("_")[0]
        exams.setdefault(exam_id, []).append(f)
    
    all_issues = []
    
    p("\n" + "=" * 80)
    p("FULL EXAM ANALYSIS")
    p("=" * 80)
    
    for full_file in sorted(full_files):
        filepath = os.path.join(EXAMS_DIR, full_file)
        p(f"\n--- {full_file} ---")
        
        result = analyze_file(filepath)
        if "error" in result:
            p(f"  ERROR: {result['error']}")
            all_issues.append((full_file, f"Parse error"))
            continue
        
        total_questions = 0
        for part_num in sorted(k for k in result.keys() if k != "unknown"):
            q_nums = result[part_num]
            sorted_q = sorted(q_nums)
            spec = EXPECTED.get(part_num, {})
            part_name = spec.get("name", "?")
            p(f"  Part {part_num} ({part_name}): {len(q_nums)} Qs, Q{sorted_q[0]}-Q{sorted_q[-1]}")
            total_questions += len(q_nums)
            
            issues = check_numbering(q_nums, part_num)
            if issues:
                for issue in issues:
                    p(f"    >> {issue}")
                    all_issues.append((full_file, f"Part {part_num}: {issue}"))
            else:
                p(f"    OK")
        
        if "unknown" in result:
            p(f"  UNKNOWN PART: {len(result['unknown'])} Qs: {sorted(result['unknown'])}")
            all_issues.append((full_file, f"{len(result['unknown'])} questions with unknown part"))
            total_questions += len(result["unknown"])
        
        missing_parts = set(EXPECTED.keys()) - set(k for k in result.keys() if k != "unknown")
        if missing_parts:
            names = [f"Part {pp} ({EXPECTED[pp]['name']})" for pp in sorted(missing_parts)]
            p(f"  MISSING PARTS: {', '.join(names)}")
            all_issues.append((full_file, f"Missing: {', '.join(names)}"))
        
        p(f"  TOTAL: {total_questions}/200")
        if total_questions != 200:
            all_issues.append((full_file, f"Total: {total_questions} (expected 200)"))
    
    p("\n" + "=" * 80)
    p("PART FILES ANALYSIS")
    p("=" * 80)
    
    for part_file in sorted(part_files):
        filepath = os.path.join(EXAMS_DIR, part_file)
        result = analyze_file(filepath)
        
        if "error" in result:
            p(f"  ERROR {part_file}: {result['error']}")
            all_issues.append((part_file, f"Parse error"))
            continue
        
        total_q = sum(len(v) for v in result.values())
        file_issues = []
        for part_num in sorted(k for k in result.keys() if k != "unknown"):
            q_nums = result[part_num]
            sorted_q = sorted(q_nums)
            issues = check_numbering(q_nums, part_num)
            status = "OK" if not issues else "ISSUE"
            p(f"  {part_file}: P{part_num}={len(q_nums)}Qs (Q{sorted_q[0]}-Q{sorted_q[-1]}) {status}")
            for issue in issues:
                p(f"    >> {issue}")
                file_issues.append(issue)
                all_issues.append((part_file, f"Part {part_num}: {issue}"))
    
    p("\n" + "=" * 80)
    p("REDUNDANCY CHECK")
    p("=" * 80)
    
    for exam_id in sorted(exams.keys()):
        exam_files = exams[exam_id]
        has_full = any("_FULL.json" in f for f in exam_files)
        parts_only = [f for f in exam_files if f.endswith(".json") and "_FULL.json" not in f]
        non_json = [f for f in exam_files if not f.endswith(".json")]
        
        parts_info = f" + {len(parts_only)} parts" if parts_only else ""
        non_json_info = f" + {len(non_json)} non-JSON" if non_json else ""
        full_info = "FULL" if has_full else "NO FULL"
        
        if has_full and parts_only:
            full_path = os.path.join(EXAMS_DIR, f"{exam_id}_FULL.json")
            full_result = analyze_file(full_path)
            full_qs = set()
            for v in full_result.values():
                if isinstance(v, list):
                    full_qs.update(v)
            
            all_subset = True
            for pf in parts_only:
                pf_result = analyze_file(os.path.join(EXAMS_DIR, pf))
                pf_qs = set()
                for v in pf_result.values():
                    if isinstance(v, list):
                        pf_qs.update(v)
                if not pf_qs.issubset(full_qs):
                    all_subset = False
                    extra = pf_qs - full_qs
                    p(f"  {exam_id}: {pf} has {len(extra)} UNIQUE Qs NOT in FULL: {sorted(extra)}")
            
            if all_subset:
                p(f"  {exam_id}: {full_info}{parts_info} -> Parts are subsets of FULL (REDUNDANT, can remove parts)")
        elif has_full:
            p(f"  {exam_id}: {full_info} only")
        else:
            p(f"  {exam_id}: Parts only, no FULL file")
        
        if non_json:
            p(f"    Non-JSON: {non_json}")
    
    p("\n" + "=" * 80)
    p(f"TOTAL ISSUES: {len(all_issues)}")
    p("=" * 80)
    for fname, issue in all_issues:
        p(f"  {fname}: {issue}")
    
    report = "\n".join(out)
    print(report)
    
    with open(REPORT_FILE, 'w', encoding='utf-8') as f:
        f.write(report)
    print(f"\nReport saved to: {REPORT_FILE}")

if __name__ == "__main__":
    main()
