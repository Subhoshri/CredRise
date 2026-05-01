"""
comparison.py
Shows two users with same income but different behaviour.
This is the slide that proves CredRise rewards behaviour, not just income.
"""

import streamlit as st
from scoring import compute_score, compute_loan_range, get_confidence, get_risk_level


PROFILES = {
    "Rahul (same income, spends freely)": {
        "income": 25000,
        "expenses": 23500,
        "employment": "Daily wage worker",
        "residence": "Less than 6 months",
        "q1": "Spend it immediately",
        "q2": "Frequently (3+ times/year)",
        "q3": "Local moneylender",
        "q4": "Usually run out of money",
        "story": "Rahul earns ₹25,000/month but spends almost all of it. He moves frequently and has missed multiple bill payments this year.",
    },
    "Priya (same income, saves diligently)": {
        "income": 25000,
        "expenses": 17000,
        "employment": "Self-employed / Freelancer",
        "residence": "1-3 years",
        "q1": "Save or invest most of it",
        "q2": "Never",
        "q3": "Bank / NBFC",
        "q4": "Always have surplus",
        "story": "Priya also earns ₹25,000/month as a freelancer. She saves ₹8,000 every month, never misses bills, and has lived at the same address for 2 years.",
    },
    "Amit (no income history, good habits)": {
        "income": 15000,
        "expenses": 11000,
        "employment": "Daily wage worker",
        "residence": "1-3 years",
        "q1": "Save half of it",
        "q2": "Rarely",
        "q3": "Friend or family",
        "q4": "Have a small buffer",
        "story": "Amit is a daily wage worker with no credit history whatsoever. But he saves ₹4,000/month, rarely misses bills, and has stable housing.",
    },
    "Sunita (salaried, poor habits)": {
        "income": 40000,
        "expenses": 39000,
        "employment": "Salaried",
        "residence": "6-12 months",
        "q1": "Spend it immediately",
        "q2": "Sometimes (1-2 times/year)",
        "q3": "Local moneylender",
        "q4": "Usually run out of money",
        "story": "Sunita has a ₹40,000 salary, the highest of the group but spends nearly all of it and regularly approaches moneylenders for short-term loans.",
    },
}


def score_profile(p):
    score = compute_score(
        p["income"], p["expenses"], p["employment"],
        p["residence"], p["q1"], p["q2"], p["q3"], p["q4"]
    )
    loan_min, loan_max = compute_loan_range(p["income"], score)
    confidence = get_confidence(p["income"], p["expenses"])
    risk = get_risk_level(score)
    return score, loan_min, loan_max, confidence, risk


def score_bar(score):
    color = "#2EC4B6" if score >= 65 else "#F4A261" if score >= 40 else "#E63946"
    return f"""
    <div style="background:#1a2a3a;border-radius:6px;height:14px;margin:4px 0 12px;">
      <div style="background:{color};width:{score}%;height:14px;border-radius:6px;
                  display:flex;align-items:center;justify-content:flex-end;padding-right:6px;">
        <span style="color:white;font-size:10px;font-weight:600;">{score}</span>
      </div>
    </div>
    """


def show_comparison():
    st.title("Side-by-Side Comparison")
    st.write(
        "Same income. Different behaviour. CredRise scores them differently. "
        "This is what makes it smarter than a binary approve/reject system."
    )
    st.divider()

    profile_names = list(PROFILES.keys())

    col_a, col_b = st.columns(2)
    with col_a:
        name_a = st.selectbox("Profile A", profile_names, index=0)
    with col_b:
        name_b = st.selectbox("Profile B", profile_names, index=1)

    st.divider()

    pa = PROFILES[name_a]
    pb = PROFILES[name_b]
    score_a, lmin_a, lmax_a, conf_a, risk_a = score_profile(pa)
    score_b, lmin_b, lmax_b, conf_b, risk_b = score_profile(pb)

    col1, col2 = st.columns(2)

    for col, name, p, score, lmin, lmax, conf, risk in [
        (col1, name_a, pa, score_a, lmin_a, lmax_a, conf_a, risk_a),
        (col2, name_b, pb, score_b, lmin_b, lmax_b, conf_b, risk_b),
    ]:
        with col:
            short_name = name.split("(")[0].strip()
            st.subheader(short_name)
            st.caption(p["story"])

            st.markdown("**Monthly income**")
            st.markdown(f"₹{p['income']:,}")

            st.markdown("**Credit Score**")
            st.markdown(score_bar(score), unsafe_allow_html=True)

            m1, m2, m3 = st.columns(3)
            m1.metric("Score", f"{score}/100")
            m2.metric("Confidence", conf)
            m3.metric("Risk", risk.split()[0])

            st.markdown(
                f"""
                <div style="background:#0D1F3C;border:1px solid #00B4D8;
                            border-radius:10px;padding:14px 18px;margin-top:8px;">
                  <div style="font-size:11px;color:#8FA3B1;margin-bottom:4px;">ELIGIBLE LOAN RANGE</div>
                  <div style="font-size:22px;font-weight:700;color:#00B4D8;">
                    ₹{lmin:,} ₹{lmax:,}
                  </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.markdown("")
            st.markdown("**Key signals**")
            savings_pct = (p["income"] - p["expenses"]) / p["income"] * 100
            st.markdown(f"- Savings rate: **{savings_pct:.0f}%**")
            st.markdown(f"- Employment: **{p['employment']}**")
            st.markdown(f"- Bill payments: **{p['q2']}**")
            st.markdown(f"- Cash flow: **{p['q4']}**")

    # Insight callout
    st.divider()
    diff = abs(score_a - score_b)
    winner = name_a.split("(")[0].strip() if score_a > score_b else name_b.split("(")[0].strip()
    loser = name_b.split("(")[0].strip() if score_a > score_b else name_a.split("(")[0].strip()
    higher_loan = max(lmax_a, lmax_b)
    lower_loan = min(lmax_a, lmax_b)

    st.markdown(
        f"""
        <div style="background:#0a2a1a;border-left:4px solid #2EC4B6;
                    border-radius:0 8px 8px 0;padding:16px 20px;">
          <div style="font-size:15px;font-weight:600;color:#2EC4B6;margin-bottom:6px;">
            CredRise's Verdict
          </div>
          <div style="color:#cde;font-size:14px;line-height:1.7;">
            <b>{winner}</b> scores {diff} points higher than <b>{loser}</b>
            despite potentially earning the same income.<br>
            Maximum eligible loan: <b>₹{higher_loan:,}</b> vs <b>₹{lower_loan:,}</b> —
            a difference of <b>₹{higher_loan - lower_loan:,}</b>.<br><br>
            <span style="color:#8FA3B1;font-size:13px;">
              CredRise rewards behaviour and discipline — not just salary.
              This is what makes it fair to genuine borrowers and safe for banks.
            </span>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )