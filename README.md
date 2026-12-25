# Enterprise CX & Contact Center Operations Analytics (PostgreSQL + Power BI)

## Executive Summary & Business Problem
Contact center leaders face rising Q4 ticket volumes, SLA compliance drops, and escalating support costs across multi-hub operations. This end-to-end analytics solution processes **50,150 raw ticket records** across **5 relational tables** in **PostgreSQL**, cleans "synthetic dataset with injected anomalies (duplicates, nulls and invalid values)",  models a **6-table Star Schema** in **Power BI**, and delivers an interactive **Executive Command Center** and **Workforce What-If Simulator**.

Data cleaning" section: 150 duplicate tickets removed, a count of missing resolution times imputed with the queue average (and why), and channel codes standardised for case and whitespace

### Key Findings (`What -> So What -> Now What`)
* **WHAT:** Across **50,000 clean tickets** (`2025–2026`), overall SLA compliance is **51.62%** vs. the `80%` target (`$327.09K` total support cost), driven by **Technical Support** (`34.48%` SLA, `63.53%` FCR, `11.19` min AHT), **VIP Escalations** (`37.84%` SLA), and **Billing & Payments** (`38.23%` SLA, `15,032` tickets).
* **SO WHAT:** SLA-breached tickets average **0.62 stars lower CSAT** (`3.65` vs. `4.27`), and a **+20% volume scenario** requires **3 FTEs in Total** (modeled at `112` net productive hours/FTE after `30%` contact center shrinkage).
* **NOW WHAT:**
  1. **Self-Service Deflection:** Deploy automated WhatsApp/Live Chat flows to deflect routine `Billing & Payments` inquiries.
  2. **Routing & Triage Rebalancing:** Redesign escalation routing and queue triage workflows in `Technical Support` and `VIP Escalations` to lift SLA compliance.
  3. **Workload-Aligned Staffing:** Align shift rosters to workload hours (`tickets × AHT ÷ productive hours`) ahead of seasonal peaks.

---

## Dashboard Previews

### 1. Executive CX & SLA Command Center
![Executive Summary](screenshots/01_executive_summary.png)

### 2. Demand Forecasting & Workforce What-If Simulator
![Capacity and What-If Simulator](screenshots/02_capacity_what_if.png)

### 3. Star Schema Data Model
![Star Schema Model](screenshots/03_star_schema_model.png)
