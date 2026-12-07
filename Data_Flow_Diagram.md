# Data-Flow Diagram (DFD) & Threat Model Analysis

**Project:** LEGAL SCOPE, ASSET INVENTORY & THREAT MODEL  
**Environment:** Localhost Training Lab Only (`127.0.0.1:5000`)  
**Classification:** Internal — Training Use Only  
**Version:** 1.0  

---

## 1. System Overview & Architecture

The training environment consists of a 4-tier local architecture running strictly on the loopback interface (`127.0.0.1`). No external interfaces or public sockets are established.

```mermaid
flowchart TD
    subgraph OUT_OF_SCOPE["🌐 External Untrusted Zone (STRICTLY PROHIBITED)"]
        EXT_NET["External Networks / Public IPs\n(Scanning & Access Denied)"]
    end

    subgraph TB_A["Zone A: User Browser (Untrusted Boundary)"]
        USER["👤 Authorized Assessor / Fictional User\n(Browser Session)"]
        COOKIE["🍪 Session Cookie / Local Storage\n(Training weak token store)"]
    end

    subgraph TB_B["Zone B: Web Presentation Layer (Semi-Trusted Boundary)"]
        FLASK_APP["🐍 Flask Application Core\n(Bound to 127.0.0.1:5000)"]
        AUTH_MOD["🔐 Authentication Module\n(/vuln-lab/login)"]
        ROUTE_DISPATCH["🛣️ Blueprint Request Routers\n(/assets, /threats, /tests)"]
        JINJA_RENDER["📄 Jinja2 Template Engine\n(HTML/CSS/JS Rendering)"]
    end

    subgraph TB_C["Zone C: API & Business Logic Layer (Internal Boundary)"]
        REST_API["📡 REST JSON Endpoints\n(/api/stats, /assets/api, etc.)"]
        VULN_DEMOS["⚠️ Vulnerable Lab Handlers\n(IDOR, Simulated SQLi, InfoDisc)"]
        AUTH_GATE["🔑 Authorization Gatekeeper\n(Blocks test execution if unauthorized)"]
    end

    subgraph TB_D["Zone D: Data Persistence Layer (Trusted Boundary)"]
        ORM_LAYER["🔧 SQLAlchemy ORM"]
        SQLITE_DB[("🗃️ SQLite Database\n(database/cybersec_lab.db)")]
        SYNTH_DATA["📋 Synthetic Datasets Only\n(Fictional Accounts, Zero PII)"]
    end

    %% Communication Flows
    USER -->|"HTTP Requests (GET/POST/PUT)\nPlaintext Loopback"| FLASK_APP
    USER <-->|"Session Cookie exchange\n(Simulated weak auth)"| COOKIE
    COOKIE -.->|"Attached in HTTP Cookie header"| FLASK_APP

    FLASK_APP --> ROUTE_DISPATCH
    ROUTE_DISPATCH --> AUTH_MOD
    ROUTE_DISPATCH --> JINJA_RENDER
    ROUTE_DISPATCH --> REST_API
    ROUTE_DISPATCH --> VULN_DEMOS

    AUTH_MOD --> ORM_LAYER
    REST_API --> ORM_LAYER
    VULN_DEMOS --> ORM_LAYER
    ROUTE_DISPATCH --> AUTH_GATE

    ORM_LAYER --> SQLITE_DB
    SQLITE_DB --- SYNTH_DATA

    JINJA_RENDER -->|"Rendered HTML / Mermaid / Charts"| USER
    REST_API -->|"JSON Data Feed"| USER

    %% Restrictions
    EXT_NET -.->|"🚫 HARD PROHIBITED\n(Bound to 127.0.0.1)"| FLASK_APP

    %% Styling
    classDef boundary fill:#0d1321,stroke:#1e2d4a,stroke-width:2px,color:#94a3b8;
    classDef app fill:#111827,stroke:#00d4ff,stroke-width:2px,color:#e2e8f0;
    classDef data fill:#0a1a11,stroke:#10b981,stroke-width:2px,color:#e2e8f0;
    classDef danger fill:#1a0a0a,stroke:#ef4444,stroke-width:2px,color:#ef4444,stroke-dasharray: 4 4;

    class TB_A,TB_B,TB_C,TB_D boundary;
    class FLASK_APP,AUTH_MOD,ROUTE_DISPATCH,JINJA_RENDER,REST_API,VULN_DEMOS,AUTH_GATE app;
    class ORM_LAYER,SQLITE_DB,SYNTH_DATA data;
    class OUT_OF_SCOPE,EXT_NET danger;
```

---

## 2. Trust Boundaries Detailed Breakdown

| Trust Boundary | Boundary Name | Description | Key Protection Mechanism |
|---|---|---|---|
| **Boundary A** | Client / Browser Entry Point | Traversed by user requests coming from the web browser. Untrusted input zone. | Input sanitization, parameter validation, rate limiting (training recommendations). |
| **Boundary B** | Web Routing & Template Rendering | Traversed between HTTP requests and Flask blueprints. Semi-trusted internal dispatcher. | Centralized routing, session validation, HTTP-only cookie controls. |
| **Boundary C** | API Logic & Authorization Gates | Separation between route handlers and sensitive actions (test execution, profile reads). | Authorization Gate check (`execution_enabled`), ownership checks. |
| **Boundary D** | Database & Storage Persistence | Direct communication with SQLite DB. Trusted persistence storage zone. | Parameterized queries, SQLAlchemy ORM, synthetic-only schemas. |

---

## 3. Threat Surfaces & Controlled Attack Demonstrations

Within this isolated training environment, specific endpoints deliberately expose security weaknesses to train analysts on identification, evidence capture, and remediation:

```
[ User / Assessor ]
       │
       ├──> GET /vuln-lab/profile/<id>  ─────────► [IDOR / BOLA Attack Surface]
       │                                            No ownership verification
       │
       ├──> POST /vuln-lab/login        ─────────► [Weak Auth Attack Surface]
       │                                            Plaintext password comparison
       │
       ├──> GET /vuln-lab/search?q=     ─────────► [SQL Injection Demonstration]
       │                                            Unsanitized input reflection
       │
       ├──> GET /vuln-lab/error-demo    ─────────► [Information Disclosure Surface]
       │                                            Verbose debug stack exposure
       │
       └──> GET /vuln-lab/admin/users   ─────────► [Missing Access Control Surface]
                                                    Unchecked administrative access
```

---

## 4. Safe Stopping Conditions for Data Flows

During testing of any data flow:
1. **Network Boundary Invariant:** If any socket listener attempts to bind to `0.0.0.0` or issue outbound DNS/HTTP requests to external IPs, test execution must stop immediately.
2. **Data Leakage Invariant:** If real credentials, production data, or PII ever appear in data flows, testing ceases and emergency escalation triggers.
3. **Loopback Confinement:** Flask is verified to bind to `127.0.0.1` exclusively.
