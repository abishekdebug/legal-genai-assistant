def contract_risk(results):
    high = sum(1 for r in results if r.get("risk_level") == "High")
    medium = sum(1 for r in results if r.get("risk_level") == "Medium")

    if high >= 3:
        return "High Risk"
    elif medium >= 3:
        return "Medium Risk"
    else:
        return "Low Risk"
