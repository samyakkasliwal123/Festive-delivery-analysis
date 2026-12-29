"""Simulate a festive quarter (Oct-Dec 2025) for a fictional courier aggregator.

Everything here is invented: no real company, customer or courier is represented.
The assumptions that shape the results are the constants below.
"""
from pathlib import Path
import numpy as np
import pandas as pd

SEED = 42
N_CUSTOMERS = 2500
START, END = pd.Timestamp("2025-10-01"), pd.Timestamp("2025-12-31")

CITY = {"Delhi": ("Tier-1", .30), "Bengaluru": ("Tier-1", .28),
        "Jaipur": ("Tier-2", .22), "Lucknow": ("Tier-2", .20)}
COURIERS = ["Courier A", "Courier B", "Courier C"]
MIX = {"Tier-1": [.40, .30, .30], "Tier-2": [.35, .40, .25]}
BASE_LATE = {"Courier A": .14, "Courier B": .36, "Courier C": .19}
TIER2_LATE = .06            # extra chance of a late delivery in Tier-2
SURGE_LATE = {10: .10, 11: .04, 12: .0}
RETURN_RATE = {"Courier A": .03, "Courier B": .10, "Courier C": .04}
COMPLAINT = {False: .04, True: .24}
REORDER = {False: .62, True: .50}   # chance of another order, by last delivery
NPS_RESPONSE = .35

rng = np.random.default_rng(SEED)
out = Path(__file__).parent / "data"
out.mkdir(exist_ok=True)

customers, orders, complaints, nps = [], [], [], []
for i in range(1, N_CUSTOMERS + 1):
    cid = f"C{i:05d}"
    city = rng.choice(list(CITY), p=[v[1] for v in CITY.values()])
    tier = CITY[city][0]
    segment = rng.choice(["New", "Repeat", "High value"], p=[.45, .40, .15])
    signup = START - pd.Timedelta(days=int(rng.integers(0, 30 if segment == "New" else 700)))
    customers.append((cid, signup.date(), city, tier, segment))

    day = START + pd.Timedelta(days=int(rng.triangular(0, 12, 75)))
    while day <= END:
        oid = f"O{len(orders) + 1:06d}"
        courier = rng.choice(COURIERS, p=MIX[tier])
        promised = day + pd.Timedelta(days=int(rng.integers(2, 6)))
        p_late = BASE_LATE[courier] + TIER2_LATE * (tier == "Tier-2") + SURGE_LATE[day.month]
        late = bool(rng.random() < p_late)
        returned = bool(rng.random() < RETURN_RATE[courier])
        shift = int(rng.integers(1, 5)) if late else -int(rng.integers(0, 2))
        delivered = None if returned else promised + pd.Timedelta(days=shift)
        orders.append((oid, cid, day.date(), courier, promised.date(),
                       delivered.date() if delivered is not None else None,
                       "Returned" if returned else "Delivered"))
        if not returned:
            complained = bool(rng.random() < COMPLAINT[late])
            if complained:
                reason = rng.choice(["Late delivery", "Damaged package", "Wrong status"],
                                    p=[.70, .15, .15] if late else [.0, .60, .40])
                complaints.append((f"T{len(complaints) + 1:05d}", oid, reason))
            if rng.random() < NPS_RESPONSE:
                score = rng.normal(8.6 - 2.3 * late - 1.8 * complained, 1.8)
                nps.append((oid, int(np.clip(round(score), 0, 10))))
        if rng.random() > REORDER[late or returned]:
            break
        day = promised + pd.Timedelta(days=int(rng.integers(5, 30)))

pd.DataFrame(customers, columns=["customer_id", "signup_date", "city", "tier", "segment"]).to_csv(out / "customers.csv", index=False)
pd.DataFrame(orders, columns=["order_id", "customer_id", "order_date", "courier", "promised_date", "delivery_date", "status"]).to_csv(out / "orders.csv", index=False)
pd.DataFrame(complaints, columns=["ticket_id", "order_id", "reason"]).to_csv(out / "complaints.csv", index=False)
pd.DataFrame(nps, columns=["order_id", "score"]).to_csv(out / "nps.csv", index=False)
print(len(customers), "customers,", len(orders), "orders,", len(complaints), "complaints,", len(nps), "NPS scores")
