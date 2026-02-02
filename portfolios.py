"""
Custom Model Portfolios
Three dummy portfolios demonstrating the Smart Commentary Scaler.
Each portfolio is tailored to a specific client with a clear rationale.
"""

PORTFOLIOS = {
    "pisanelli": {
        "name": "Pisanelli Wealth Advisors — Growth & Income Model",
        "client": "Pisanelli Wealth Advisors",
        "description": (
            "Pisanelli Wealth Advisors serves high-net-worth families in the Northeast "
            "who are still in their peak earning years (ages 45-60). These clients want "
            "their portfolios to grow aggressively but also generate enough income to fund "
            "annual charitable giving commitments and lifestyle distributions. This model "
            "overweights large-cap growth to capture secular trends in technology and "
            "healthcare innovation, while pairing it with a meaningful allocation to "
            "dividend-paying value stocks and floating rate income for yield stability. "
            "The small allocation to international equities provides diversification "
            "without introducing excessive currency risk — a key concern for clients "
            "whose liabilities are entirely USD-denominated."
        ),
        "benchmark": "60% S&P 500 / 40% Bloomberg US Agg",
        "quarter": "Q4 2024",
        "holdings": [
            {
                "ticker": "TRBCX",
                "weight": 30.0,
                "benchmark_weight": 25.0,
                "qtd_return": 12.40,
                "benchmark_return": 10.20,
                "attribution_bps": 66,
                "narrative": (
                    "Blue Chip Growth was the standout performer this quarter, driven by "
                    "concentrated positions in NVIDIA and Microsoft as AI infrastructure "
                    "spending accelerated. The overweight vs. benchmark contributed +66 bps "
                    "as large-cap growth leadership continued."
                ),
            },
            {
                "ticker": "PRWCX",
                "weight": 25.0,
                "benchmark_weight": 25.0,
                "qtd_return": 4.50,
                "benchmark_return": 4.10,
                "attribution_bps": 10,
                "narrative": (
                    "Capital Appreciation's flexible allocation added modest value through "
                    "stock selection in industrials and a well-timed reduction in duration. "
                    "At benchmark weight, its outperformance contributed +10 bps."
                ),
            },
            {
                "ticker": "PRFDX",
                "weight": 15.0,
                "benchmark_weight": 10.0,
                "qtd_return": 3.80,
                "benchmark_return": 3.20,
                "attribution_bps": 19,
                "narrative": (
                    "Equity Income outperformed its value benchmark as energy and financial "
                    "holdings rallied on expectations for deregulation. The overweight added "
                    "+19 bps to portfolio return."
                ),
            },
            {
                "ticker": "PRFRX",
                "weight": 10.0,
                "benchmark_weight": 15.0,
                "qtd_return": 1.90,
                "benchmark_return": 2.50,
                "attribution_bps": -9,
                "narrative": (
                    "Floating Rate modestly detracted as credit spreads tightened and the "
                    "fund's higher-quality loan bias meant less participation in the rally "
                    "of lower-rated credits. The underweight partially offset the drag."
                ),
            },
            {
                "ticker": "PRITX",
                "weight": 10.0,
                "benchmark_weight": 15.0,
                "qtd_return": -1.20,
                "benchmark_return": 0.50,
                "attribution_bps": -22,
                "narrative": (
                    "International Stock was the primary detractor, hurt by a strengthening "
                    "U.S. dollar and European industrial weakness. The underweight position "
                    "limited total portfolio damage."
                ),
            },
            {
                "ticker": "PRWBX",
                "weight": 5.0,
                "benchmark_weight": 5.0,
                "qtd_return": 1.30,
                "benchmark_return": 1.10,
                "attribution_bps": 1,
                "narrative": (
                    "Short-Term Bond provided stable income with negligible tracking error. "
                    "Serves as the portfolio's liquidity sleeve for anticipated distributions."
                ),
            },
            {
                "ticker": "CASH",
                "weight": 5.0,
                "benchmark_weight": 5.0,
                "qtd_return": 1.30,
                "benchmark_return": 1.30,
                "attribution_bps": 0,
                "narrative": "Cash held at money market rates for liquidity.",
            },
        ],
        "total_portfolio_return": 5.85,
        "total_benchmark_return": 5.20,
        "total_excess_return_bps": 65,
    },
    "horesh": {
        "name": "Josh Horesh Family Planning — Balanced Growth Model",
        "client": "Josh Horesh Family Planning",
        "description": (
            "Josh Horesh's clients are young families (ages 30-45) saving for a mix of "
            "goals: college funding, first home down payments, and long-term retirement "
            "accumulation. The planning horizon is 15-25 years, which allows for meaningful "
            "equity exposure but requires guardrails against catastrophic drawdowns that "
            "would derail near-term goals. This model uses a barbell approach: a core of "
            "broad growth funds (Blue Chip Growth and Growth Stock for large-cap exposure, "
            "New Horizons for small-cap alpha) paired with a significant allocation to "
            "Capital Appreciation, which acts as an all-weather anchor. Mid-Cap Growth adds "
            "a return kicker in the asset class most often overlooked by index investors. "
            "The target-date allocation provides built-in glide-path discipline for clients "
            "who want a 'set it and forget it' component."
        ),
        "benchmark": "70% Russell 3000 / 30% Bloomberg US Agg",
        "quarter": "Q4 2024",
        "holdings": [
            {
                "ticker": "PRWCX",
                "weight": 25.0,
                "benchmark_weight": 20.0,
                "qtd_return": 4.50,
                "benchmark_return": 4.10,
                "attribution_bps": 20,
                "narrative": (
                    "Capital Appreciation continued its remarkable consistency, outperforming "
                    "through tactical equity selection and duration management. The overweight "
                    "contributed +20 bps."
                ),
            },
            {
                "ticker": "TRBCX",
                "weight": 20.0,
                "benchmark_weight": 20.0,
                "qtd_return": 12.40,
                "benchmark_return": 10.20,
                "attribution_bps": 44,
                "narrative": (
                    "Blue Chip Growth delivered the quarter's largest absolute contribution, "
                    "benefiting from its concentrated mega-cap growth positioning. Strong "
                    "stock selection in semiconductors and cloud computing drove outperformance."
                ),
            },
            {
                "ticker": "PRGFX",
                "weight": 15.0,
                "benchmark_weight": 15.0,
                "qtd_return": 9.80,
                "benchmark_return": 10.20,
                "attribution_bps": -6,
                "narrative": (
                    "Growth Stock slightly lagged the benchmark due to an underweight in "
                    "the top-performing mega-cap names relative to Blue Chip Growth. Still "
                    "delivered a strong absolute quarter at +9.80%."
                ),
            },
            {
                "ticker": "PRNHX",
                "weight": 10.0,
                "benchmark_weight": 10.0,
                "qtd_return": -2.50,
                "benchmark_return": 1.80,
                "attribution_bps": -43,
                "narrative": (
                    "New Horizons was the quarter's largest detractor. Small-cap growth "
                    "sold off broadly as rate-cut expectations were pushed out, and the "
                    "recent manager transition created additional uncertainty."
                ),
            },
            {
                "ticker": "RPMGX",
                "weight": 10.0,
                "benchmark_weight": 10.0,
                "qtd_return": 0.80,
                "benchmark_return": 3.50,
                "attribution_bps": -27,
                "narrative": (
                    "Mid-Cap Growth underperformed as the mid-cap space continued to face "
                    "headwinds from market concentration in mega-cap tech. Healthcare "
                    "holdings (DexCom, Illumina) weighed on relative results."
                ),
            },
            {
                "ticker": "TRRCX",
                "weight": 15.0,
                "benchmark_weight": 20.0,
                "qtd_return": 3.80,
                "benchmark_return": 3.50,
                "attribution_bps": 2,
                "narrative": (
                    "Retirement 2030 provided steady, diversified returns in line with its "
                    "glide-path allocation. The slight outperformance reflects the quality "
                    "of underlying T. Rowe Price sub-funds."
                ),
            },
            {
                "ticker": "CASH",
                "weight": 5.0,
                "benchmark_weight": 5.0,
                "qtd_return": 1.30,
                "benchmark_return": 1.30,
                "attribution_bps": 0,
                "narrative": "Cash for near-term goal funding (tuition, down payment reserves).",
            },
        ],
        "total_portfolio_return": 5.22,
        "total_benchmark_return": 5.32,
        "total_excess_return_bps": -10,
    },
    "pipia": {
        "name": "Pipia Retirement Partners — Conservative Income Model",
        "client": "Pipia Retirement Partners",
        "description": (
            "Pipia Retirement Partners specializes in clients who are within 5 years of "
            "retirement or already retired (ages 60-80). Capital preservation and income "
            "generation are the primary objectives — these clients are drawing down their "
            "portfolios, so sequence-of-returns risk is the dominant concern. This model "
            "overweights income-generating and low-volatility strategies: Equity Income for "
            "dividend growth, Floating Rate for high current income with limited duration "
            "risk, and Short-Term Bond for stability. Capital Appreciation serves as the "
            "equity anchor because its multi-asset flexibility provides equity-like upside "
            "with bond-like downside. The international allocation is kept minimal — these "
            "clients have no appetite for currency volatility. The model is designed to "
            "generate ~3-4% annual income while preserving purchasing power against inflation."
        ),
        "benchmark": "40% S&P 500 / 60% Bloomberg US Agg",
        "quarter": "Q4 2024",
        "holdings": [
            {
                "ticker": "PRWCX",
                "weight": 20.0,
                "benchmark_weight": 15.0,
                "qtd_return": 4.50,
                "benchmark_return": 4.10,
                "attribution_bps": 17,
                "narrative": (
                    "Capital Appreciation's all-weather approach was the top contributor. "
                    "Its embedded fixed-income allocation provided downside protection "
                    "while equity selection in industrials and healthcare added alpha."
                ),
            },
            {
                "ticker": "PRFDX",
                "weight": 20.0,
                "benchmark_weight": 15.0,
                "qtd_return": 3.80,
                "benchmark_return": 3.20,
                "attribution_bps": 22,
                "narrative": (
                    "Equity Income was a strong contributor, benefiting from the value "
                    "rotation into financials and energy. The 1.64% trailing yield provides "
                    "reliable income for client distributions."
                ),
            },
            {
                "ticker": "PRFRX",
                "weight": 15.0,
                "benchmark_weight": 15.0,
                "qtd_return": 1.90,
                "benchmark_return": 2.50,
                "attribution_bps": -9,
                "narrative": (
                    "Floating Rate modestly underperformed the loan index as the fund's "
                    "quality bias meant less participation in the lower-rated credit rally. "
                    "However, the 7.01% yield continues to be the portfolio's primary "
                    "income engine."
                ),
            },
            {
                "ticker": "PRWBX",
                "weight": 20.0,
                "benchmark_weight": 25.0,
                "qtd_return": 1.30,
                "benchmark_return": 1.10,
                "attribution_bps": -2,
                "narrative": (
                    "Short-Term Bond provided stable returns with minimal volatility. "
                    "The slight underweight vs. benchmark reflected a tactical shift "
                    "toward equities earlier in the quarter."
                ),
            },
            {
                "ticker": "TRBCX",
                "weight": 10.0,
                "benchmark_weight": 10.0,
                "qtd_return": 12.40,
                "benchmark_return": 10.20,
                "attribution_bps": 22,
                "narrative": (
                    "Blue Chip Growth — the model's growth engine — delivered a strong "
                    "quarter. While only 10% of the portfolio, its outsized absolute "
                    "return made it the second-largest contributor to excess return."
                ),
            },
            {
                "ticker": "PRITX",
                "weight": 5.0,
                "benchmark_weight": 10.0,
                "qtd_return": -1.20,
                "benchmark_return": 0.50,
                "attribution_bps": -6,
                "narrative": (
                    "International Stock detracted as U.S. dollar strength eroded foreign "
                    "returns. The significant underweight limited the damage — a deliberate "
                    "positioning for clients with no tolerance for FX volatility."
                ),
            },
            {
                "ticker": "CASH",
                "weight": 10.0,
                "benchmark_weight": 10.0,
                "qtd_return": 1.30,
                "benchmark_return": 1.30,
                "attribution_bps": 0,
                "narrative": (
                    "Elevated cash position supports monthly distribution needs and "
                    "provides optionality for opportunistic rebalancing."
                ),
            },
        ],
        "total_portfolio_return": 3.48,
        "total_benchmark_return": 3.04,
        "total_excess_return_bps": 44,
    },
}


def get_portfolio(key):
    """Return a portfolio by its key."""
    return PORTFOLIOS.get(key)


def get_all_portfolio_keys():
    """Return all available portfolio keys."""
    return list(PORTFOLIOS.keys())


def get_portfolio_choices():
    """Return dict of key -> display name for portfolio selection."""
    return {k: v["name"] for k, v in PORTFOLIOS.items()}
