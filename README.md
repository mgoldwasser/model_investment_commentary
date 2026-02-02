# Smart Commentary Scaler

**T. Rowe Price Model Commentary Engine** — a demo app that generates client-ready investment commentary from model portfolio data.

## The Problem

Writing quarterly commentary across dozens of custom model portfolios is a massive time sink for advisory teams. Each client portfolio has different fund allocations, different benchmarks, and needs a different narrative — but the analytical framework is the same.

## The Solution

Paste a raw list of funds, weights, and performance data. The Smart Commentary Scaler generates three outputs instantly:

1. **CIO Summary** — A 2-sentence technical attribution summary (allocation effect vs. selection effect) for the investment committee.
2. **Advisor Email** — A warm, professional client-facing email explaining performance in plain language, ready to send.
3. **"Why We Held It" Blurb** — A 1-sentence defense of the worst-performing fund, focused on the long-term thesis.

## Demo Portfolios

Three pre-built custom portfolios demonstrate the capability:

| Portfolio | Client Profile | Strategy |
|-----------|---------------|----------|
| **Pisanelli Wealth Advisors** | HNW families, ages 45-60, growth + income | Overweight large-cap growth + dividend value |
| **Josh Horesh Family Planning** | Young families, ages 30-45, multi-goal | Barbell: broad growth + all-weather anchor |
| **Pipia Retirement Partners** | Near/post-retirement, ages 60-80 | Conservative income, capital preservation |

## Fund Universe

10 T. Rowe Price funds with realistic data, commentary, and performance metrics:

- PRWCX — Capital Appreciation (Moderate Allocation)
- TRBCX — Blue Chip Growth (Large Cap Growth)
- PRFRX — Floating Rate (Bank Loan)
- PRGFX — Growth Stock (Large Cap Growth)
- PRFDX — Equity Income (Large Cap Value)
- PRNHX — New Horizons (Small/Mid-Cap Growth)
- PRITX — International Stock (Foreign Large Cap Growth)
- TRRCX — Retirement 2030 (Target-Date)
- RPMGX — Mid-Cap Growth (Mid-Cap Growth)
- PRWBX — Short-Term Bond (Short-Term Bond)

## Running the App

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Architecture

```
app.py                 # Streamlit front-end (3 views)
funds.py               # Fund data module (10 TRP funds)
portfolios.py          # 3 custom model portfolios with rationale
commentary_engine.py   # Deterministic commentary generation engine
requirements.txt       # Dependencies
```

The commentary engine is fully deterministic (no LLM required) — it uses template-based logic driven by the portfolio's actual attribution numbers to produce professional, context-aware output.
