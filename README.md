# 🛡️ CyberSec Training Lab — Legal Scope, Asset Inventory & Threat Model

> **TRAINING ENVIRONMENT — LOCALHOST ONLY**  
> All data is synthetic and fictional. No external targets are tested.  
> Written authorization is required before any security test may be executed.

---

## Project Overview

A professional, local, intentionally vulnerable cybersecurity training environment demonstrating:

- ✅ Authorized security assessment planning
- ✅ Asset identification and inventory management  
- ✅ STRIDE threat modeling with risk scoring (Likelihood × Impact)
- ✅ Rules of engagement with authorization gates
- ✅ Security test management (execution locked until authorized)
- ✅ Evidence management with retention/deletion tracking
- ✅ Interactive data-flow diagrams (Mermaid.js)
- ✅ Professional dark-theme cybersecurity dashboard

---

## ⚠️ Important Disclaimers

```
⚠️  INTENTIONALLY VULNERABLE — for educational use only
⚠️  Bind address: 127.0.0.1 ONLY — never expose externally  
⚠️  All data is SYNTHETIC and FICTIONAL
⚠️  No real credentials, tokens, or PII are stored
⚠️  Do NOT scan external systems, college infrastructure, or public IPs
⚠️  No destructive attacks are automated or executed
```

---

## Technology Stack

| Layer       | Technology              |
|-------------|-------------------------|
| Frontend    | HTML5, CSS3, JavaScript |
| Backend     | Python 3.x + Flask 3.x  |
| Database    | SQLite (via SQLAlchemy) |
| Diagrams    | Mermaid.js              |
| Charts      | Chart.js 4              |
| Tests       | pytest                  |
| Environment | Localhost only          |

---

## Installation

### Prerequisites
- Python 3.9+ installed
- pip available

### Steps

```bash
# 1. Navigate to the project directory
cd "e:\task II rad tech"

# 2. Create a virtual environment (recommended)
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the application (auto-seeds database on first run)
python app.py
```

The application will automatically:
- Create the SQLite database at `database/cybersec_lab.db`
- Seed all synthetic training data
- Start on `http://127.0.0.1:5000`

---

## Running Tests

```bash
# Run all tests
python -m pytest tests/ -v

# Run specific test files
python -m pytest tests/test_routes.py -v
python -m pytest tests/test_models.py -v
python -m pytest tests/test_db.py -v
```

---

## Dashboard Navigation

| Page                  | URL                    | Description                                  |
|-----------------------|------------------------|----------------------------------------------|
| 📊 Dashboard          | `/`                    | Overview, stats, charts, STRIDE summary      |
| 🗂️ Asset Inventory    | `/assets`              | All lab assets with authorization status     |
| 📋 Rules of Engagement| `/rules`               | ROE document with blank signature fields     |
| ⚔️ STRIDE Threat Model| `/threats`             | 12 threats, risk matrix, STRIDE filter cards |
| 🔗 Data-Flow Diagram  | `/dataflow`            | Interactive Mermaid.js DFD with trust zones  |
| 🧪 Security Tests     | `/tests`               | Authorization-gated test register            |
| 🗃️ Evidence Register  | `/evidence`            | Evidence with retention tracking             |
| 📄 Assessment Reports | `/reports`             | Findings, CVSS scores, recommendations       |
| ⚠️ Vulnerable Lab     | `/vuln-lab`            | 5 interactive OWASP vulnerability demos      |

---

## Project Structure

```
task II rad tech/
├── app.py                          ← Flask entry point (127.0.0.1:5000)
├── config.py                       ← App config & constants
├── requirements.txt
├── README.md
│
├── database/
│   ├── init_db.py                  ← Schema creation + seed data
│   └── cybersec_lab.db             ← SQLite (auto-created)
│
├── data/                           ← CSV & template source files
│   ├── authorized-lab-assets.csv
│   ├── Asset_Inventory.csv
│   ├── STRIDE_Threat_Register.csv
│   └── Evidence_Register.csv
│
├── docs/                           ← Project documentation deliverables
│   ├── Authorized_Lab_Dossier.md
│   ├── Data_Flow_Diagram.md
│   ├── Risk_Assessment.md
│   ├── Rules_of_Engagement.md
│   ├── Security_Test_Plan.md
│   └── Final_Project_Report.md
│
├── routes/                         ← Flask Blueprints
│   ├── dashboard.py, assets.py, threats.py
│   ├── rules.py, tests.py, evidence.py
│   ├── reports.py, vuln_lab.py
│
├── models/                         ← SQLAlchemy ORM models
│   ├── asset.py, threat.py
│   ├── test_plan.py, evidence.py, report.py
│
├── static/
│   ├── css/dashboard.css           ← Dark navy/cyan theme
│   └── js/                         ← Chart.js, Mermaid, tables
│
├── templates/                      ← Jinja2 HTML templates
│   └── base.html, index.html, ...
│
└── tests/
    ├── test_routes.py, test_models.py, test_db.py
```

---

## Authorization Framework

```
AUTHORIZATION CHAIN:
  Lab Owner (Written Signature)
       ↓
  Rules of Engagement (Signed)
       ↓
  Asset Authorization (Per-asset written approval)
       ↓
  Test Execution Enabled (Individual test unlocking)
       ↓
  Evidence Collected (Synthetic only)
       ↓
  Report Generated
```

**Testing is blocked at every stage until the preceding step is explicitly authorized.**

---

## Documentation Deliverables

| # | Document                    | Location                          |
|---|-----------------------------|-----------------------------------|
| 1 | README.md                   | `README.md`                       |
| 2 | Authorized Lab Dossier      | `docs/Authorized_Lab_Dossier.md`  |
| 3 | Asset Inventory CSV         | `data/Asset_Inventory.csv`        |
| 4 | Data Flow Diagram           | `docs/Data_Flow_Diagram.md`       |
| 5 | STRIDE Threat Register CSV  | `data/STRIDE_Threat_Register.csv` |
| 6 | Risk Assessment             | `docs/Risk_Assessment.md`         |
| 7 | Rules of Engagement         | `docs/Rules_of_Engagement.md`     |
| 8 | Security Test Plan          | `docs/Security_Test_Plan.md`      |
| 9 | Evidence Register CSV       | `data/Evidence_Register.csv`      |
|10 | Final Project Report        | `docs/Final_Project_Report.md`    |

---

## Lab Scope — Strictly Localhost

| In Scope ✅                  | Out of Scope 🚫                    |
|-----------------------------|------------------------------------|
| `http://127.0.0.1:5000`     | Any external website               |
| SQLite lab database         | College/institutional infrastructure|
| Vulnerable lab endpoints    | Public IP addresses                 |
| Fictional user profiles 1–10| Real user accounts or systems      |

---

*CyberSec Training Lab v1.0.0 — Internship Project — Training Environment Only*
