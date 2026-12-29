# Festive Season Deliveries: Why Did Customers Turn Unhappy?

> **Data analytics case study** · SQL and Python · Simulated data, fictional courier aggregator

**Problem statement:** Customer satisfaction fell during the October to December festive season. Find out what is driving complaints and low NPS, whether it affects repeat orders, and what to fix first.

**Outcome in one line:** One courier delivered **42.4% of its orders late, against 23.9% for the other two**. Bringing it in line with the others would cut late deliveries by about **20%**, the largest single fix found.

📄 **[Full deck (PDF, 8 slides)](./Festive_Delivery_Deck.pdf)** · 🧮 **[SQL queries](./queries.sql)** · 🐍 **[Python analysis](./analyze.py)** · 📁 **[Original case study deck](./original-case-study/README.md)**

![Cover](assets/slides/slide-01.jpg)

> **About the data:** it is simulated by [`generate_data.py`](./generate_data.py). No real company, customer or courier is represented. The patterns come from the assumptions in that script, so this project shows the method and is not evidence about any real business.

---

## Table of contents
1. [The quarter at a glance](#1-the-quarter-at-a-glance)
2. [Root cause: which courier](#2-root-cause-which-courier)
3. [Timing: festive peak or lasting problem](#3-timing-festive-peak-or-lasting-problem)
4. [Effect on customers](#4-effect-on-customers)
5. [Impact sizing](#5-impact-sizing)
6. [Recommendations](#6-recommendations)
7. [Metrics and KPIs](#7-metrics-and-kpis)
8. [Method, definitions and limits](#8-method-definitions-and-limits)
9. [Skills demonstrated](#9-skills-demonstrated)

---

## 1. The quarter at a glance

| Stage | Orders | Share |
|---|---|---|
| Placed | 4,982 | 100% |
| Delivered | 4,715 | 94.6% of orders |
| Delivered late | 1,409 | **29.9% of delivered** |
| Late, with a complaint | 338 | **24.0% of late** |

Overall NPS was 8.6. Late delivery was the top complaint reason, at 48.8% of all complaints.

![Funnel](assets/slides/slide-02.jpg)

## 2. Root cause: which courier

| Courier | Delivered | Late rate | Complaint rate |
|---|---|---|---|
| **Courier B** | 1,529 | **42.4%** | **13.5%** |
| Courier C | 1,339 | 28.2% | 9.3% |
| Courier A | 1,847 | 20.8% | 8.2% |

Courier B is the worst in both city tiers: 39.5% late in Tier-1 and 45.5% in Tier-2. **The problem follows the courier, not the city.** The gap to the other two is 18.5 points (95% interval: 15.6 to 21.4).

![Late rate by courier and city tier](assets/slides/slide-03.jpg)

## 3. Timing: festive peak or lasting problem

| Late rate | October | November | December |
|---|---|---|---|
| Courier A | 26.4% | 20.4% | 14.0% |
| **Courier B** | 45.4% | 42.0% | **38.4%** |
| Courier C | 38.0% | 26.4% | 16.6% |

There are two problems. October strained every courier, which points to capacity planning. Courier B stayed poor after the peak, which points to the courier itself.

![Late rate by month](assets/slides/slide-04.jpg)

## 4. Effect on customers

| | On time | Late |
|---|---|---|
| Orders with a complaint | 4.4% | **24.0%** |
| NPS | 36.2 | **-54.7** |
| Customers who ordered again within 45 days of their first order | 62.3% | **51.5%** |

The repeat order gap is 10.8 points (95% interval: 6.2 to 15.4). This is a comparison, not proof of cause.

![Effect of late deliveries](assets/slides/slide-05.jpg)

## 5. Impact sizing

*This is a modelled estimate, not an observed result.*

If Courier B matched the average late rate of the other two couriers in the same city tier, late deliveries would fall from **1,409 to about 1,130 (about 20% fewer)**. This assumes that the other couriers keep their late rate if they take on more orders.

![Impact sizing](assets/slides/slide-06.jpg)

## 6. Recommendations

| When | Action | Why |
|---|---|---|
| **Now** | Move orders away from Courier B in stages, starting with first-time and high-value customers | Largest single source of avoidable late deliveries |
| **Now** | Check the other couriers' capacity before each step | The 20% estimate depends on it |
| **Before next season** | Agree capacity ahead of October and promise dates that match it | The late rate was 36.1% in October and 22.3% in December |
| **Before next season** | Tie Courier B's volume to its late rate | Gives it a reason to improve |
| **Longer term** | Tell customers about a delay before they complain | 24% of late orders lead to a complaint |
| **Longer term** | Choose the courier for each order by city, past late rate and load | Prevents the same problem with another courier |

![Recommendations](assets/slides/slide-07.jpg)

## 7. Metrics and KPIs

| Metric | Now | Proposed target | Check |
|---|---|---|---|
| Late rate | 29.9% | Below 20% | Weekly, by courier |
| Orders with a complaint | 10.2% | Below 7% | Weekly |
| NPS | 8.6 | Above 25 | Monthly |
| Ordered again within 45 days, after a late first order | 51.5% | Above 57% | Monthly |

**Guardrails:** delivery cost per order, and the late rate of Couriers A and C.

## 8. Method, definitions and limits

- **Late:** delivered after the promised date, as a share of delivered orders. Returned orders are left out.
- **NPS:** % scoring 9-10 minus % scoring 0-6. It covers only customers who replied.
- **Repeat order:** first orders placed by 15 November and delivered, so that every customer has at least 45 days to return.
- **Next step:** an A/B test on courier allocation, to check cause and capacity together.

<details>
<summary><b>Run it yourself</b></summary>

```bash
pip install -r requirements.txt
python generate_data.py
python analyze.py
```

| File | What it does |
|---|---|
| `generate_data.py` | Creates the simulated data in `data/` |
| `queries.sql` | Funnel, courier, monthly, NPS, repeat order and what-if queries |
| `analyze.py` | Runs the queries, tests the main gaps and draws the charts in `charts/` |

</details>

## 9. Skills demonstrated

`SQL (joins, CTEs, window functions)` · `Python (pandas, matplotlib)` · `Funnel analysis` · `Root cause analysis` · `Segmentation` · `NPS analysis` · `Repeat order analysis` · `Significance testing` · `Impact sizing` · `KPI design` · `Business recommendations`

---

<sub>Independent case study on simulated data. The company and couriers are fictional. Targets and impact figures are estimates.</sub>
