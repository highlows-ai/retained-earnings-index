from typing import Optional, Tuple


def extract_retained_earnings_from_facts(facts: dict):
    """
    Extract retained earnings-like values from SEC CompanyFacts JSON.

    Returns a list of tuples:
        (filing_date, period_end, retained_earnings_value, source_tag)
    """

    results = []

    # Candidate GAAP tags representing retained earnings or accumulated deficit
    candidate_tags = [
        "us-gaap/RetainedEarnings",
        "us-gaap/AccumulatedDeficit",
        "us-gaap/RetainedEarningsAccumulatedDeficit",
    ]

    us_gaap = facts.get("facts", {}).get("us-gaap", {})

    for tag in candidate_tags:
        if tag not in us_gaap:
            continue

        tag_obj = us_gaap[tag]
        units = tag_obj.get("units", {})
        usd_series = units.get("USD", [])

        for point in usd_series:
            val = point.get("val")
            end = point.get("end")
            filed = point.get("filed")

            if val is None or end is None or filed is None:
                continue

            try:
                re_val = float(val)
            except (TypeError, ValueError):
                continue

            results.append((filed, end, re_val, tag))

    return results


def pick_latest_retained_earnings(points):
    """
    Given a list of (filing_date, period_end, value, source_tag),
    pick the latest by period_end, then filing_date.
    """
    if not points:
        return None

    sorted_points = sorted(points, key=lambda p: (p[1], p[0]))
    return sorted_points[-1]
