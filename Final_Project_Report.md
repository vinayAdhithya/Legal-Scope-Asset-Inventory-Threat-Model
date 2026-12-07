# Final Project Report — CyberSec Training Lab

**Report ID:** RPT-001  
**Classification:** Internal — Confidential — Training Use Only  
**Status:** DRAFT — Pending Owner Review  
**Assessor:** Security Intern (Training Assessment)  
**Report Date:** 2024-10-29  
**Assessment Period:** [TO BE COMPLETED]

---

## Executive Summary

This report documents the findings from the authorized security assessment of the CyberSec Training Lab environment. The assessment was conducted as part of a cybersecurity internship training exercise to demonstrate professional security assessment methodology.

**Important Note:** All findings relate to **intentionally vulnerable components** designed for educational demonstration. **No real systems were tested.** All data is synthetic and fictional. This report is a training deliverable.

### Key Statistics

| Category         | Count |
|------------------|-------|
| Assets Assessed  | 5 (1 out of scope) |
| Threats Identified| 12 |
| Critical Findings | 2 |
| High Findings     | 2 |
| Medium Findings   | 1 |
| Evidence Items    | 5 |

---

## Findings Summary

### 🔴 FND-001 — Weak Authentication: Default Credentials
**Severity:** Critical | **CVSS:** 9.8 | **Asset:** Lab Authentication Module  
**Description:** The intentionally vulnerable lab login accepts fictional default credentials (admin/admin) with no rate limiting, MFA, or account lockout.  
**Evidence:** EVD-001 — Screenshot of successful admin login  
**Recommendation:** Hash passwords with bcrypt/argon2. Enforce MFA. Implement rate limiting and account lockout after failed attempts.

---

### 🔴 FND-002 — SQL Injection: Unsanitised Search Parameter
**Severity:** Critical | **CVSS:** 9.0 | **Asset:** SQLite Training Database  
**Description:** The `/vuln-lab/search` endpoint concatenates user input directly into SQL queries, allowing extraction of all fictional database records.  
**Evidence:** EVD-002 — HTTP log showing injection payload  
**Recommendation:** Use parameterised queries or ORM exclusively. Never concatenate user input into SQL strings.

---

### 🟠 FND-003 — Broken Object Level Authorization (IDOR)
**Severity:** High | **CVSS:** 7.5 | **Asset:** Vulnerable Lab User Profile Page  
**Description:** Profile IDs are sequential integers with no server-side authorization check. Any authenticated fictional user can access any other fictional user's profile.  
**Evidence:** EVD-003 — HTTP log showing cross-user profile access  
**Recommendation:** Implement server-side BOLA checks. Verify session user matches requested resource on every request.

---

### 🟠 FND-004 — Reflected Cross-Site Scripting (XSS)
**Severity:** High | **CVSS:** 7.2 | **Asset:** TrainingLab Web Application  
**Description:** The fictional comment input field reflects user-supplied input without HTML encoding, enabling script injection.  
**Evidence:** EVD-004 — Browser screenshot showing alert() execution  
**Recommendation:** Enable auto-escaping (Jinja2), implement Content Security Policy (CSP), validate and sanitise all user input.

---

### 🟡 FND-005 — Information Disclosure: Verbose Server Headers
**Severity:** Medium | **CVSS:** 5.3 | **Asset:** Lab API Endpoint  
**Description:** HTTP response headers expose the framework name and version (`Server: Werkzeug/3.0.4 Python/3.11`). API responses include excessive internal fields.  
**Evidence:** EVD-005 — HTTP response log  
**Recommendation:** Remove or suppress verbose server headers. Implement explicit API response schemas using allow-lists.

---

## Recommendations (Priority Order)

1. **[Critical]** Implement parameterised queries throughout all database interactions
2. **[Critical]** Hash passwords with bcrypt/argon2. Enforce MFA and rate limiting
3. **[High]** Implement server-side BOLA/IDOR checks on every resource endpoint
4. **[High]** Enable output encoding (Jinja2) and Content Security Policy
5. **[Medium]** Suppress verbose error messages and server headers
6. **[General]** Implement comprehensive audit logging for all authentication and admin events
7. **[General]** Enforce role-based access control (RBAC) on all administrative routes

---

## Authorization Statement

> This report is a training deliverable and does not constitute a formal security audit of any real system.  
> All testing was conducted on the localhost training environment (127.0.0.1) only.  
> No external targets, real user data, or production systems were involved.

### Sign-off (BLANK — Pending Authorization)

| Role       | Name                  | Signature                | Date    |
|------------|-----------------------|--------------------------|---------|
| Assessor   | [TO BE COMPLETED]     | ____________________     | _______ |
| Reviewer   | [TO BE COMPLETED]     | ____________________     | _______ |
| Lab Owner  | [TO BE COMPLETED]     | ____________________     | _______ |

---

*CyberSec Training Lab — Final Project Report v1.0 — Training Environment Only*
