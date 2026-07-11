import streamlit as st
from model import quality_scores

st.set_page_config(page_title="Customer Support Quality Auditor", page_icon="🧠", layout="wide")

st.title("AI-Powered Customer Support Quality Auditor")
st.write(
    "Enter the agent transcript and customer transcript below to get sentiment, politeness, resolution, and overall quality scores."
)

agent_text = st.text_area("Agent transcript", value="", height=200)
customer_text = st.text_area("Customer transcript", value="", height=200)

if st.button("Audit Conversation"):
    if not agent_text.strip() or not customer_text.strip():
        st.warning("Please enter both agent and customer text before auditing.")
    else:
        scores = quality_scores(agent_text, customer_text)
        st.metric(label="Customer Sentiment Score", value=scores["sentiment"])
        st.metric(label="Agent Politeness Score", value=scores["politeness"])
        st.metric(label="Agent Resolution Score", value=scores["resolution"])
        st.metric(label="Total Quality Score", value=scores["total"])

        st.divider()
        st.subheader("Detailed output")
        st.write("**Agent transcript:**", agent_text)
        st.write("**Customer transcript:**", customer_text)
