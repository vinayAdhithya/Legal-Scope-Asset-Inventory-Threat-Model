# Authorized Lab Dossier — CyberSec Training Lab

**Classification:** Internal — Training Use Only  
**Version:** 1.0  
**Date:** 2024-10-01  
**Status:** DRAFT — Pending Owner Authorization

---

## 1. Lab Identification

| Field             | Value                                          |
|-------------------|------------------------------------------------|
| Lab Name          | CyberSec Training Lab                          |
| Lab Environment   | Local Training Only (127.0.0.1)                |
| Lab Purpose       | Cybersecurity internship training and education |
| Lab Version       | 1.0.0                                          |
| Lab Owner         | [TO BE COMPLETED — Requires Written Authorization] |
| Assessor          | [TO BE COMPLETED — Security Intern]            |
| Assessment Period | [TO BE COMPLETED — e.g., 2024-10-01 to 2024-10-31] |

---

## 2. Lab Authorization Statement

> **AUTHORIZATION STATUS: PENDING WRITTEN APPROVAL**
>
> This lab and its associated security assessments have NOT yet been formally authorized.  
> The following dossier documents the PROPOSED scope and approach.  
> No testing activity may commence until the Lab Owner provides written authorization.

### Authorization Chain

```
Step 1: Lab Owner reviews and signs Rules of Engagement
Step 2: Asset-level authorization confirmed in writing for each asset
Step 3: Individual security tests authorized by execution_enabled flag
Step 4: Evidence collected using synthetic data only
Step 5: Final report delivered to Lab Owner
```

### Required Signatures (BLANK — Authorization Pending)

| Role          | Name                              | Signature                 | Date    |
|---------------|-----------------------------------|---------------------------|---------|
| Lab Owner     | [TO BE COMPLETED]                 | ____________________      | _______ |
| Assessor      | [TO BE COMPLETED]                 | ____________________      | _______ |
| Supervisor    | [TO BE COMPLETED — if applicable] | ____________________      | _______ |

**Note:** Signatures must be handwritten or digitally verified. Fabricated signatures are prohibited.

---

## 3. Training Objectives

1. Demonstrate authorized security assessment methodology
2. Practice asset identification and inventory management
3. Apply STRIDE threat modeling to a controlled environment
4. Perform risk assessment using the Likelihood × Impact matrix
5. Document findings with proper evidence management
6. Generate professional security assessment reports
7. Understand and respect rules of engagement

---

## 4. Intentionally Vulnerable Components

The following vulnerabilities are **deliberately introduced** for training purposes:

| Vuln ID | Vulnerability            | OWASP Category    | Severity |
|---------|--------------------------|-------------------|----------|
| VULN-01 | Broken Access Control    | A01:2021          | High     |
| VULN-02 | Weak Authentication      | A07:2021          | Critical |
| VULN-03 | SQL Injection (Simulated)| A03:2021          | Critical |
| VULN-04 | Information Disclosure   | A05:2021          | Medium   |
| VULN-05 | Missing Access Control   | A01:2021          | High     |

**All vulnerabilities are confined to the localhost training application and use only synthetic, fictional data.**

---

## 5. Scope Boundaries

### In Scope
- TrainingLab Web Application (127.0.0.1:5000)
- SQLite Training Database (local file)
- Lab Authentication Module (/vuln-lab/login)
- Lab API Endpoints (/api/)
- Vulnerable Lab Profile Page (/vuln-lab/profile)

### Explicitly Out of Scope
- Any system not hosted on 127.0.0.1
- College or institutional network infrastructure
- External websites, third-party services, or public IPs
- Lab Session Management (AST-006) — no authorization granted
- Any production system or real user account

---

## 6. Data Classification

| Data Type          | Classification              | Real Data? |
|--------------------|-----------------------------|------------|
| Fictional Users    | Internal — Training Only    | NO — synthetic |
| Lab Credentials    | Internal — Training Only    | NO — fictional |
| Evidence Content   | Internal — Confidential     | NO — synthetic |
| Assessment Reports | Internal — Confidential     | NO — training |
| DB Records         | Internal — Training Only    | NO — generated |

**No real PII, credentials, tokens, or personal data is stored anywhere in this system.**

---

## 7. Emergency Contacts

| Role          | Contact                              |
|---------------|--------------------------------------|
| Lab Owner     | [TO BE COMPLETED]                    |
| Supervisor    | [TO BE COMPLETED]                    |
| Emergency     | Stop testing immediately and escalate |

---

*This dossier is a training document. All content is fictional and for educational purposes only.*
