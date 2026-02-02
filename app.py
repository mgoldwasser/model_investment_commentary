"""
Smart Commentary Scaler — Streamlit App
T. Rowe Price Model Commentary Engine Demo

Paste a raw list of funds/weights and get client-ready commentary,
or explore pre-built custom portfolios.
"""

import streamlit as st
import pandas as pd

from funds import FUNDS, get_fund, get_fund_name, get_all_tickers
from portfolios import PORTFOLIOS, get_portfolio, get_portfolio_choices
from commentary_engine import (
    generate_cio_summary,
    generate_advisor_email,
    generate_why_we_held_it,
    generate_full_commentary,
)

# ---------------------------------------------------------------------------
# Page config
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Smart Commentary Scaler",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Custom CSS
# ---------------------------------------------------------------------------
st.markdown(
    """
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #003366;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-top: -10px;
        margin-bottom: 30px;
    }
    .metric-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        padding: 20px;
        border-radius: 10px;
        border-left: 4px solid #003366;
        margin-bottom: 15px;
    }
    .positive { color: #28a745; font-weight: 600; }
    .negative { color: #dc3545; font-weight: 600; }
    .commentary-box {
        background-color: #f8f9fa;
        border: 1px solid #dee2e6;
        border-radius: 8px;
        padding: 20px;
        margin: 10px 0;
    }
    .portfolio-rationale {
        background: linear-gradient(135deg, #003366 0%, #004080 100%);
        color: white;
        padding: 25px;
        border-radius: 10px;
        margin: 15px 0;
    }
    .fund-research-card {
        background: #fff;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 15px;
        margin: 8px 0;
    }
</style>
""",
    unsafe_allow_html=True,
)

# ---------------------------------------------------------------------------
# Sidebar
# ---------------------------------------------------------------------------
st.sidebar.markdown("## Smart Commentary Scaler")
st.sidebar.markdown("*T. Rowe Price Model Commentary Engine*")
st.sidebar.markdown("---")

mode = st.sidebar.radio(
    "Choose a view",
    [
        "Portfolio Commentary",
        "Fund Research Library",
        "Custom Portfolio Builder",
    ],
    index=0,
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    "**Demo App** — Built to demonstrate how model portfolio commentary "
    "can be scaled across custom client portfolios."
)


# ---------------------------------------------------------------------------
# Helper: render holdings table
# ---------------------------------------------------------------------------
def render_holdings_table(holdings):
    """Render a styled holdings table."""
    rows = []
    for h in holdings:
        ticker = h["ticker"]
        name = get_fund_name(ticker) if ticker != "CASH" else "Cash & Equivalents"
        rows.append(
            {
                "Fund": name,
                "Ticker": ticker,
                "Weight": f"{h['weight']:.1f}%",
                "Bench Weight": f"{h['benchmark_weight']:.1f}%",
                "Over/Under": f"{h['weight'] - h['benchmark_weight']:+.1f}%",
                "QTD Return": f"{h['qtd_return']:+.2f}%",
                "Bench Return": f"{h['benchmark_return']:+.2f}%",
                "Attribution": f"{h['attribution_bps']:+d} bps",
            }
        )
    df = pd.DataFrame(rows)
    st.dataframe(df, hide_index=True)


# ---------------------------------------------------------------------------
# Helper: render attribution chart
# ---------------------------------------------------------------------------
def render_attribution_chart(holdings):
    """Render a horizontal bar chart of attribution by fund."""
    data = []
    for h in holdings:
        if h["ticker"] == "CASH":
            continue
        data.append(
            {
                "Fund": h["ticker"],
                "Attribution (bps)": h["attribution_bps"],
            }
        )
    df = pd.DataFrame(data).sort_values("Attribution (bps)")
    st.bar_chart(df, x="Fund", y="Attribution (bps)", horizontal=True)


# ===========================================================================
# MODE 1: Portfolio Commentary
# ===========================================================================
if mode == "Portfolio Commentary":
    st.markdown('<p class="main-header">Smart Commentary Scaler</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">Select a client portfolio to generate CIO-quality commentary in seconds.</p>',
        unsafe_allow_html=True,
    )

    # Portfolio selector
    choices = get_portfolio_choices()
    selected_key = st.selectbox(
        "Select Client Portfolio",
        options=list(choices.keys()),
        format_func=lambda k: choices[k],
    )

    portfolio = get_portfolio(selected_key)

    if portfolio:
        # --- Portfolio Overview ---
        st.markdown("---")
        st.markdown(f"### {portfolio['name']}")
        st.markdown(f"**Benchmark:** {portfolio['benchmark']}  |  **Period:** {portfolio['quarter']}")

        # Rationale card
        st.markdown(
            f'<div class="portfolio-rationale">'
            f"<strong>Why This Portfolio Was Created</strong><br><br>"
            f"{portfolio['description']}"
            f"</div>",
            unsafe_allow_html=True,
        )

        # --- Key Metrics ---
        col1, col2, col3 = st.columns(3)
        excess = portfolio["total_excess_return_bps"]
        with col1:
            st.metric(
                "Portfolio Return",
                f"{portfolio['total_portfolio_return']:+.2f}%",
            )
        with col2:
            st.metric(
                "Benchmark Return",
                f"{portfolio['total_benchmark_return']:+.2f}%",
            )
        with col3:
            st.metric(
                "Excess Return",
                f"{excess:+d} bps",
                delta=f"{'Outperformed' if excess >= 0 else 'Underperformed'}",
                delta_color="normal" if excess >= 0 else "inverse",
            )

        # --- Holdings Table ---
        st.markdown("### Holdings & Attribution")
        render_holdings_table(portfolio["holdings"])

        # --- Attribution Chart ---
        st.markdown("### Attribution Waterfall")
        render_attribution_chart(portfolio["holdings"])

        # --- Generate Commentary ---
        st.markdown("---")
        st.markdown("## Generated Commentary")
        st.markdown(
            "*Click the button below to generate all three commentary outputs.*"
        )

        if st.button("Generate Commentary", type="primary", use_container_width=True):
            commentary = generate_full_commentary(portfolio)

            # Tab layout for the three outputs
            tab1, tab2, tab3 = st.tabs(
                ["CIO Summary", "Advisor Email", "Why We Held It"]
            )

            with tab1:
                st.markdown("#### CIO Technical Summary")
                st.markdown(
                    "*2-sentence attribution-focused summary for the investment committee.*"
                )
                st.markdown(
                    f'<div class="commentary-box">{commentary["cio_summary"]}</div>',
                    unsafe_allow_html=True,
                )

            with tab2:
                st.markdown("#### Client-Facing Advisor Email")
                st.markdown(
                    "*Ready-to-send email in a warm, professional T. Rowe Price voice.*"
                )
                st.text(commentary["advisor_email"])

            with tab3:
                st.markdown("#### Why We Held It")
                st.markdown(
                    "*1-sentence defense of the worst-performing fund.*"
                )
                # Identify worst fund for display
                non_cash = [
                    h for h in portfolio["holdings"] if h["ticker"] != "CASH"
                ]
                worst = min(non_cash, key=lambda h: h["attribution_bps"])
                worst_name = get_fund_name(worst["ticker"])

                st.warning(
                    f"**Worst Performer:** {worst_name} ({worst['ticker']}) — "
                    f"Attribution: {worst['attribution_bps']:+d} bps"
                )
                st.markdown(
                    f'<div class="commentary-box">{commentary["why_we_held_it"]}</div>',
                    unsafe_allow_html=True,
                )

        # --- Per-Fund Narratives ---
        st.markdown("---")
        st.markdown("### Fund-by-Fund Narrative")
        for h in portfolio["holdings"]:
            ticker = h["ticker"]
            if ticker == "CASH":
                continue
            fund_name = get_fund_name(ticker)
            attr_bps = h["attribution_bps"]
            color = "positive" if attr_bps >= 0 else "negative"
            st.markdown(
                f"**{fund_name} ({ticker})** — "
                f'<span class="{color}">{attr_bps:+d} bps</span>',
                unsafe_allow_html=True,
            )
            st.markdown(f"> {h['narrative']}")


# ===========================================================================
# MODE 2: Fund Research Library
# ===========================================================================
elif mode == "Fund Research Library":
    st.markdown('<p class="main-header">Fund Research Library</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">10 T. Rowe Price funds commonly used in model portfolios.</p>',
        unsafe_allow_html=True,
    )

    # Summary table
    summary_rows = []
    for ticker, fund in FUNDS.items():
        summary_rows.append(
            {
                "Ticker": ticker,
                "Fund Name": fund["name"],
                "Category": fund["category"],
                "Expense Ratio": f"{fund['expense_ratio']:.2f}%",
                "Morningstar": f"{'★' * fund['morningstar_rating']}",
                "YTD Return": f"{fund['ytd_return']:+.2f}%",
                "5Y Ann.": f"{fund['five_year_return']:+.2f}%",
                "Yield": f"{fund['trailing_yield']:.2f}%",
            }
        )
    df = pd.DataFrame(summary_rows)
    st.dataframe(df, hide_index=True)

    st.markdown("---")

    # Detailed cards
    for ticker, fund in FUNDS.items():
        with st.expander(f"{fund['name']} ({ticker}) — {fund['category']}"):
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("YTD Return", f"{fund['ytd_return']:+.2f}%")
            with col2:
                st.metric("5Y Annualized", f"{fund['five_year_return']:+.2f}%")
            with col3:
                st.metric("Trailing Yield", f"{fund['trailing_yield']:.2f}%")
            with col4:
                st.metric("Expense Ratio", f"{fund['expense_ratio']:.2f}%")

            st.markdown(f"**Manager:** {fund['manager']}")
            st.markdown(f"**Benchmark:** {fund['benchmark']}")
            st.markdown(f"**Strategy:** {fund['strategy']}")
            st.markdown(f"**Latest Commentary:** {fund['commentary']}")


# ===========================================================================
# MODE 3: Custom Portfolio Builder
# ===========================================================================
elif mode == "Custom Portfolio Builder":
    st.markdown('<p class="main-header">Custom Portfolio Builder</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">'
        "Build a custom portfolio and generate instant commentary. "
        "Paste your holdings or use the form below."
        "</p>",
        unsafe_allow_html=True,
    )

    st.markdown("### Quick Entry")
    st.markdown(
        "Enter fund tickers, weights, quarterly returns, benchmark returns, "
        "and benchmark weights — then generate commentary."
    )

    # Dynamic form
    if "custom_holdings" not in st.session_state:
        st.session_state.custom_holdings = [
            {"ticker": "TRBCX", "weight": 30.0, "bench_weight": 25.0, "qtd_return": 12.40, "bench_return": 10.20},
            {"ticker": "PRWCX", "weight": 25.0, "bench_weight": 25.0, "qtd_return": 4.50, "bench_return": 4.10},
            {"ticker": "PRFRX", "weight": 15.0, "bench_weight": 15.0, "qtd_return": 1.90, "bench_return": 2.50},
            {"ticker": "PRFDX", "weight": 15.0, "bench_weight": 15.0, "qtd_return": 3.80, "bench_return": 3.20},
            {"ticker": "PRWBX", "weight": 10.0, "bench_weight": 15.0, "qtd_return": 1.30, "bench_return": 1.10},
            {"ticker": "CASH",  "weight": 5.0,  "bench_weight": 5.0,  "qtd_return": 1.30, "bench_return": 1.30},
        ]

    available_tickers = get_all_tickers() + ["CASH"]

    client_name = st.text_input("Client / Portfolio Name", value="My Custom Portfolio")
    benchmark_name = st.text_input("Benchmark", value="60% S&P 500 / 40% Bloomberg US Agg")

    st.markdown("#### Holdings")

    edited_holdings = []
    for i, h in enumerate(st.session_state.custom_holdings):
        cols = st.columns([2, 1, 1, 1, 1, 0.5])
        with cols[0]:
            ticker = st.selectbox(
                "Fund",
                options=available_tickers,
                index=available_tickers.index(h["ticker"]) if h["ticker"] in available_tickers else 0,
                key=f"ticker_{i}",
                label_visibility="collapsed" if i > 0 else "visible",
            )
        with cols[1]:
            weight = st.number_input(
                "Weight %",
                value=h["weight"],
                min_value=0.0,
                max_value=100.0,
                step=1.0,
                key=f"weight_{i}",
                label_visibility="collapsed" if i > 0 else "visible",
            )
        with cols[2]:
            bench_weight = st.number_input(
                "Bench Wt %",
                value=h["bench_weight"],
                min_value=0.0,
                max_value=100.0,
                step=1.0,
                key=f"bench_weight_{i}",
                label_visibility="collapsed" if i > 0 else "visible",
            )
        with cols[3]:
            qtd = st.number_input(
                "QTD Ret %",
                value=h["qtd_return"],
                step=0.1,
                key=f"qtd_{i}",
                format="%.2f",
                label_visibility="collapsed" if i > 0 else "visible",
            )
        with cols[4]:
            bench_ret = st.number_input(
                "Bench Ret %",
                value=h["bench_return"],
                step=0.1,
                key=f"bench_ret_{i}",
                format="%.2f",
                label_visibility="collapsed" if i > 0 else "visible",
            )
        with cols[5]:
            if i > 0:
                if st.button("X", key=f"remove_{i}"):
                    st.session_state.custom_holdings.pop(i)
                    st.rerun()

        # Compute attribution (simplified: weight * (return - bench_return) * 100)
        attr_bps = round((weight / 100.0) * (qtd - bench_ret) * 100)
        edited_holdings.append(
            {
                "ticker": ticker,
                "weight": weight,
                "benchmark_weight": bench_weight,
                "qtd_return": qtd,
                "benchmark_return": bench_ret,
                "attribution_bps": attr_bps,
                "narrative": f"{get_fund_name(ticker) if ticker != 'CASH' else 'Cash'} contributed {attr_bps:+d} bps to portfolio excess return.",
            }
        )

    if st.button("+ Add Holding"):
        st.session_state.custom_holdings.append(
            {"ticker": "PRGFX", "weight": 10.0, "bench_weight": 10.0, "qtd_return": 5.0, "bench_return": 5.0}
        )
        st.rerun()

    # Compute totals
    total_weight = sum(h["weight"] for h in edited_holdings)
    total_port_return = sum(
        h["weight"] / 100.0 * h["qtd_return"] for h in edited_holdings
    )
    total_bench_return = sum(
        h["benchmark_weight"] / 100.0 * h["benchmark_return"]
        for h in edited_holdings
    )
    total_excess_bps = round((total_port_return - total_bench_return) * 100)

    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        color = "normal" if abs(total_weight - 100.0) < 0.1 else "off"
        st.metric("Total Weight", f"{total_weight:.1f}%")
    with col2:
        st.metric("Portfolio Return", f"{total_port_return:+.2f}%")
    with col3:
        st.metric("Benchmark Return", f"{total_bench_return:+.2f}%")
    with col4:
        st.metric(
            "Excess Return",
            f"{total_excess_bps:+d} bps",
            delta="Outperformed" if total_excess_bps >= 0 else "Underperformed",
            delta_color="normal" if total_excess_bps >= 0 else "inverse",
        )

    if abs(total_weight - 100.0) > 0.5:
        st.warning(f"Total weight is {total_weight:.1f}% — should sum to 100%.")

    # Build custom portfolio object
    custom_portfolio = {
        "name": client_name,
        "client": client_name,
        "description": "Custom portfolio built via the Smart Commentary Scaler.",
        "benchmark": benchmark_name,
        "quarter": "Q4 2024",
        "holdings": edited_holdings,
        "total_portfolio_return": round(total_port_return, 2),
        "total_benchmark_return": round(total_bench_return, 2),
        "total_excess_return_bps": total_excess_bps,
    }

    st.markdown("---")
    if st.button("Generate Commentary", type="primary", use_container_width=True):
        commentary = generate_full_commentary(custom_portfolio)

        tab1, tab2, tab3 = st.tabs(
            ["CIO Summary", "Advisor Email", "Why We Held It"]
        )

        with tab1:
            st.markdown("#### CIO Technical Summary")
            st.markdown(
                f'<div class="commentary-box">{commentary["cio_summary"]}</div>',
                unsafe_allow_html=True,
            )

        with tab2:
            st.markdown("#### Client-Facing Advisor Email")
            st.text(commentary["advisor_email"])

        with tab3:
            st.markdown("#### Why We Held It")
            non_cash = [
                h for h in edited_holdings if h["ticker"] != "CASH"
            ]
            if non_cash:
                worst = min(non_cash, key=lambda h: h["attribution_bps"])
                worst_name = get_fund_name(worst["ticker"]) if worst["ticker"] != "CASH" else "Cash"
                st.warning(
                    f"**Worst Performer:** {worst_name} ({worst['ticker']}) — "
                    f"Attribution: {worst['attribution_bps']:+d} bps"
                )
            st.markdown(
                f'<div class="commentary-box">{commentary["why_we_held_it"]}</div>',
                unsafe_allow_html=True,
            )
