def calculate_score(income, expenses, savings, debt, emergency_fund, investment):
    score = 0

    if income == 0:
        return 0

    savings_ratio = savings / income
    expense_ratio = expenses / income

    if savings_ratio >= 0.30:
        score += 30
    elif savings_ratio >= 0.20:
        score += 20
    else:
        score += 10

    if expense_ratio <= 0.70:
        score += 25
    else:
        score += 10

    if debt == 0:
        score += 20
    else:
        score += 10

    if emergency_fund == "Yes":
        score += 15

    if investment == "Yes":
        score += 10

    return score


def get_category(score):
    if score >= 60:
        return "Excellent"
    elif score >= 50:
        return "Good"
    elif score >= 40:
        return "Average"
    else:
        return "Poor"