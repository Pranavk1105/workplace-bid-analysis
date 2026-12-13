"""Size seats and planner coverage for a fictional two-site workplace bid."""

import argparse
import json
from decimal import Decimal
from math import ceil
from pathlib import Path


def size_bid(inputs, revision, coverage):
    """Round seats per site, then price either pooled or dedicated coverage."""
    capacity = inputs["coverage"]["seats_per_planner"]
    rates = inputs["rates_inr_per_month"]
    if type(capacity) is not int or capacity <= 0:
        raise ValueError("Seats per planner must be a positive integer.")
    if any(type(rates[key]) is not int or rates[key] < 0 for key in ("seat", "planner")):
        raise ValueError("Monthly rates must be whole, non-negative rupee amounts.")
    if not inputs["sites"]:
        raise ValueError("Enter at least one site.")

    sites = []
    for site in inputs["sites"]:
        people = site["headcount"]
        attendance = Decimal(str(site[f"{revision}_attendance_pct"]))
        if type(people) is not int or people < 0:
            raise ValueError(f"{site['city']} headcount must be a non-negative integer.")
        if not attendance.is_finite() or not 0 <= attendance <= 100:
            raise ValueError(f"{site['city']} attendance must be between 0 and 100 percent.")
        seats = ceil(people * attendance / 100)
        sites.append({
            "city": site["city"],
            "headcount": people,
            "attendance_pct": float(attendance),
            "seats": seats,
            "dedicated_planners": ceil(Decimal(seats) / capacity),
        })

    total_seats = sum(site["seats"] for site in sites)
    planners = (
        ceil(Decimal(total_seats) / capacity)
        if coverage == "pooled"
        else sum(site["dedicated_planners"] for site in sites)
    )
    seat_cost = total_seats * rates["seat"]
    planner_cost = planners * rates["planner"]
    return {
        "revision": revision,
        "coverage": coverage,
        "sites": sites,
        "seats": total_seats,
        "planners": planners,
        "seat_cost_inr": seat_cost,
        "planner_cost_inr": planner_cost,
        "monthly_inr": seat_cost + planner_cost,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=Path(__file__).with_name("bid_inputs.json"))
    parser.add_argument("--revision", choices=("baseline", "addendum"), default="addendum")
    parser.add_argument("--coverage", choices=("pooled", "dedicated"), default="dedicated")
    parser.add_argument("--json", action="store_true", help="Print machine-readable results.")
    args = parser.parse_args()

    try:
        inputs = json.loads(args.inputs.read_text(encoding="utf-8"))
        baseline = size_bid(inputs, "baseline", args.coverage)
        result = size_bid(inputs, args.revision, args.coverage)
    except (OSError, KeyError, TypeError, ValueError, ArithmeticError) as exc:
        parser.error(str(exc))

    result["seat_delta_vs_baseline"] = result["seats"] - baseline["seats"]
    result["monthly_delta_vs_baseline"] = result["monthly_inr"] - baseline["monthly_inr"]
    if args.json:
        print(json.dumps(result, indent=2))
        return
    print(f"{args.revision.title()} | {args.coverage.title()} planner coverage")
    for site in result["sites"]:
        print(f"{site['city']}: {site['seats']} seats at {site['attendance_pct']:g}% peak attendance")
    print(f"Total: {result['seats']} seats, {result['planners']} planners, INR {result['monthly_inr']:,}/month")
    print(f"Change from baseline: {result['seat_delta_vs_baseline']:+} seats, "
          f"INR {result['monthly_delta_vs_baseline']:+,}/month")


if __name__ == "__main__":
    main()
