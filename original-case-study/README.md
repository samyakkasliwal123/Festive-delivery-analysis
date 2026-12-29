# CRM Analytics: Delivery Experience Decline During the Festive Surge

> **The first version of this project.** I did it as an induction case exercise, on a made-up dataset of 2,000 orders, 800 NPS responses and 400 complaints. The couriers and customers are not real.

📄 **[Deck (PDF, 9 slides)](./CRM_Case_Study_Deck.pdf)**

![Cover](slides/slide-01.jpg)

## Key findings

- **Overall NPS was -54.6**, with October the lowest month at -61.2.
- **High-value customers were the least happy segment,** with an NPS of -59.1 against -50.0 for new customers.
- **80.9% of deliveries arrived after the promised date,** and 23.7% of those led to a complaint.
- **QuickShip was the weakest courier.** All 685 of its orders were late, and it had all 170 returned orders.
- **Detractors came back less often:** 82.8% returned the next month against 90.5% of promoters.

![NPS](slides/slide-02.jpg)
![Funnel](slides/slide-07.jpg)
![Recommendations](slides/slide-08.jpg)

## Good to know

- The hub and courier tables on slide 5 came as separate summaries. They do not match the order-level figures, so their rates should not be combined.
- The link between failed deliveries and returns uses only 4 hubs. It is a pattern, not proof of cause.
- The gap between promoters and detractors could be chance (p is about 0.11).

The [main project](../README.md) rebuilds this analysis on a larger simulated dataset, with SQL, significance tests and impact sizing.
