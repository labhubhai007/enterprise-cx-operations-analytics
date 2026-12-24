# Enterprise CX & Contact Center Operations Analytics (PostgreSQL + Power BI)

## Executive Summary & Business Problem
Contact center leaders face rising Q4 ticket volumes, SLA compliance drops, and escalating support costs across multi-hub operations. This end-to-end analytics solution processes **50,150 raw ticket records** across **5 relational tables** in **PostgreSQL**, cleans real-world data anomalies, models a **6-table Star Schema** in **Power BI**, and delivers an interactive **Executive Command Center** and **Workforce What-If Simulator**.

### Key Findings (`What -> So What -> Now What`)
* **WHAT:** Across **50,000 clean tickets** (`2025–2026`), overall SLA compliance is **51.62%** (`$327.09K` total support cost), with **Technical Support** (`34.48%` SLA, `63.53%` FCR, `11.19` min AHT) and **Billing & Payments** (`38.23%` SLA, `15,032` tickets) driving the majority of SLA breaches.
* **SO WHAT:** Breached SLAs reduce Customer Satisfaction by **0.62 stars** (`4.27` vs. `3.65`), and a **+20% Q4 seasonal volume surge** creates a **3-agent monthly capacity shortfall**.
* **NOW WHAT:**
  1. **Self-Service Deflection:** Deploy automated WhatsApp/Live Chat flows for routine `Billing & Payments` inquiries.
  2. **Targeted Coaching & Knowledge Base:** Upskill `Technical Support` agents to raise First Contact Resolution (FCR) from `63.5%` toward `80%+`.
  3. **Proactive Workforce Planning:** Pre-approve **3 seasonal hires** ahead of Q4 peak demand based on hiring/onboarding lead times.

---

## Dashboard Previews

### 1. Executive CX & SLA Command Center
![Executive Summary](screenshots/01_executive_summary.png)

### 2. Demand Forecasting & Workforce What-If Simulator
![Capacity and What-If Simulator](screenshots/02_capacity_what_if.png)

### 3. Star Schema Data Model
![Star Schema Model](screenshots/03_star_schema_model.png)
