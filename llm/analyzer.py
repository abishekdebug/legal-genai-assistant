# MOCK ANALYZER - NO OPENAI REQUIRED

def analyze_clause(clause):
    clause_lower = clause.lower()

    risk = "Low"
    issue = "No major risk detected."
    suggestion = "Clause is acceptable for SMEs."

    if "terminate" in clause_lower:
        risk = "High"
        issue = "Unilateral termination risk."
        suggestion = "Add equal termination rights with notice period."

    elif "liable" in clause_lower or "liability" in clause_lower:
        risk = "High"
        issue = "Unlimited liability on one party."
        suggestion = "Cap liability to contract value."

    elif "penalty" in clause_lower or "fine" in clause_lower:
        risk = "Medium"
        issue = "Penalty clause may be excessive."
        suggestion = "Negotiate reasonable penalty limits."

    return {
        "explanation": "This clause defines obligations and conditions in the contract.",
        "risk_level": risk,
        "issue": issue,
        "suggested_alternative": suggestion
    }
