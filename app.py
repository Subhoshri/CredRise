import streamlit as st
from scoring import compute_score, compute_loan_range, get_confidence, get_risk_level
from insights import get_reasons, get_suggestions
from comparison import show_comparison

st.set_page_config(
    page_title="CredRise: Credit for Everyone",
    page_icon="🏦",
    layout="wide",
    initial_sidebar_state="expanded",
)

with st.sidebar:
    st.image("https://img.icons8.com/fluency/96/bank-building.png", width=60)
    st.title("CredRise")
    st.caption("AI-Driven Alternative Credit Scoring")
    st.divider()
    page = st.radio(
        "Navigate",
        ["My Credit Profile", "Compare Two Users", "About CredRise"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Demo prototype, synthetic data only. Not financial advice.")
    st.caption("UCO Bank Hackathon 2026 | Team DedSec")

if "My Credit Profile" in page:
    st.title("My Credit Profile")
    st.write("Answer a few questions. CredRise builds your credit identity, no CIBIL needed.")
    st.divider()

    col_form, col_gap, col_result = st.columns([2, 0.2, 2])

    with col_form:
        st.subheader("Financial Details")
        income = st.number_input("Monthly Income (₹)", min_value=0, step=500, value=25000)
        expenses = st.number_input("Monthly Expenses (₹)", min_value=0, step=500, value=18000)
        employment = st.selectbox(
            "Employment type",
            ["Salaried", "Self-employed / Freelancer", "Daily wage worker", "Unemployed / Student"],
        )
        residence = st.selectbox(
            "How long at current address?",
            ["Less than 6 months", "6-12 months", "1-3 years", "More than 3 years"],
        )

        st.subheader("Behavioural Assessment")
        q1 = st.radio(
            "If you received ₹10,000 unexpectedly, you would:",
            ["Spend it immediately", "Spend most, save a little", "Save half of it", "Save or invest most of it"],
        )
        q2 = st.radio(
            "How often do you miss utility / phone bill payments?",
            ["Frequently (3+ times/year)", "Sometimes (1-2 times/year)", "Rarely", "Never"],
        )
        q3 = st.radio(
            "If you needed to borrow ₹5,000 urgently, you would go to:",
            ["Local moneylender", "Friend or family", "Bank / NBFC", "Would avoid borrowing altogether"],
        )
        q4 = st.radio(
            "How do you manage month-end cash flow?",
            ["Usually run out of money", "Just about manage", "Have a small buffer", "Always have surplus"],
        )

        submitted = st.button("Generate My Credit Profile", type="primary", use_container_width=True)

    with col_result:
        if submitted:
            if income == 0:
                st.error("Please enter your monthly income.")
            elif expenses >= income:
                st.warning("Expenses exceed income — score will reflect high risk.")

            score = compute_score(income, expenses, employment, residence, q1, q2, q3, q4)
            confidence = get_confidence(income, expenses)
            risk = get_risk_level(score)
            loan_min, loan_max = compute_loan_range(income, score)
            reasons = get_reasons(income, expenses, employment, q1, q2, q3, q4)
            suggestions = get_suggestions(income, expenses, q1, q2, q4)

            # Score ring
            st.subheader("Your CredRise Credit Score")
            col_s1, col_s2, col_s3 = st.columns(3)
            col_s1.metric("Credit Score", f"{score} / 100")
            col_s2.metric("Confidence", confidence)
            col_s3.metric("Risk Level", risk)

            # Progress bar with colour
            bar_color = "#2EC4B6" if score >= 65 else "#F4A261" if score >= 40 else "#E63946"
            st.markdown(
                f"""
                <div style="background:#1a2a3a;border-radius:8px;height:18px;margin:6px 0 16px;">
                  <div style="background:{bar_color};width:{score}%;height:18px;border-radius:8px;
                              transition:width 0.8s ease;display:flex;align-items:center;
                              justify-content:flex-end;padding-right:8px;">
                    <span style="color:white;font-size:12px;font-weight:600;">{score}</span>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Loan range
            st.subheader("Eligible Loan Range")
            st.markdown(
                f"""
                <div style="background:linear-gradient(135deg,#0D1F3C,#112240);
                            border:1px solid #00B4D8;border-radius:12px;
                            padding:20px 24px;margin-bottom:16px;">
                  <div style="font-size:28px;font-weight:700;color:#00B4D8;">
                    ₹{loan_min:,.0f} - ₹{loan_max:,.0f}
                  </div>
                  <div style="color:#8FA3B1;font-size:13px;margin-top:6px;">
                    EMI capped at 35% of monthly income &nbsp;·&nbsp;
                    Tenure: 6-12 months
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Credit ladder
            tier_labels = ["New borrower", "Building trust", "Moderate trust", "Established", "Prime"]
            tier = 0 if score < 20 else 1 if score < 40 else 2 if score < 60 else 3 if score < 80 else 4
            st.caption(f"Credit Ladder Tier: **{tier_labels[tier]}**")
            ladder_cols = st.columns(5)
            for i, (col, label) in enumerate(zip(ladder_cols, tier_labels)):
                bg = "#00B4D8" if i == tier else "#1a2a3a"
                fg = "white" if i == tier else "#4a6070"
                col.markdown(
                    f'<div style="background:{bg};color:{fg};border-radius:6px;'
                    f'padding:4px 2px;font-size:10px;text-align:center;">{label}</div>',
                    unsafe_allow_html=True,
                )

            st.divider()

            st.subheader("Why this score?")
            for r in reasons:
                if r["type"] == "positive":
                    st.success(r["text"])
                elif r["type"] == "negative":
                    st.error(r["text"])
                else:
                    st.warning(r["text"])

            st.subheader("How to improve")
            for s in suggestions:
                st.info(s)

        else:
            st.markdown(
                """
                <div style="border:2px dashed #2a3a4a;border-radius:12px;padding:40px;
                            text-align:center;color:#4a6070;margin-top:40px;">
                  <div style="font-size:48px;">📊</div>
                  <div style="font-size:16px;margin-top:12px;">
                    Fill in your details and click<br><b>Generate My Credit Profile</b>
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

elif "Compare Two Users" in page:
    show_comparison()

else:
    st.title("About CredRise")
    st.write(
        "CredRise is an AI-powered alternative credit scoring system built for the "
        "190M+ credit-invisible Indians who are denied loans not because they are "
        "untrustworthy, but because no system exists to evaluate them."
    )
    st.divider()

    col1, col2, col3 = st.columns(3)
    col1.metric("Target Users", "190M+", "credit-invisible Indians")
    col2.metric("Scoring Method", "3 Engines", "Trust · Credit · Insight")
    col3.metric("Data Used", "6 Signal types", "behavioral + psychometric")

    st.divider()
    st.subheader("The 3 Engines")

    e1, e2, e3 = st.columns(3)
    with e1:
        st.markdown("**Trust Engine**")
        st.write("Generates credit score (0-100), confidence level, and risk tier from behavioral and financial signals.")
    with e2:
        st.markdown("**Credit Engine**")
        st.write("Converts the score into a safe, dynamic loan range using EMI affordability constraints.")
    with e3:
        st.markdown("**Insight Engine**")
        st.write("Explains every score with clear reasons and actionable steps to improve creditworthiness over time.")

    st.divider()
    st.subheader("Key Innovations")
    innovations = [
        ("Dynamic credit limit", "Not approve/reject, a precise ₹ range you can actually afford."),
        ("Cold-start scoring", "First-time users scored via questionnaire + synthetic simulation."),
        ("Confidence score", "Banks know how reliable each prediction is before lending."),
        ("Mismatch detection", "Catches inconsistencies between self-reported data and behaviour."),
        ("Credit ladder", "Start small → repay → get bigger limits. Trust built over time."),
        ("Explainable AI", "Every score explained. No black box. RBI audit-ready."),
    ]
    for title, desc in innovations:
        with st.expander(f"{title}"):
            st.write(desc)