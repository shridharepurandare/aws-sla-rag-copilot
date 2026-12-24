"""Pilot Streamlit interface for the AWS SLA Knowledge Copilot (with PII masking)."""
import re
import streamlit as st

EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
PHONE_RE = re.compile(r"\+?\d[\d\s-]{8,}\d")


def mask_pii(text: str) -> str:
    """Mask email addresses and phone numbers before sending prompts to Bedrock."""
    text = EMAIL_RE.sub("[EMAIL_REDACTED]", text)
    return PHONE_RE.sub("[PHONE_REDACTED]", text)


def main() -> None:
    st.set_page_config(page_title="SLA Knowledge Copilot", layout="centered")
    st.title("Enterprise Analytics & SLA Knowledge Copilot")
    st.caption("Hybrid RAG demo · AWS Bedrock + OpenSearch Serverless · PII masking enabled")

    query = st.text_input("Ask an SLA policy or KPI definition question:")
    if st.button("Search SOPs") and query.strip():
        safe_query = mask_pii(query)
        st.info(f"Sanitized query sent to Bedrock: `{safe_query}`")
        st.markdown(
            "**Sample Cited Response**\n\n"
            "Priority 1 (P1) tickets must be escalated to the regional operations lead if unresolved "
            "after **4 hours**, with a root-cause summary logged within 24 hours. *(Source: `SOP-14_SLA_Escalation.pdf`)*"
        )


if __name__ == "__main__":
    main()
