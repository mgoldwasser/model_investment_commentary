"""
T. Rowe Price Fund Data Module
Contains realistic data for 10 common T. Rowe Price funds used in model portfolios.
"""

FUNDS = {
    "PRWCX": {
        "name": "T. Rowe Price Capital Appreciation Fund",
        "ticker": "PRWCX",
        "category": "Moderate Allocation (Multi-Asset)",
        "expense_ratio": 0.73,
        "manager": "David Giroux, CFA",
        "strategy": (
            "Flexible multi-asset approach combining equities, fixed income, and "
            "other securities with a value-oriented lens. Provides downside cushioning "
            "through fixed-income holdings and active cash positioning."
        ),
        "benchmark": "S&P 500 / Bloomberg US Agg 60/40 Blend",
        "morningstar_rating": 5,
        "ytd_return": 12.69,
        "one_year_return": 12.69,
        "three_year_return": 8.42,
        "five_year_return": 10.55,
        "trailing_yield": 1.45,
        "commentary": (
            "Capital Appreciation set a historic record with 17 consecutive years of "
            "outperforming its Morningstar peer group average under the same manager — "
            "the longest such streak among all U.S. equity or multi-asset funds ever "
            "analyzed (3,000+ funds since 1925). Won the 2024 Lipper Fund Classification "
            "Award for Best Mixed-Asset Target Allocation Growth Fund."
        ),
    },
    "TRBCX": {
        "name": "T. Rowe Price Blue Chip Growth Fund",
        "ticker": "TRBCX",
        "category": "Large Cap Growth",
        "expense_ratio": 0.69,
        "manager": "Paul Greene",
        "strategy": (
            "Invests at least 80% of net assets in large- and mid-cap blue chip growth "
            "companies with leading market positions, seasoned management, and strong "
            "financial fundamentals. Concentrated, conviction-driven with only 15% turnover."
        ),
        "benchmark": "Russell 1000 Growth Index",
        "morningstar_rating": 5,
        "ytd_return": 35.63,
        "one_year_return": 35.63,
        "three_year_return": 12.80,
        "five_year_return": 18.45,
        "trailing_yield": 0.22,
        "commentary": (
            "Blue Chip Growth delivered exceptional returns in 2024, driven by concentrated "
            "positions in mega-cap technology and AI-related companies. Portfolio turnover of "
            "only 15% (vs. 51% category average) reflects a patient, high-conviction approach. "
            "Morningstar notes it 'remains one of the better choices in a deep category.'"
        ),
    },
    "PRFRX": {
        "name": "T. Rowe Price Floating Rate Fund",
        "ticker": "PRFRX",
        "category": "Bank Loan / Floating Rate",
        "expense_ratio": 0.76,
        "manager": "Paul Massaro",
        "strategy": (
            "Seeks high current income via floating rate loans and debt securities. "
            "At least 80% in floating rate instruments that adjust with prevailing rates, "
            "providing a natural hedge against rising interest rates. Most loans rated "
            "below investment grade."
        ),
        "benchmark": "Morningstar LSTA US Leveraged Loan Index",
        "morningstar_rating": 4,
        "ytd_return": 8.74,
        "one_year_return": 8.74,
        "three_year_return": 7.10,
        "five_year_return": 5.85,
        "trailing_yield": 7.01,
        "commentary": (
            "Floating Rate continued to deliver strong income generation with a 7.01% "
            "trailing yield. The fund's floating rate structure proved advantageous during "
            "the elevated rate environment. Morningstar called it a fund with a 'well-earned "
            "spot among the best bank-loan strategies.'"
        ),
    },
    "PRGFX": {
        "name": "T. Rowe Price Growth Stock Fund",
        "ticker": "PRGFX",
        "category": "Large Cap Growth",
        "expense_ratio": 0.65,
        "manager": "Joe Fath",
        "strategy": (
            "One of the longest-running growth funds (since 1950). Invests at least 80% "
            "in stocks of companies with growth characteristics, benchmarked against the "
            "Russell 1000 Growth Index."
        ),
        "benchmark": "Russell 1000 Growth Index",
        "morningstar_rating": 3,
        "ytd_return": 29.59,
        "one_year_return": 29.59,
        "three_year_return": 7.25,
        "five_year_return": 9.36,
        "trailing_yield": 0.18,
        "commentary": (
            "Growth Stock bounced back strongly in 2024 after a challenging 2022 drawdown "
            "(-40.14%). The fund is still recovering on a trailing 5-year basis but has shown "
            "strong stock selection in secular growth themes including AI infrastructure."
        ),
    },
    "PRFDX": {
        "name": "T. Rowe Price Equity Income Fund",
        "ticker": "PRFDX",
        "category": "Large Cap Value",
        "expense_ratio": 0.65,
        "manager": "John Linehan",
        "strategy": (
            "Seeks high dividend income and long-term capital growth. Invests at least 80% "
            "in U.S.-listed common stocks with emphasis on large-cap dividend payers that "
            "are believed to be undervalued. Yield typically exceeds the Russell 1000 Value Index."
        ),
        "benchmark": "Russell 1000 Value Index",
        "morningstar_rating": 4,
        "ytd_return": 11.88,
        "one_year_return": 11.88,
        "three_year_return": 9.05,
        "five_year_return": 8.70,
        "trailing_yield": 1.64,
        "commentary": (
            "Equity Income demonstrated its defensive qualities, delivering consistent income "
            "with a 1.64% trailing yield above the category average. The fund notably "
            "outperformed in 2025 YTD (+10.32% vs. +4.44% category), proving its value "
            "orientation provides ballast during growth-led market rotations."
        ),
    },
    "PRNHX": {
        "name": "T. Rowe Price New Horizons Fund",
        "ticker": "PRNHX",
        "category": "Small/Mid-Cap Growth",
        "expense_ratio": 0.79,
        "manager": "Shaun Currie",
        "strategy": (
            "Seeks long-term capital growth by investing in small, rapidly growing companies "
            "early in their life cycle. Also targets companies with accelerating earnings due "
            "to new management, products, or structural economic changes. Benchmarked to "
            "Russell 2000 Growth."
        ),
        "benchmark": "Russell 2000 Growth Index",
        "morningstar_rating": 3,
        "ytd_return": 3.86,
        "one_year_return": 3.86,
        "three_year_return": -2.15,
        "five_year_return": 4.90,
        "trailing_yield": 0.10,
        "commentary": (
            "New Horizons underperformed its category in 2024 amid a market heavily favoring "
            "mega-cap names. A recent management transition (Shaun Currie taking over from "
            "Joshua Spencer) adds a watch-item, though the deep bench of 315 holdings and "
            "T. Rowe's small-cap research franchise remain strong structural advantages."
        ),
    },
    "PRITX": {
        "name": "T. Rowe Price International Stock Fund",
        "ticker": "PRITX",
        "category": "Foreign Large Cap Growth",
        "expense_ratio": 0.83,
        "manager": "Richard Clattenburg",
        "strategy": (
            "Seeks long-term growth through investments in established non-U.S. companies. "
            "Diversifies broadly across developed and emerging markets (at least 5 countries). "
            "~89% in foreign issues with a focus on large-cap international equities."
        ),
        "benchmark": "MSCI EAFE Index",
        "morningstar_rating": 4,
        "ytd_return": 3.44,
        "one_year_return": 3.44,
        "three_year_return": 2.85,
        "five_year_return": 5.20,
        "trailing_yield": 1.30,
        "commentary": (
            "International Stock lagged the MSCI EAFE benchmark modestly in 2024 but has "
            "shown a strong 2025 rebound (YTD ~17-18%). Morningstar values its blend of "
            "'conservative characteristics as well as adventurous ones.' Currency headwinds "
            "were the primary drag on 2024 results."
        ),
    },
    "TRRCX": {
        "name": "T. Rowe Price Retirement 2030 Fund",
        "ticker": "TRRCX",
        "category": "Target-Date 2030",
        "expense_ratio": 0.59,
        "manager": "Wyatt Lee, Kimberly DeDominicis",
        "strategy": (
            "Fund-of-funds with a diversified portfolio of T. Rowe Price equity and fixed "
            "income funds. Glide path targets ~55% equity at the 2030 target date, declining "
            "over the following 30 years. Tactical deviations limited to +/- 5%."
        ),
        "benchmark": "S&P Target Date 2030 Index",
        "morningstar_rating": 4,
        "ytd_return": 10.71,
        "one_year_return": 10.71,
        "three_year_return": 5.60,
        "five_year_return": 8.83,
        "trailing_yield": 2.27,
        "commentary": (
            "Retirement 2030 continued its best-in-class target-date track record, outpacing "
            "the category average. Morningstar notes the series' 'skilled managers, deep "
            "resources, and research-focused strategy make it one of the strongest target-date "
            "options around.'"
        ),
    },
    "RPMGX": {
        "name": "T. Rowe Price Mid-Cap Growth Fund",
        "ticker": "RPMGX",
        "category": "Mid-Cap Growth",
        "expense_ratio": 0.74,
        "manager": "Don Easley",
        "strategy": (
            "Seeks long-term capital appreciation by investing at least 80% in mid-cap "
            "stocks with faster-than-average expected earnings growth. Mid-cap defined "
            "by the S&P MidCap 400 or Russell Midcap Growth Index range."
        ),
        "benchmark": "Russell Midcap Growth Index",
        "morningstar_rating": 3,
        "ytd_return": 2.61,
        "one_year_return": 2.61,
        "three_year_return": 1.85,
        "five_year_return": 7.07,
        "trailing_yield": 0.15,
        "commentary": (
            "Mid-Cap Growth saw muted returns as the market's concentration in mega-cap "
            "tech penalized mid-cap strategies broadly. However, with top holdings in Hilton "
            "Worldwide, Illumina, and DexCom, the fund remains positioned for a mid-cap "
            "recovery cycle."
        ),
    },
    "PRWBX": {
        "name": "T. Rowe Price Short-Term Bond Fund",
        "ticker": "PRWBX",
        "category": "Short-Term Bond",
        "expense_ratio": 0.47,
        "manager": "Michael Reinartz, Steven Kohlenstein",
        "strategy": (
            "Seeks high income with minimal principal fluctuation and liquidity. Invests "
            "at least 80% in bonds with average effective maturity under three years. "
            "Includes corporate bonds, government securities, asset- and mortgage-backed "
            "securities."
        ),
        "benchmark": "Bloomberg 1-3 Year U.S. Aggregate Index",
        "morningstar_rating": 4,
        "ytd_return": 5.06,
        "one_year_return": 5.06,
        "three_year_return": 3.15,
        "five_year_return": 2.80,
        "trailing_yield": 4.50,
        "commentary": (
            "Short-Term Bond significantly outperformed its category (YTD +4.32% vs. +0.44% "
            "category average) by actively managing credit exposure and duration. The fund "
            "provides essential stability and liquidity within diversified portfolios."
        ),
    },
}


def get_fund(ticker):
    """Return fund data for a given ticker."""
    return FUNDS.get(ticker.upper())


def get_all_tickers():
    """Return list of all available fund tickers."""
    return list(FUNDS.keys())


def get_fund_name(ticker):
    """Return the display name for a fund."""
    fund = FUNDS.get(ticker.upper())
    return fund["name"] if fund else ticker
