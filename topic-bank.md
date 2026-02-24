# TOEIC L&R Topic Bank

## Purpose
This topic bank ensures consistent, non-repetitive content distribution across up to 100 mock exams. It provides the universe of topics, scenarios, and vocabulary from which all exam content is drawn.

## Official TOEIC Content Domains (from ETS)
The TOEIC test draws from these real-world contexts:

### 15 Core Domains

| # | Domain | Sub-scenarios | Priority |
|---|--------|--------------|----------|
| 1 | **Corporate Management** | Board meetings, strategy, mergers, restructuring, company announcements | HIGH |
| 2 | **Finance & Budgeting** | Quarterly reports, budgets, invoices, expenses, payroll, tax | HIGH |
| 3 | **Human Resources** | Hiring, onboarding, training, performance reviews, policies, benefits | HIGH |
| 4 | **Marketing & Sales** | Campaigns, product launches, surveys, CRM, advertising, branding | HIGH |
| 5 | **Manufacturing & QC** | Production lines, safety, quality control, supply chain, warehousing | MEDIUM |
| 6 | **Technology & IT** | Software updates, tech support, cybersecurity, server maintenance, web | MEDIUM |
| 7 | **Travel & Transportation** | Flights, hotels, car rentals, conferences abroad, expense reports | HIGH |
| 8 | **Dining & Entertainment** | Restaurant reservations, catering, team events, corporate dinners | MEDIUM |
| 9 | **Health & Wellness** | Insurance, fitness programs, medical appointments, workplace safety | MEDIUM |
| 10 | **Real Estate & Facilities** | Office moves, renovations, leases, maintenance, building management | MEDIUM |
| 11 | **Retail & Shopping** | Store operations, inventory, customer service, returns, displays | HIGH |
| 12 | **Media & Communications** | Press releases, newsletters, social media, public relations | MEDIUM |
| 13 | **Legal & Compliance** | Contracts, regulations, permits, intellectual property, disputes | LOW |
| 14 | **Education & Training** | Workshops, certifications, conference attendance, professional development | MEDIUM |
| 15 | **Environment & Sustainability** | Green initiatives, recycling programs, energy efficiency, CSR | LOW |

### Scenario Matrix (120+ base scenarios)

Each domain expands into 8-12 specific scenarios. Examples:

**Domain 1: Corporate Management**
1. Annual general meeting preparation
2. New CEO announcement
3. Office relocation planning
4. Quarterly earnings discussion
5. Branch opening/closing
6. Company policy update
7. Organizational restructuring memo
8. Stakeholder communication
9. Strategic partnership announcement
10. Anniversary celebration planning

**Domain 7: Travel & Transportation**
1. Flight booking and changes
2. Hotel reservation and complaints
3. Car rental process
4. Airport announcements
5. Train schedule inquiry
6. Conference travel planning
7. Travel expense reimbursement
8. Visa/documentation requirements
9. International shipping logistics
10. Taxi/ride service coordination

*(Full scenario lists for all 15 domains should be generated on first batch run)*

## Topic Distribution Rules

### Per-Exam Distribution
Each 200-question exam should cover:
- **Minimum 8 different domains** (out of 15)
- **Maximum 25% from any single domain** (≤50 questions)
- **HIGH priority domains** must appear in every exam
- **LOW priority domains** can rotate (appear in 40-60% of exams)

### Cross-Exam Repetition Control

**Level 1 — Domain rotation (exams 1-100):**
- Track domain usage per exam
- Ensure no domain appears in more than 70 of 100 exams
- LOW priority domains rotate in blocks of 10 exams

**Level 2 — Scenario deduplication (within each domain):**
- No identical scenario used in consecutive exams
- Same scenario can reappear after 5+ exam gap
- When reused, change: names, company, location, dates, specific numbers

**Level 3 — Content fingerprinting:**
- Hash key details of each generated item: (domain + scenario + key_noun + key_verb + correct_answer_concept)
- Flag any item with >80% similarity to a previously generated item
- If flagged: regenerate with different angle or context

### Variation Strategies (for recycled scenarios)

When the same scenario type is reused (e.g., "hotel reservation" in exam 5 and exam 45):

| Element | Exam 5 | Exam 45 |
|---------|--------|---------|
| **Character names** | Mr. Thompson | Ms. Nakamura |
| **Company** | Westfield Hotel | Harbor View Resort |
| **Location** | New York | Singapore |
| **Issue** | Room upgrade request | Check-in time change |
| **Numbers** | Room 412, 3 nights | Suite 8B, 5 nights |
| **Resolution** | Complimentary breakfast | Late check-out approved |

## Character Name Bank

### Names by Region (for diversity and realism)
Use realistic, non-stereotypical names. Rotate regions across exams.

**English-speaking:**
Sarah Mitchell, James Cooper, Emily Watson, David Park, Lisa Chen, Michael Torres

**European:**
Sophie Laurent, Marco Rossi, Anna Schmidt, Henrik Larsson, Elena Petrova

**Asian:**
Yuki Tanaka, Wei Zhang, Priya Sharma, Min-jun Kim, Thanh Nguyen

**Latin American:**
Carlos Mendoza, Ana Reyes, Gabriel Oliveira, María Fernández

**Middle Eastern/African:**
Omar Hassan, Fatima Al-Rashid, Kwame Asante, Nadia Benali

**RULES:**
- Never use names that are jokes, puns, or culturally insensitive
- Rotate name regions — don't cluster all Asian names in one exam
- Names must be clearly distinguishable within the same passage/conversation
- Use first + last name for formal contexts, first name only for casual

## Vocabulary Tier System

### Tier 1: Core TOEIC Vocabulary (appears in every exam)
appointment, conference, deadline, budget, invoice, schedule, department, supervisor, colleague, annual, quarterly, submit, approve, postpone, reschedule, available, confirm, register, attend, participate

### Tier 2: Business Vocabulary (appears in 80% of exams)
acquisition, revenue, compliance, warranty, negotiate, implement, allocate, initiative, benchmark, renovation, logistics, procurement, merger, outsource, subsidiary

### Tier 3: Extended Vocabulary (appears in 40-60% of exams, difficulty: hard)
amortization, diversification, arbitration, proprietary, contingency, remuneration, infrastructure, accreditation, depreciation, indemnity

### Vocabulary Rotation
- Each exam: 60% Tier 1 + 30% Tier 2 + 10% Tier 3
- Track which Tier 3 words have been used and rotate

## Difficulty Curves Across 100 Exams

All 100 exams should maintain the same difficulty profile:
- 30% Easy / 50% Medium / 20% Hard

This ensures any exam can be used at any point in a student's preparation without needing to sequence exams by difficulty.

## Content Registry Schema

For batch generation, maintain this registry:

```json
{
  "exam_id": "TOEIC-LR-042",
  "domains_used": ["corporate", "travel", "retail", "HR", "finance", "tech", "dining", "health"],
  "scenarios_used": [
    {"domain": "travel", "scenario": "flight_booking_change", "last_used_in": "TOEIC-LR-037"},
    {"domain": "HR", "scenario": "new_employee_onboarding", "last_used_in": "TOEIC-LR-035"}
  ],
  "names_used": ["Sarah Mitchell", "Wei Zhang", "Marco Rossi"],
  "tier3_vocabulary_used": ["contingency", "procurement"],
  "content_hashes": ["a1b2c3...", "d4e5f6..."]
}
```
