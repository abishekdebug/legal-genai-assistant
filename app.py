import streamlit as st
from nlp.extractor import extract_text
from nlp.clause_splitter import split_clauses
from llm.analyzer import analyze_clause
from risk.risk_rules import contract_risk

st.set_page_config(page_title="GenAI Legal Assistant")

st.title("📄 GenAI Legal Assistant for SMEs")

file = st.file_uploader("Upload Contract", type=["pdf", "docx"])

if file:
    file_type = file.name.split(".")[-1]
    text = extract_text(file, file_type)
    clauses = split_clauses(text)

    results = []

    for clause in clauses[:10]:  # demo limit
        result = analyze_clause(clause)
        results.append(result)

        st.subheader("Clause")
        st.write(clause)

        st.success("Explanation:")
        st.write(result.get("explanation", ""))

        st.warning(f"Risk Level: {result.get('risk_level', '')}")
        st.write("Issue:", result.get("issue", ""))
        st.info("Suggested Alternative:")
        st.write(result.get("suggested_alternative", ""))

    overall = contract_risk(results)
    st.header(f"📊 Overall Contract Risk: {overall}")
