# Rules of Engagement (RoE) — CyberSec Training Lab

**Document ID:** ROE-2024-001  
**Classification:** Internal — Confidential — Training Assessment  
**Effective Dates:** [Testing Window To Be Inserted Upon Authorization]  
**Authorization Status:** 🔴 **PROPOSED — PENDING WRITTEN APPROVAL**  

---

> ### ⚠️ MANDATORY LEGAL & GOVERNANCE NOTICE
> **NO SECURITY TESTING ACTIVITY MAY COMMENCE UNTIL THIS DOCUMENT HAS BEEN FORMALLY REVIEWED, COMPLETED, AND SIGNED BY THE DESIGNATED LAB OWNER AND LEAD ASSESSOR.**  
>
> The presence of an asset in the Asset Inventory (`Asset_Inventory.csv`) or on the training dashboard does **NOT** constitute permission to test. Authorization is **strictly granted only upon execution of this written document**.

---

## 1. Parties & Authorization Agreement

### 1.1 Lab Owner (Authorizing Authority)
* **Full Name:** __________________________________________________
* **Title / Role:** Training Lab Administrator / Infrastructure Custodian
* **Organization / Dept:** Cybersecurity Training Department
* **Email:** __________________________________________________
* **Telephone:** __________________________________________________
* **Authorization Signature:** ___________________________________  
* **Date Signed:** ____________________

### 1.2 Security Assessor (Authorized Tester)
* **Full Name:** __________________________________________________
* **Title / Role:** Cybersecurity Intern / Penetration Testing Specialist
* **Organization / Dept:** Security Assessment Group
* **Email:** __________________________________________________
* **Emergency Contact Phone:** ____________________________________
* **Attestation Signature:** _____________________________________  
* **Date Signed:** ____________________

---

## 2. Authorization Statement & Legal Boundary

By signing this document, the Lab Owner grants the designated Assessor explicit, non-transferable, time-bound permission to perform authorized security assessments against the assets defined under Section 3 ("In-Scope Assets").

**Terms of Agreement:**
1. All testing must strictly adhere to the techniques, windows, and restrictions defined herein.
2. The Assessor shall not attempt to access systems, data, or networks outside of the localhost (`127.0.0.1`) training perimeter.
3. Authorization will be automatically revoked upon violation of any safe stopping condition.

---

## 3. Scope of Assessment

### 3.1 In-Scope Assets (Permitted Targets)
The following assets are proposed and authorized for assessment only after completion of Section 1:

| Asset ID | Asset Name | Host / URL | Environment | Approved Scope Level |
|---|---|---|---|---|
| **AST-001** | TrainingLab Web Application | `http://127.0.0.1:5000/` | Localhost Training | Web Application Testing |
| **AST-002** | SQLite Training Database | `file://localhost/.../cybersec_lab.db` | Localhost File | Schema & Query Audit |
| **AST-003** | Lab Authentication Module | `http://127.0.0.1:5000/vuln-lab/login` | Localhost Web | Auth Workflow Review |
| **AST-004** | Lab API Endpoint | `http://127.0.0.1:5000/api/` | Localhost API | REST API Assessment |
| **AST-005** | Vulnerable Lab User Profile | `http://127.0.0.1:5000/vuln-lab/profile` | Localhost Web | Authorization (BOLA/IDOR) |

### 3.2 Out-of-Scope Assets (Strictly Prohibited)
Testing the following assets or targets is **strictly forbidden**:
* **AST-006 (Lab Session Management):** Denied due to lack of authorization sign-off.
* **All External Networks:** Any public IP address, cloud service, or domain on the Internet.
* **Institutional Infrastructure:** College campus networks, internal intranets, VPN gateways, Wi-Fi routers.
* **Third-Party Systems:** Any software, API, or service not directly hosted on `127.0.0.1`.
* **Production Data & Real Users:** Real employee accounts, personal emails, non-synthetic datasets.

---

## 4. Permitted Techniques

Assessors may only employ the following non-destructive methodologies:
1. **Manual Web Application Testing:** Navigating through browser interface and developer console inspection.
2. **HTTP Traffic Analysis:** Capturing and reviewing HTTP request/response headers via local proxy or curl on loopback.
3. **Controlled Injection Verification:** Supplying predetermined test payloads (e.g. `' OR '1'='1`) into designated `/vuln-lab/` training endpoints.
4. **Access Control Verification:** Verifying missing object-level authorization on fictional user IDs (`1` through `10`).
5. **Static Code Review:** Inspecting Flask source code, templates, and database configuration locally.
6. **Synthetic Artifact Logging:** Recording HTTP logs and screenshots containing synthetic data.

---

## 5. Prohibited Activities

The following activities are strictly prohibited under all circumstances:
* ❌ Automated network/port scanning against non-loopback IP ranges (e.g., `nmap -iR`).
* ❌ Distributed or volumetric Denial of Service (DoS/DDoS) attacks.
* ❌ Destructive SQL queries (`DROP DATABASE`, `DELETE FROM` production tables, filesystem wipes).
* ❌ Password brute-forcing or credential stuffing against real accounts or external servers.
* ❌ Social engineering, phishing, spear-phishing, or physical intrusion.
* ❌ Insertion or execution of self-propagating malware, ransomware, or persistent backdoors.
* ❌ Exfiltration or storage of real Personal Identifiable Information (PII) or credentials.

---

## 6. Approved Testing Windows

* **Standard Testing Hours:** Monday through Friday, 09:00 to 17:00 (Local Time).
* **Location:** Local workstation loopback interface (`127.0.0.1`).
* **Maintenance Windows:** Daily 12:00 – 13:00 (No testing to be conducted).
* **Weekend Testing:** Prohibited unless separate written addendum is signed.

---

## 7. Evidence Collection & Handling

All evidence captured during the assessment must comply with strict confidentiality and integrity standards:
* **Evidence Identifier:** Every item must be cataloged with an identifier (`EVD-XXX`).
* **Synthetic Data Requirement:** Evidence must only contain fictional user handles, mock tokens, and synthetic database rows. Real user records must never appear in evidence captures.
* **Redaction Policy:** Any accidental capture of local environment credentials, personal usernames, or file system paths must be immediately sanitized/redacted.
* **Retention Schedule:**
  * Retention Period: 90 days from collection date for academic validation.
  * Destruction Date: 180 days from collection date via secure file wipe.

---

## 8. Safe Stopping Conditions

Testing must cease **IMMEDIATELY** without delay if any of the following triggers occur:
1. **External Traffic Alert:** Traffic originates from or attempts to reach any IP other than `127.0.0.1`.
2. **Real PII Discovery:** Any real-world personal data, real passwords, or production credentials appear in query responses.
3. **Service Instability / Crash:** Flask application process becomes unresponsive, repeatedly returns 500 errors, or crashes the host system.
4. **Data Corruption:** Unintended deletion or alteration of core training schemas occurs.
5. **Window Expiration:** The authorized testing window closes.
6. **Owner Revocation:** The Lab Owner or designated supervisor requests immediate testing halt.

---

## 9. Emergency Escalation & Incident Response

### 9.1 Escalation Matrix
1. **Immediate Action:** Cease all active testing tools, close browser sessions, and preserve local terminal logs.
2. **Notification (Within 30 Minutes):** Contact the Lab Owner via phone and email with incident details:
   * Time of event
   * Endpoint tested
   * Trigger condition encountered
   * Current system status
3. **Containment:** If host machine performance is degraded, terminate the Flask server process gracefully (`Ctrl + C`).
4. **Post-Incident Review:** Document the anomaly in the Evidence Register under status `Incident - Pending Review`.

---

## 10. Final Reporting Requirements

Upon conclusion of the assessment, the Assessor shall:
1. Compile all validated findings into the formal **Final Project Report (`RPT-001`)**.
2. Correlate every finding with corresponding entries in the **STRIDE Threat Register** and **Evidence Register**.
3. Provide risk-prioritized, actionable mitigation guidance with sample remediation snippets.
4. Submit the report draft within 5 business days of test completion for Lab Owner review and sign-off.
