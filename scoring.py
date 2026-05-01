"""
scoring.py: CredRise Trust Engine + Credit Engine
Rule-based scoring. Clean, fast, demo-ready.
"""


def compute_score(income, expenses, employment, residence, q1, q2, q3, q4):
    score = 0

    savings = income - expenses
    savings_pct = (savings / income * 100) if income > 0 else 0

    if savings_pct >= 25:
        score += 25
    elif savings_pct >= 15:
        score += 18
    elif savings_pct >= 5:
        score += 10
    elif savings_pct >= 0:
        score += 4
    else:
        score -= 5  # spending more than earning

    emp_map = {
        "Salaried": 20,
        "Self-employed / Freelancer": 13,
        "Daily wage worker": 6,
        "Unemployed / Student": 0,
    }
    score += emp_map.get(employment, 0)

    res_map = {
        "More than 3 years": 10,
        "1-3 years": 7,
        "6-12 months": 3,
        "Less than 6 months": 0,
    }
    score += res_map.get(residence, 0)

    q1_map = {
        "Save or invest most of it": 15,
        "Save half of it": 10,
        "Spend most, save a little": 4,
        "Spend it immediately": 0,
    }
    score += q1_map.get(q1, 0)

    q2_map = {
        "Never": 15,
        "Rarely": 10,
        "Sometimes (1-2 times/year)": 4,
        "Frequently (3+ times/year)": 0,
    }
    score += q2_map.get(q2, 0)

    q3_map = {
        "Bank/NBFC": 10,
        "Would avoid borrowing altogether": 8,
        "Friend or family": 4,
        "Local moneylender": 0,
    }
    score += q3_map.get(q3, 0)

    q4_map = {
        "Always have surplus": 10,
        "Have a small buffer": 7,
        "Just about manage": 3,
        "Usually run out of money": 0,
    }
    score += q4_map.get(q4, 0)

    if q1 == "Save or invest most of it" and savings_pct < 5:
        score -= 8  # penalise self-report vs behaviour mismatch

    if q2 == "Never" and q4 == "Usually run out of money":
        score -= 5

    return max(0, min(100, score))


def compute_loan_range(income, score):
    """
    EMI cap: 35% of income.
    Tenure scales with score: 6 months (low score) to 12 months (high score).
    """
    emi_limit = income * 0.35
    min_tenure = 6 + int((score / 100) * 3)   # 6-9 months
    max_tenure = 9 + int((score / 100) * 3)   # 9-12 months

    loan_min = emi_limit * min_tenure
    loan_max = emi_limit * max_tenure

    if score < 30:
        loan_max *= 0.6
        loan_min *= 0.6

    return round(loan_min), round(loan_max)


def get_confidence(income, expenses):
    """
    Confidence reflects data completeness and internal consistency.
    In prod this would use model uncertainty. Here it's rule-based.
    """
    if income > 0 and expenses > 0:
        savings_pct = (income - expenses) / income * 100
        if 0 < savings_pct < 60:
            return "High"
        else:
            return "Medium"
    return "Low"


def get_risk_level(score):
    if score >= 70:
        return "Low"
    elif score >= 45:
        return "Moderate"
    else:
        return "High"