# -*- coding: utf-8 -*-
# PFC/streamlit/streamlit_app.py
import streamlit as st
import requests
import json

# --- Configuration ---
FASTAPI_BACKEND_URL = "http://127.0.0.1:8000"
ANALYZE_ENDPOINT = f"{FASTAPI_BACKEND_URL}/analyze-text"

# --- Streamlit UI ---
st.set_page_config(page_title="PFC: Personal Finance Companion", page_icon="💰")

st.title("💰 Personal Finance Companion (PFC)")
st.subheader("Analyze your financial text with IBM Watsonx NLU")

st.markdown("""
This application uses the IBM Watsonx Natural Language Understanding (NLU) service
(via a FastAPI backend) to extract insights from financial or general text.
Enter any text below to see its **sentiment, key entities, and keywords**.
""")

# Example text button
if st.button("🔄 Use Example Text"):
    st.session_state["input_text"] = (
        "I just received my salary and I'm planning to invest a portion "
        "in a diversified mutual fund. I'm excited about this!"
    )

# Text input from the user
user_input_text = st.text_area(
    "✍️ Enter your text here for analysis:",
    st.session_state.get("input_text", ""),
    height=150
)

# Button to trigger analysis
if st.button("🚀 Analyze Text"):
    if user_input_text.strip():
        with st.spinner("🔍 Analyzing text..."):
            try:
                headers = {"Content-Type": "application/json"}
                payload = {"text": user_input_text}

                response = requests.post(ANALYZE_ENDPOINT, headers=headers, data=json.dumps(payload))

                if response.status_code == 200:
                    try:
                        analysis_results = response.json().get("analysis", {})
                    except json.JSONDecodeError:
                        st.error("⚠️ Backend did not return valid JSON.")
                        analysis_results = {}

                    if analysis_results:
                        st.success("✅ Analysis Complete!")

                        # Sentiment
                        with st.expander("📊 Document Sentiment", expanded=True):
                            sentiment = analysis_results.get("sentiment", {})
                            label = sentiment.get("label", "neutral")
                            score = sentiment.get("score", 0.0)

                            color_map = {
                                "positive": "🟢",
                                "negative": "🔴",
                                "neutral": "🟠"
                            }
                            st.markdown(
                                f"**Overall Sentiment:** {color_map.get(label, '🟠')} "
                                f"{label.upper()} (Score: {score:.2f})"
                            )

                        # Keywords
                        with st.expander("🔑 Keywords"):
                            keywords_data = [
                                {
                                    "Keyword": kw.get("text"),
                                    "Relevance": f"{kw.get('relevance', 0):.2f}",
                                    "Sentiment": kw.get("sentiment", {}).get("label", "N/A"),
                                    "Sentiment Score": f"{kw.get('sentiment', {}).get('score', 0.0):.2f}"
                                }
                                for kw in analysis_results.get("keywords", [])
                            ]
                            if keywords_data:
                                st.dataframe(keywords_data, use_container_width=True)
                            else:
                                st.info("No keywords found.")

                        # Entities
                        with st.expander("🏷️ Entities"):
                            entities_data = [
                                {
                                    "Entity": ent.get("text"),
                                    "Type": ent.get("type"),
                                    "Relevance": f"{ent.get('relevance', 0):.2f}",
                                    "Sentiment": ent.get("sentiment", {}).get("label", "N/A"),
                                    "Sentiment Score": f"{ent.get('sentiment', {}).get('score', 0.0):.2f}"
                                }
                                for ent in analysis_results.get("entities", [])
                            ]
                            if entities_data:
                                st.dataframe(entities_data, use_container_width=True)
                            else:
                                st.info("No entities found.")

                    else:
                        st.warning("⚠️ No analysis results were returned from the backend.")
                else:
                    st.error(f"❌ Backend Error {response.status_code}: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error(f"🚫 Could not connect to backend at {FASTAPI_BACKEND_URL}. "
                         "Please ensure your FastAPI server is running.")
            except Exception as e:
                st.error(f"⚡ Unexpected error: {e}")
    else:
        st.warning("⚠️ Please enter some text to analyze.")

st.markdown("---")
st.info("⚙️ Powered by FastAPI, Streamlit, and IBM Watsonx NLU")
