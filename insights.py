"""
insights.py: Generates human-readable reasons and improvement suggestions.
"""


def get_reasons(income, expenses, employment, q1, q2, q3, q4):
    reasons = []
    savings_pct = ((income - expenses) / income * 100) if income > 0 else 0

    # Savings
    if savings_pct >= 20:
        reasons.append({"type": "positive", "text": "Strong savings rate: you save over 20% of income, a major trust signal."})
    elif savings_pct >= 10:
        reasons.append({"type": "neutral", "text": "Moderate savings rate: above average but room to grow."})
    elif savings_pct >= 0:
        reasons.append({"type": "negative", "text": "Low savings rate: less than 10% savings is a significant risk flag."})
    else:
        reasons.append({"type": "negative", "text": "Expenses exceed income: this is the biggest drag on your score."})

    # Employment
    if employment == "Salaried":
        reasons.append({"type": "positive", "text": "Salaried employment: stable, predictable income is a strong positive."})
    elif employment == "Self-employed / Freelancer":
        reasons.append({"type": "neutral", "text": "Self-employed: income exists but variability reduces confidence."})
    elif employment == "Daily wage worker":
        reasons.append({"type": "negative", "text": "Daily wage income: income instability increases lending risk."})
    else:
        reasons.append({"type": "negative", "text": "No employment income detected: highest risk category."})

    # Payment discipline
    if q2 == "Never":
        reasons.append({"type": "positive", "text": "Perfect payment discipline: you never miss bills. Strong behavioural signal."})
    elif q2 == "Rarely":
        reasons.append({"type": "neutral", "text": "Occasional missed payments: minor but noted."})
    elif q2 in ["Sometimes (1-2 times/year)", "Frequently (3+ times/year)"]:
        reasons.append({"type": "negative", "text": "Missed bill payments detected: this indicates cash flow stress."})

    # Spending tendency
    if q1 in ["Save or invest most of it", "Save half of it"]:
        reasons.append({"type": "positive", "text": "Saving mindset: your attitude towards money aligns with responsible borrowing."})
    elif q1 == "Spend it immediately":
        reasons.append({"type": "negative", "text": "High spending tendency: psychometric signal suggests impulsive financial decisions."})

    # Mismatch detection
    if q1 == "Save or invest most of it" and savings_pct < 5:
        reasons.append({"type": "negative", "text": "Mismatch detected: you report saving most of income but actual savings are very low. Score adjusted."})

    # Cash flow
    if q4 == "Always have surplus":
        reasons.append({"type": "positive", "text": "Consistent monthly surplus: demonstrates reliable financial management."})
    elif q4 == "Usually run out of money":
        reasons.append({"type": "negative", "text": "Regular month-end shortfall: indicates cash flow stress and repayment risk."})

    return reasons


def get_suggestions(income, expenses, q1, q2, q4):
    suggestions = []
    savings_pct = ((income - expenses) / income * 100) if income > 0 else 0

    if savings_pct < 20:
        target = income * 0.20
        current_saving = income - expenses
        gap = max(0, target - current_saving)
        suggestions.append(
            f"Increase monthly savings by ₹{gap:,.0f} to reach 20% savings rate: this alone could add 10–15 points to your score."
        )

    if q2 in ["Sometimes (1-2 times/year)", "Frequently (3+ times/year)"]:
        suggestions.append(
            "Set up auto-pay for utility and phone bills: consistent payment history is the fastest way to build trust."
        )

    if q1 == "Spend it immediately":
        suggestions.append(
            "Open a separate savings account and transfer a fixed amount on salary day: 'pay yourself first' strategy."
        )

    if q4 in ["Usually run out of money", "Just about manage"]:
        suggestions.append(
            "Track expenses for 30 days using any free app: most people find 15-20% of spend is on things they can cut."
        )

    if savings_pct >= 0:
        suggestions.append(
            "Start with a small CredRise loan (₹5,000-₹10,000), repay on time, and your credit limit will increase automatically."
        )

    if not suggestions:
        suggestions.append("Your profile is already strong. Maintain your habits and your credit limit will grow over time.")

    return suggestions