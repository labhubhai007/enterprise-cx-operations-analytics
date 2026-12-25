# Enterprise CX & Contact Center Operations Analytics (PostgreSQL + Power BI)

## Executive Summary & Business Problem
Contact center leaders face rising Q4 ticket volumes, SLA compliance drops, and escalating support costs across multi-hub operations. This end-to-end analytics project uses a **synthetic dataset** (generated with `generate_cx_capstone.py`) of **50,150 raw ticket records** across **5 relational tables in PostgreSQL**. It cleans injected data anomalies, models a **6-table star schema** in Power BI (one fact table, four dimension tables and a Calendar table), and delivers an interactive **Executive Command Center** and **Workforce What-If Simulator**.

## Data Cleaning (SQL view: `vw_tickets_clean`)

- **Duplicates:** 150 duplicate ticket records removed, keeping one row per `ticket_id` (`ROW_NUMBER()`).
-  **Missing resolution times:** 80 raw records (about 0.16%) had no resolution time. These were filled with the average resolution time of their queue so they could be included in the analysis. Because the share is so small, the effect on SLA compliance is negligible.
- **Channel codes:** standardised for case and extra whitespace (`UPPER(TRIM(channel_id))`).
- **SLA status:** a ticket is "Met" when its resolution time is at or below the queue's SLA target (`sla_target_mins`), otherwise "Breached".

## Limitations & Notes

- The dataset is synthetic, generated with `generate_cx_capstone.py`; findings illustrate the analysis method, not a real operation.
- Refunds & Disputes shows 100% SLA because its target is 60 minutes and its slowest ticket took 58.8 minutes. SLA targets differ by queue (10 to 60 minutes), so queues are not directly comparable.
- Technical Support is the only queue whose average resolution time (34.0 min) exceeds its target (30 min).
- The 6-month forecast is illustrative; the history covers about two years and includes one large volume spike.
- The capacity model is a simplified workload calculation (tickets × AHT ÷ 112 productive hours per FTE, after 30% shrinkage), not a full workforce-management model.
  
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
