# Workplace Bid Analysis

A portfolio simulation inspired by JLL’s OPM internship brief. The client, RFP, commercial quote, rates, and city comparators are fictional. The project uses no client data.

## The decision

A two-site client issued an addendum that raised Bengaluru’s peak attendance from 60% to 75%. Pune stayed at 70%. The bid team needed to know how the change affected seat counts, planner coverage, and monthly fees before issuing its response.

| RFP revision | Bengaluru seats | Pune seats | Total seats | Pooled planners | Pooled monthly fee | Dedicated planners | Dedicated monthly fee |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline | 72 | 63 | 135 | 2 | ₹430,000 | 2 | ₹430,000 |
| Addendum A01 | 90 | 63 | 153 | 2 | ₹466,000 | 3 | ₹546,000 |
| **Change** | **+18** | **0** | **+18** | **0** | **+₹36,000** | **+1** | **+₹116,000** |

The price difference comes from rounding planner demand. With shared coverage, 153 seats still need two planners at 80 seats per planner. With dedicated coverage, Bengaluru’s 90 seats require two planners and Pune’s 63 require one. The choice is commercially significant and remains open in the bidder query log.

## Trace the change through the workbook

1. In **Sources**, read baseline RFP clause §2 and **Addendum A01 §1**. The mock city comparators have source IDs and dates and are reference examples only.
2. In **Requirements**, follow clause **R02** to bidder question **Q01**. The query log records what changed, its pricing and scope implications, and the client clarification.
3. On **Bid Summary**, switch **RFP revision** and **Planner coverage**. In **Sizing**, inspect the calculation for each office. Seats are rounded up per site before planner coverage is calculated.
4. On **Bid Summary**, compare model seats, planners, and fees with the separate, fixed mock commercial draft **C01** in **Sources**. A matching quote is a consistency check. Visitor seating and the client’s preferred planner coverage are still open, so the bid is provisional.

## Run the Python model

The script uses only the Python 3 standard library. Keep `bid_model.py` and `bid_inputs.json` next to each other.

```bash
python3 bid_model.py --revision baseline --coverage dedicated
python3 bid_model.py --revision addendum --coverage dedicated
python3 bid_model.py --revision addendum --coverage pooled --json
```

The Excel and Python models start from the same assumptions. Workbook edits and JSON edits are independent. If you change a driver, mirror it in both places before comparing the outputs. The frozen commercial draft is the check reference for the original assumptions and should only change when a revised quote is issued.

## What to show in a portfolio review

Walk through **A01 → R02 → Q01 → 18 extra seats → revised pricing**. Then switch planner coverage and explain why the dedicated option adds a planner while the pooled option does not. Close by showing the two outstanding questions and which numbers a client decision could change.
