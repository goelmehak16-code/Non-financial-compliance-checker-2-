import streamlit as st

st.header("Document-Based Compliance Checker")

uploaded = st.file_uploader("Upload Document (TXT recommended)", type=["txt", "pdf"])

if uploaded:

    # -----------------------------
    # TEXT EXTRACTION
    # -----------------------------
    try:
        text = uploaded.read().decode("utf-8", errors="ignore").lower()
    except:
        st.error("⚠ Unable to read file. Please upload a TXT file for now.")
        st.stop()

    st.subheader("Extracted Content Preview")
    st.text(text[:500])  # preview first 500 chars

    # -----------------------------
    # COMPLIANCE RULE ENGINE
    # -----------------------------
    st.subheader("Compliance Checks")

    checks = {
        "Employee Name Present": ["employee", "name"],
        "Wage Period Mentioned": ["period"],
        "Basic Salary Mentioned": ["basic"],
        "Earnings Breakdown": ["allowance", "salary"],
        "Deductions Mentioned": ["deduction", "pf", "tax"],
        "Net Pay Mentioned": ["net"],
        "Payment Date Mentioned": ["payment"],
    }

    score = 0
    total = len(checks)

    missing = []

    for check, keywords in checks.items():
        found = any(word in text for word in keywords)

        if found:
            st.success(f"✔ {check}")
            score += 1
        else:
            st.error(f"{check}")
            missing.append(check)

    # -----------------------------
    # FINAL SCORE
    # -----------------------------
    percentage = (score / total) * 100

    st.header("Compliance Score")
    st.metric("Score", f"{percentage:.0f}%")

    # -----------------------------
    # RISK CLASSIFICATION
    # -----------------------------
    if percentage >= 85:
        st.success("Strong Compliance")
    elif percentage >= 60:
        st.warning("Moderate Compliance")
    else:
        st.error("High Risk / Non-Compliant")

    # -----------------------------
    # SMART INSIGHTS
    # -----------------------------
    st.subheader("Missing Elements")

    if missing:
        for item in missing:
            st.write(f"- {item}")
    else:
        st.success("All required elements present")
