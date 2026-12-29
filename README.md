# Why did customers turn unhappy in the festive season?

An analysis of late deliveries, complaints, NPS and repeat orders for a fictional courier aggregator, using SQL and Python.

> **The data is simulated.** It is created by `generate_data.py`. No real company, customer or courier is represented. The patterns come from the assumptions in that script, so this project shows the method and is not evidence about any real business.

## The answer

**Courier B is the biggest lever.** It delivered 42.4% of its orders late, against 23.9% for the other two couriers combined. It is worst in both large and smaller cities, so the problem follows the courier and not the city.

If Courier B matched the other couriers in each city tier, late deliveries would fall from 1,409 to about 1,130, or **20% fewer**.

![Late deliveries by courier and city tier](charts/late_by_courier.png)

## Why late deliveries matter

![Complaints and repeat orders, on time vs late](charts/effect_of_late_delivery.png)

| | On time | Late |
|---|---|---|
| Orders with a complaint | 4.4% | 24.0% |
| NPS | 36.2 | -54.7 |
| Customers who ordered again within 45 days of their first order | 62.3% | 51.5% |

The repeat order gap is 10.8 points (95% interval: 6.2 to 15.4).

## What I would do

1. **Move orders away from Courier B** in stages, starting with first-time and high-value customers. First check that the other couriers have the capacity.
2. **Plan for October.** The late rate was 36.1% in October and 22.3% in December, so agree courier capacity before the season and promise realistic dates.
3. **Contact customers before they complain** when an order is going to be late.

Track the late rate by courier every week. Watch delivery cost and the late rate of the other couriers, so that the problem does not just move.

## Definitions

- **Late:** delivered after the promised date, as a share of delivered orders. Returned orders are left out.
- **NPS:** % scoring 9-10 minus % scoring 0-6.
- **Repeat order:** first orders placed by 15 November and delivered, so that every customer has at least 45 days to return.

## Limits

- The repeat order gap is a comparison, not proof of cause. An A/B test on courier allocation would be the next step.
- The 20% estimate assumes that the other couriers keep their late rate when they take on more orders.
- NPS covers only the customers who replied.

## Run it

```bash
pip install -r requirements.txt
python generate_data.py
python analyze.py
```

| File | What it does |
|---|---|
| `generate_data.py` | Creates the simulated data |
| `queries.sql` | Funnel, courier, monthly, NPS, repeat order and what-if queries (CTEs and window functions) |
| `analyze.py` | Runs the queries, tests the main gaps and draws the charts |
