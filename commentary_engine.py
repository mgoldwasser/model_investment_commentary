"""
Smart Commentary Scaler — Commentary Generation Engine

Generates three outputs from portfolio data:
1. CIO Summary (2-sentence technical attribution summary)
2. Advisor Email (warm, professional client-facing email)
3. "Why We Held It" Blurb (1-sentence defense of worst performer)

All generation is deterministic (no LLM required for the demo) — uses
template-based logic driven by the portfolio's actual numbers.
"""

from funds import get_fund, get_fund_name


def _sort_holdings_by_attribution(holdings):
    """Return holdings sorted by attribution (best to worst), excluding cash."""
    return sorted(
        [h for h in holdings if h["ticker"] != "CASH"],
        key=lambda h: h["attribution_bps"],
        reverse=True,
    )


def _direction(bps):
    """Return human-readable direction string."""
    if bps > 0:
        return "outperformed"
    elif bps < 0:
        return "underperformed"
    return "performed in line with"


def _abs_bps(bps):
    return abs(bps)


def _format_bps(bps):
    """Format basis points with sign."""
    if bps >= 0:
        return f"+{bps} bps"
    return f"{bps} bps"


def _best_and_worst(holdings):
    """Return (best_holding, worst_holding) by attribution."""
    ranked = _sort_holdings_by_attribution(holdings)
    return ranked[0], ranked[-1]


def _top_contributors(holdings, n=2):
    ranked = _sort_holdings_by_attribution(holdings)
    return ranked[:n]


def _top_detractors(holdings, n=2):
    ranked = _sort_holdings_by_attribution(holdings)
    return [h for h in reversed(ranked) if h["attribution_bps"] < 0][:n]


# ---------------------------------------------------------------------------
# 1. CIO Summary
# ---------------------------------------------------------------------------
def generate_cio_summary(portfolio):
    """
    Generate a 2-sentence technical CIO summary focused on attribution:
    sector allocation vs. stock selection.
    """
    name = portfolio["name"]
    quarter = portfolio["quarter"]
    excess = portfolio["total_excess_return_bps"]
    direction = _direction(excess)
    best, worst = _best_and_worst(portfolio["holdings"])

    best_fund = get_fund_name(best["ticker"])
    worst_fund = get_fund_name(worst["ticker"])

    # Determine primary driver
    contributors = _top_contributors(portfolio["holdings"])
    detractors = _top_detractors(portfolio["holdings"])

    # Check if over/underweight drove the result (allocation) vs same-weight outperformance (selection)
    allocation_driven = []
    selection_driven = []
    for h in contributors:
        weight_diff = h["weight"] - h["benchmark_weight"]
        if abs(weight_diff) >= 3.0:
            allocation_driven.append(h)
        else:
            selection_driven.append(h)

    if excess >= 0:
        if allocation_driven and selection_driven:
            driver_text = (
                f"both tactical allocation decisions (overweight in "
                f"{get_fund_name(allocation_driven[0]['ticker'])}) and strong stock "
                f"selection within {get_fund_name(selection_driven[0]['ticker'])}"
            )
        elif allocation_driven:
            driver_text = (
                f"tactical allocation — the overweight in "
                f"{get_fund_name(allocation_driven[0]['ticker'])} "
                f"({_format_bps(allocation_driven[0]['attribution_bps'])})"
            )
        else:
            driver_text = (
                f"strong stock selection, particularly within "
                f"{get_fund_name(contributors[0]['ticker'])} "
                f"({_format_bps(contributors[0]['attribution_bps'])})"
            )

        sentence1 = (
            f"The {name} {direction} its benchmark by {_abs_bps(excess)} bps in "
            f"{quarter}, driven primarily by {driver_text}."
        )
    else:
        if detractors:
            drag_names = " and ".join(
                get_fund_name(d["ticker"]) for d in detractors[:2]
            )
            sentence1 = (
                f"The {name} {direction} its benchmark by {_abs_bps(excess)} bps in "
                f"{quarter}, as weakness in {drag_names} offset gains elsewhere in the portfolio."
            )
        else:
            sentence1 = (
                f"The {name} {direction} its benchmark by {_abs_bps(excess)} bps in "
                f"{quarter}."
            )

    # Second sentence — worst performer context
    worst_return = worst["qtd_return"]
    worst_bench = worst["benchmark_return"]
    sentence2 = (
        f"The largest headwind came from {worst_fund} "
        f"({_format_bps(worst['attribution_bps'])}), which returned "
        f"{worst_return:+.2f}% vs. the sleeve benchmark of "
        f"{worst_bench:+.2f}%, though the position sizing helped contain the drag."
    )

    return f"{sentence1} {sentence2}"


# ---------------------------------------------------------------------------
# 2. Advisor Email
# ---------------------------------------------------------------------------
def generate_advisor_email(portfolio):
    """
    Generate a warm, professional email for an advisor to send to their client.
    """
    name = portfolio["name"]
    client = portfolio["client"]
    quarter = portfolio["quarter"]
    port_return = portfolio["total_portfolio_return"]
    bench_return = portfolio["total_benchmark_return"]
    excess = portfolio["total_excess_return_bps"]
    direction = _direction(excess)

    best, worst = _best_and_worst(portfolio["holdings"])
    best_fund = get_fund_name(best["ticker"])
    worst_fund = get_fund_name(worst["ticker"])
    worst_fund_data = get_fund(worst["ticker"])

    contributors = _top_contributors(portfolio["holdings"], n=2)
    detractors = _top_detractors(portfolio["holdings"], n=2)

    # Build contributor bullets
    contrib_lines = []
    for h in contributors:
        fund_name = get_fund_name(h["ticker"])
        contrib_lines.append(
            f"  • {fund_name} ({h['ticker']}): +{h['qtd_return']:.1f}% for the quarter, "
            f"contributing {_format_bps(h['attribution_bps'])} to excess return"
        )

    detract_lines = []
    for h in detractors:
        fund_name = get_fund_name(h["ticker"])
        detract_lines.append(
            f"  • {fund_name} ({h['ticker']}): {h['qtd_return']:+.1f}% for the quarter, "
            f"detracting {_format_bps(h['attribution_bps'])} from excess return"
        )

    if excess >= 0:
        performance_summary = (
            f"your portfolio returned +{port_return:.2f}% for the quarter, "
            f"ahead of the blended benchmark return of +{bench_return:.2f}%. "
            f"That translates to {_abs_bps(excess)} basis points of added value."
        )
        tone_line = (
            "We're pleased with these results and believe our positioning continues "
            "to reflect the long-term plan we've built together."
        )
    else:
        performance_summary = (
            f"your portfolio returned +{port_return:.2f}% for the quarter, "
            f"modestly trailing the blended benchmark return of +{bench_return:.2f}% "
            f"by {_abs_bps(excess)} basis points."
        )
        tone_line = (
            "While the quarter's relative result was slightly behind benchmark, we remain "
            "confident in the portfolio's structure and its alignment with your long-term goals."
        )

    # Why we held the worst performer
    if worst_fund_data:
        hold_reason = (
            f"You may notice that {worst_fund} had a challenging quarter. "
            f"This is consistent with the short-term dynamics we discussed — "
            f"{worst_fund_data['category'].lower()} strategies can face headwinds "
            f"in concentrated, large-cap-led markets. We continue to hold this position "
            f"because of its role in your overall diversification and its strong long-term "
            f"track record."
        )
    else:
        hold_reason = (
            f"You may notice that {worst_fund} had a challenging quarter. "
            f"We continue to hold this position for its long-term strategic value."
        )

    email = f"""Subject: {quarter} Portfolio Review — {client}

Dear Client,

I hope this note finds you well. I'm writing to share a summary of how your portfolio performed in {quarter}.

**Performance Overview**

In summary, {performance_summary}

{tone_line}

**What Drove Results**

The strongest contributors this quarter were:
{chr(10).join(contrib_lines)}"""

    if detract_lines:
        email += f"""

Areas that faced headwinds:
{chr(10).join(detract_lines)}"""

    email += f"""

**A Note on {worst_fund}**

{hold_reason}

**Looking Ahead**

We will continue to monitor the portfolio and make adjustments as market conditions evolve. As always, our focus remains on the long-term plan we've designed specifically for your goals.

Please don't hesitate to reach out if you'd like to discuss any of this in more detail. I'm always happy to connect.

Warm regards,
Your Advisory Team
{client}

---
*This commentary is provided for informational purposes and does not constitute investment advice. Past performance is not indicative of future results.*"""

    return email


# ---------------------------------------------------------------------------
# 3. "Why We Held It" Blurb
# ---------------------------------------------------------------------------
def generate_why_we_held_it(portfolio):
    """
    Pick the worst-performing fund and write a 1-sentence defense of why
    it stays in the portfolio (focus on long-term thesis).
    """
    _, worst = _best_and_worst(portfolio["holdings"])
    ticker = worst["ticker"]
    fund = get_fund(ticker)
    fund_name = get_fund_name(ticker)

    if not fund:
        return (
            f"We continue to hold {ticker} because its strategic role in the "
            f"portfolio remains intact despite short-term underperformance."
        )

    # Build thesis based on fund category
    category = fund["category"].lower()
    five_yr = fund.get("five_year_return", 0)

    if "small" in category or "mid" in category:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because small- and "
            f"mid-cap growth companies have historically led recoveries after periods of "
            f"mega-cap concentration, and the fund's {five_yr:.1f}% five-year annualized "
            f"return reflects a deep research franchise that we expect to compound over "
            f"our clients' investment horizon."
        )
    elif "international" in category or "foreign" in category:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because international "
            f"diversification remains a critical risk-management tool — currency headwinds "
            f"are cyclical, and the fund's seasoned management team has navigated multiple "
            f"USD cycles while delivering a {five_yr:.1f}% five-year annualized return."
        )
    elif "floating" in category or "loan" in category:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because its {fund['trailing_yield']:.1f}% "
            f"trailing yield provides essential portfolio income, its floating-rate structure "
            f"offers natural protection in rising-rate environments, and short-term credit "
            f"spread movements do not alter the fund's structural income advantage."
        )
    elif "value" in category or "income" in category:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because dividend-paying "
            f"value stocks provide both income and downside resilience — the fund's "
            f"{fund['trailing_yield']:.1f}% yield and {five_yr:.1f}% five-year annualized "
            f"return underscore its role as the portfolio's defensive anchor."
        )
    elif "short" in category or "bond" in category:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because it serves as the "
            f"portfolio's liquidity and stability sleeve — its low volatility and "
            f"{fund['trailing_yield']:.1f}% yield provide reliable income while preserving "
            f"capital for near-term distribution needs."
        )
    else:
        thesis = (
            f"We maintain our position in {fund_name} ({ticker}) because its "
            f"{five_yr:.1f}% five-year annualized return and {fund['morningstar_rating']}-star "
            f"Morningstar rating reflect a proven long-term strategy, and short-term "
            f"underperformance does not change its strategic role in the portfolio."
        )

    return thesis


# ---------------------------------------------------------------------------
# Full commentary generation
# ---------------------------------------------------------------------------
def generate_full_commentary(portfolio):
    """Generate all three commentary outputs for a portfolio."""
    return {
        "cio_summary": generate_cio_summary(portfolio),
        "advisor_email": generate_advisor_email(portfolio),
        "why_we_held_it": generate_why_we_held_it(portfolio),
    }
