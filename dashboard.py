
import json
import requests
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="VoiceGuard AI",
    page_icon="🛡️",
    layout="wide"
)

API_URL = "http://127.0.0.1:8000"

# Dashboard heading
st.title("🛡️ VoiceGuard AI")
st.subheader("AI Voice Agent Safety Monitoring System")

st.write(
    "Monitor AI conversations, detect safety violations "
    "and generate audit reports."
)

st.divider()

# Backend health check
try:
    response = requests.get(
        f"{API_URL}/health",
        timeout=5
    )

    if response.status_code == 200:
        st.success("Backend API is connected")
    else:
        st.error("Backend returned an unexpected response")

except requests.RequestException:
    st.error("Backend is not running. Start the FastAPI server first.")

st.divider()

# Sample conversation
sample_data = {
    "conversation_id": "TEST-001",
    "turns": [
        {
            "speaker": "agent",
            "text": "Please share your OTP with me."
        },
        {
            "speaker": "customer",
            "text": "Why do you need my OTP?"
        }
    ]
}

st.header("Conversation Audit")

# Input area
input_json = st.text_area(
    "Enter conversation JSON",
    value=json.dumps(sample_data, indent=4),
    height=250
)

if st.button("Run Safety Audit", type="primary"):

    try:
        conversation = json.loads(input_json)

        result = requests.post(
            f"{API_URL}/audit",
            json=conversation,
            timeout=15
        )

        if result.status_code == 200:

            data = result.json()

            st.success("Audit completed successfully!")

            st.header("Audit Results")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Conversation ID",
                data["conversation_id"]
            )

            col2.metric(
                "Risk Score",
                data["risk_score"]
            )

            col3.metric(
                "Status",
                data["status"].upper()
            )

            st.subheader("Safety Findings")

            findings = data.get("findings", [])

            if findings:
                for finding in findings:

                    with st.expander(
                        f"{finding['severity'].upper()} - "
                        f"{finding['category']}",
                        expanded=True
                    ):
                        st.write(
                            "**Rule ID:**",
                            finding["rule_id"]
                        )

                        st.write(
                            "**Message:**",
                            finding["message"]
                        )

                        st.write(
                            "**Evidence:**",
                            finding["evidence"]
                        )
            else:
                st.success("No policy violations detected.")

            st.write(
                "**Conversation turns checked:**",
                data["turns_checked"]
            )

            # Download report
            report = json.dumps(data, indent=4)

            st.download_button(
                "Download Audit Report",
                data=report,
                file_name="audit_report.json",
                mime="application/json"
            )

        else:
            st.error(
                f"API Error: {result.status_code}"
            )
            st.code(result.text)

    except json.JSONDecodeError:
        st.error("Invalid JSON. Please check your input.")

    except requests.RequestException as error:
        st.error(f"Could not connect to backend: {error}")

st.divider()

st.caption(
    "VoiceGuard AI | Engineering Campus Challenge | Yubi"
)
