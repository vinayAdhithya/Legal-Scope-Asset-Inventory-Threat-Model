# Risk Assessment — CyberSec Training Lab

**Classification:** Internal — Training Use Only  
**Version:** 1.0 | **Date:** 2024-10-01 | **Status:** Draft

---

## 1. Risk Scoring Methodology

Risk is calculated as:

**Risk Score = Likelihood × Impact**

| Score Range | Rating   | Color    | Action Required                        |
|-------------|----------|----------|----------------------------------------|
| 20–25       | Critical | 🔴 Red   | Immediate mitigation required          |
| 15–19       | High     | 🟠 Orange| Mitigation required before go-live     |
| 8–14        | Medium   | 🟡 Yellow| Mitigation planned within sprint       |
| 1–7         | Low      | 🟢 Green | Accepted risk or low-priority fix      |

### Likelihood Scale (1–5)
| Value | Descriptor   | Frequency                     |
|-------|-------------|-------------------------------|
| 5     | Almost Certain | Daily / multiple times/week |
| 4     | Likely       | Weekly                        |
| 3     | Possible     | Monthly                       |
| 2     | Unlikely     | Quarterly                     |
| 1     | Rare         | Annually or less              |

### Impact Scale (1–5)
| Value | Descriptor   | Effect                                     |
|-------|-----------  |--------------------------------------------|
| 5     | Catastrophic | Complete system/data compromise           |
| 4     | Major        | Significant data breach or system damage  |
| 3     | Moderate     | Partial data exposure or service impact   |
| 2     | Minor        | Limited data exposure or minor disruption |
| 1     | Negligible   | Minimal impact, easily recoverable        |

---

## 2. Risk Register Summary

| Threat ID | Category              | Likelihood | Impact | Score | Rating   |
|-----------|-----------------------|-----------|--------|-------|----------|
| THR-001   | Spoofing              | 4         | 4      | 16    | 🟠 High  |
| THR-002   | Spoofing              | 3         | 3      | 9     | 🟡 Medium|
| THR-003   | Tampering             | 5         | 5      | 25    | 🔴 Critical|
| THR-004   | Tampering             | 4         | 4      | 16    | 🟠 High  |
| THR-005   | Repudiation           | 3         | 3      | 9     | 🟡 Medium|
| THR-006   | Information Disclosure| 4         | 3      | 12    | 🟡 Medium|
| THR-007   | Information Disclosure| 3         | 2      | 6     | 🟢 Low   |
| THR-008   | Denial of Service     | 2         | 4      | 8     | 🟡 Medium|
| THR-009   | Denial of Service     | 2         | 3      | 6     | 🟢 Low   |
| THR-010   | Elevation of Privilege| 5         | 4      | 20    | 🔴 Critical|
| THR-011   | Elevation of Privilege| 3         | 5      | 15    | 🟠 High  |
| THR-012   | Elevation of Privilege| 4         | 5      | 20    | 🔴 Critical|

---

## 3. Risk Distribution

| Rating   | Count | Percentage |
|----------|-------|------------|
| Critical | 3     | 25%        |
| High     | 3     | 25%        |
| Medium   | 4     | 33%        |
| Low      | 2     | 17%        |
| **Total**| **12**| **100%**   |

---

## 4. Top Priority Risks

### 🔴 THR-003 — SQL Injection (Score: 25 — Critical)
- **Asset:** SQLite Training Database
- **Finding:** Unsanitised user input concatenated into SQL queries
- **Fix:** Parameterised queries, ORM enforcement, input validation

### 🔴 THR-010 — IDOR/BOLA (Score: 20 — Critical)  
- **Asset:** Vulnerable Lab User Profile Page
- **Finding:** No server-side authorization check on profile endpoint
- **Fix:** Server-side BOLA checks on every resource access

### 🔴 THR-012 — Missing Function-Level AC (Score: 20 — Critical)
- **Asset:** TrainingLab Web Application
- **Finding:** Admin endpoints accessible without role verification
- **Fix:** RBAC on all routes, server-side role enforcement

---

## 5. Risk Treatment Options

| Option          | Description                                           |
|-----------------|-------------------------------------------------------|
| **Mitigate**    | Implement controls to reduce likelihood/impact        |
| **Accept**      | Document risk, accept as within tolerance             |
| **Transfer**    | Use insurance, vendor SLA, or third-party control     |
| **Avoid**       | Remove the activity or component causing the risk     |

**All training lab risks are treated as "Mitigate" for educational demonstration purposes.**

---

*All risks described relate to the intentionally vulnerable training lab on localhost. No real systems are assessed.*
