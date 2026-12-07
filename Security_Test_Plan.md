# Security Test Plan — CyberSec Training Lab

**Classification:** Internal — Confidential — Training Use Only  
**Version:** 1.0 | **Date:** 2024-10-01  
**Status:** PROPOSED — Pending Authorization

> **All tests require written authorization before execution.**  
> Authorization status is tracked in the dashboard at `/tests`.

---

## Test Plan Overview

| Field             | Value                                    |
|-------------------|------------------------------------------|
| Environment       | Local Training Lab (127.0.0.1)           |
| Testing Approach  | Manual, controlled, educational          |
| Automation        | None — manual testing only               |
| Real Attacks      | NONE — training demonstrations only      |
| Authorization     | PENDING — required before any execution  |

---

## Test Register

### TST-001 — Weak Authentication Testing
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | Lab Authentication Module (AST-003)                           |
| Owner             | Lab Administrator (Fictional)                                 |
| Authorization     | ⏳ Pending Written Authorization                               |
| Risk              | Critical                                                       |
| Technique         | Manual credential testing with fictional test accounts only    |
| Expected Evidence | Screenshot of login; HTTP request/response logs               |
| Stop Condition    | Stop if real user data encountered or app becomes unresponsive|
| Execution         | 🔒 LOCKED                                                      |

### TST-002 — SQL Injection Testing
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | SQLite Training Database (AST-002)                            |
| Owner             | Lab Administrator (Fictional)                                 |
| Authorization     | ⏳ Pending Written Authorization                               |
| Risk              | High                                                           |
| Technique         | Manual payload testing on /vuln-lab/search ONLY               |
| Expected Evidence | HTTP request with injection payload; DB response              |
| Stop Condition    | Stop if real data returned or DB becomes unrecoverable        |
| Execution         | 🔒 LOCKED                                                      |

### TST-003 — IDOR/BOLA Testing
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | Vulnerable Lab User Profile Page (AST-005)                   |
| Owner             | Security Team Lead (Fictional)                                |
| Authorization     | ⏳ Pending Written Authorization                               |
| Risk              | High                                                           |
| Technique         | Manual URL parameter manipulation — fictional IDs 1–10 only   |
| Expected Evidence | HTTP log showing cross-user profile data returned             |
| Stop Condition    | Stop immediately if real PII encountered                      |
| Execution         | 🔒 LOCKED                                                      |

### TST-004 — XSS Testing
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | TrainingLab Web Application (AST-001)                        |
| Owner             | Lab Administrator (Fictional)                                 |
| Authorization     | ⏳ Pending Written Authorization                               |
| Risk              | Medium                                                         |
| Technique         | Manual XSS payload: `<script>alert('XSS-TEST')</script>`      |
| Expected Evidence | Browser screenshot showing alert dialog                       |
| Stop Condition    | Stop if payload affects other users or executes outside field |
| Execution         | 🔒 LOCKED                                                      |

### TST-005 — Information Disclosure Review
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | Lab API Endpoint (AST-004)                                   |
| Owner             | Lab Administrator (Fictional)                                 |
| Authorization     | ⏳ Pending Written Authorization                               |
| Risk              | Medium                                                         |
| Technique         | Manual review of API headers and JSON responses               |
| Expected Evidence | API response showing verbose server header and excess fields   |
| Stop Condition    | Stop if real credentials or PII appear                        |
| Execution         | 🔒 LOCKED                                                      |

### TST-006 — Session Management (OUT OF SCOPE)
| Field             | Value                                                          |
|-------------------|----------------------------------------------------------------|
| Target            | Lab Session Management (AST-006)                             |
| Authorization     | 🚫 OUT OF SCOPE — No Authorization Granted                    |
| Execution         | 🚫 PERMANENTLY DISABLED                                        |

---

## Safe Stopping Procedures

If any of the following occur, **STOP ALL TESTING IMMEDIATELY**:

1. Real personal data or PII appears in any response
2. Real credentials or tokens appear in any output
3. The application crashes or becomes unresponsive
4. Testing generates traffic outside of 127.0.0.1
5. The approved testing window expires
6. The lab owner requests cessation

Document the stop event in the Evidence Register and notify the lab owner.

---

*Security Test Plan v1.0 — Training Environment Only — No Real Systems Tested*
