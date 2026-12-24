import pandas as pd
import numpy as np
import os

np.random.seed(42)
os.makedirs("cx_raw_data", exist_ok=True)

# 1. Queues Table (5 Queues)
queues = pd.DataFrame({
    "queue_id": ["Q01", "Q02", "Q03", "Q04", "Q05"],
    "queue_name": ["Billing & Payments", "Technical Support", "Refunds & Disputes", "Account Onboarding", "VIP Escalations"],
    "sla_target_mins": [15, 30, 60, 20, 10],
    "cost_per_ticket": [4.50, 8.20, 6.00, 5.10, 12.50]
})
queues.to_csv("cx_raw_data/queues.csv", index=False)

# 2. Agents Table (60 Agents across 3 Hubs)
hubs = ["Mumbai", "Bengaluru", "Pune"]
shifts = ["Morning", "Afternoon", "Night"]
agents = pd.DataFrame({
    "agent_id": [f"AG{str(i).zfill(3)}" for i in range(1, 61)],
    "agent_name": [f"Agent_{i}" for i in range(1, 61)],
    "hub_city": np.random.choice(hubs, 60, p=[0.45, 0.35, 0.20]),
    "shift": np.random.choice(shifts, 60, p=[0.40, 0.40, 0.20]),
    "tenure_months": np.random.randint(1, 48, 60),
    "hourly_cost": np.random.choice([12, 15, 18], 60)
})
agents.to_csv("cx_raw_data/agents.csv", index=False)

# 3. Customers Table (8,000 Customers)
customers = pd.DataFrame({
    "customer_id": [f"CUST{str(i).zfill(5)}" for i in range(1, 8001)],
    "segment": np.random.choice(["Retail", "SMB", "Enterprise"], 8000, p=[0.65, 0.25, 0.10]),
    "region": np.random.choice(["West", "South", "North", "East"], 8000, p=[0.35, 0.30, 0.20, 0.15]),
    "tenure_years": np.random.randint(1, 10, 8000)
})
customers.to_csv("cx_raw_data/customers.csv", index=False)

# 4. Channels & SLA Lookup Table (4 Channels)
channels = pd.DataFrame({
    "channel_id": ["CH1", "CH2", "CH3", "CH4"],
    "channel_name": ["Voice", "Live Chat", "Email", "WhatsApp"],
    "automation_eligible": ["No", "Yes", "Yes", "Yes"]
})
channels.to_csv("cx_raw_data/channels.csv", index=False)

# 5. Fact Table: 50,000 Tickets across 2025-2026 (with realistic seasonality & dirty data!)
n = 50000
dates = pd.date_range("2025-01-01", "2026-12-31", freq="D")
weights = np.array([1.35 if d.month in [10, 11, 12] else (1.10 if d.year == 2026 else 0.90) for d in dates])
weights = weights / weights.sum()

ticket_dates = np.random.choice(dates, size=n, p=weights)
queue_ids = np.random.choice(queues["queue_id"], size=n, p=[0.30, 0.28, 0.18, 0.16, 0.08])
agent_ids = np.random.choice(agents["agent_id"], size=n)
cust_ids = np.random.choice(customers["customer_id"], size=n)
channel_ids = np.random.choice(["CH1", "CH2", "CH3", "CH4", "ch4", "CH2 "], size=n, p=[0.35, 0.25, 0.15, 0.15, 0.05, 0.05])

# Realistic operational bottlenecks: Q02 (Tech Support) & Q05 (Escalations) have higher resolution times & repeat calls
base_res = np.where(queue_ids == "Q02", 34, np.where(queue_ids == "Q05", 13, 18))
resolution_mins = np.maximum(2, np.round(np.random.normal(base_res, 10, n), 1))
aht_secs = np.maximum(90, np.round(resolution_mins * 18 + np.random.normal(60, 45, n), 0))
fcr_flag = np.where(queue_ids == "Q02", np.random.choice(["Yes", "No"], n, p=[0.64, 0.36]), np.random.choice(["Yes", "No"], n, p=[0.84, 0.16]))
csat_score = np.where(resolution_mins > 32, np.random.choice([1, 2, 3, 4, 5, np.nan], n, p=[0.15, 0.20, 0.25, 0.15, 0.05, 0.20]),
                      np.random.choice([3, 4, 5, np.nan], n, p=[0.10, 0.35, 0.35, 0.20]))

tickets = pd.DataFrame({
    "ticket_id": [f"TKT-{str(i).zfill(6)}" for i in range(1, n + 1)],
    "created_date": ticket_dates,
    "customer_id": cust_ids,
    "agent_id": agent_ids,
    "queue_id": queue_ids,
    "channel_id": channel_ids,
    "resolution_mins": resolution_mins,
    "aht_secs": aht_secs,
    "fcr_flag": fcr_flag,
    "csat_score": csat_score
})

# Inject 150 duplicate rows & 80 null resolution rows for real-world SQL/Power Query cleaning!
dups = tickets.sample(150, random_state=42)
tickets = pd.concat([tickets, dups], ignore_index=True)
tickets.loc[tickets.sample(80, random_state=7).index, "resolution_mins"] = np.nan

tickets.to_csv("cx_raw_data/tickets_raw.csv", index=False)
print("Generated 5 tables in ./cx_raw_data/ successfully! Total raw tickets:", len(tickets))
