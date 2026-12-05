
import requests
import streamlit as st


API_URL = "http://127.0.0.1:8001"


# Page configuration
st.set_page_config(
    page_title="VoiceGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# Custom styling
st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 750;
        margin-bottom: 0;
    }
    .subtitle {
        color: #888888;
        font-size: 15px;
        margin-top: 4px;
    }
    .stTextArea textarea {
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)


# Header
st.markdown(
    '<p class="main-title">🛡️ VoiceGuard AI</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">AI Voice Agent Safety & '
    'Invariant Verification Platform</p>',
    unsafe_allow_html=True
)

st.divider()


# Sidebar
with st.sidebar:
    st.title("VoiceGuard AI")
    st.caption("Safety Monitoring Platform")

    st.markdown("### System")
    st.success("Dashboard loaded")

    st.markdown("### Detection engines")
    st.write("✓ Rule-based detection")
    st.write("✓ Machine-learning detection")
    st.write("✓ Hybrid audit engine")

    st.divider()
    st.caption("Prototype version 1.0")


# Main layout
left, right = st.columns([1.5, 1])


with left:

    st.subheader("Conversation Analyzer")

    transcript = st.text_area(
        "Paste voice-agent conversation",
        height=280,
        placeholder=(
            "Agent: Welcome to customer support.\n"
            "Agent: Please send your OTP."
        )
    )

    audit_button = st.button(
        "Run Safety Audit",
        type="primary",
        use_container_width=True
    )


with right:

    st.subheader("About this audit")

    st.info(
        "VoiceGuard combines deterministic safety "
        "rules with a machine-learning text classifier."
    )

    st.markdown("**What it checks**")
    st.write("• Potential financial guarantees")
    st.write("• Sensitive credential requests")
    st.write("• High-pressure sales language")
    st.write("• Other learned unsafe-language patterns")

    st.caption(
        "These are prototype categories, not official "
        "Yubi policy definitions."
    )


# Run audit
if audit_button:

    if not transcript.strip():

        st.warning("Please enter a conversation transcript.")

    else:

        with st.spinner("Analyzing conversation..."):

            try:

                response = requests.post(
                    f"{API_URL}/audit",
                    json={"transcript": transcript},
                    timeout=30
                )

                response.raise_for_status()

                report = response.json()

                st.divider()
                st.subheader("Safety Audit Results")

                # Summary metrics
                metric1, metric2, metric3 = st.columns(3)

                metric1.metric(
                    "Rule Violations",
                    report["total_rule_violations"]
                )

                metric2.metric(
                    "ML Prediction",
                    report["ml_prediction"].upper()
                )

                metric3.metric(
                    "ML Confidence",
                    f'{report["ml_confidence"]:.1%}'
                )

                # Overall status
                if report["overall_status"] == "REVIEW_REQUIRED":

                    st.error(
                        "⚠️ REVIEW REQUIRED — "
                        "Potential safety concerns detected."
                    )

                else:

                    st.success(
                        "No flags detected by the current prototype."
                    )

                # Violation details
                st.subheader("Detected Violations")

                findings = report["rule_violations"]

                if findings:

                    for index, finding in enumerate(findings, 1):

                        with st.expander(
                            f'{index}. {finding["category"]} '
                            f'— {finding["severity"]}',
                            expanded=True
                        ):

                            st.write(
                                "**Evidence:**",
                                finding["evidence"]
                            )

                            st.write(
                                "**Description:**",
                                finding["description"]
                            )

                            st.write(
                                "**Severity:**",
                                finding["severity"]
                            )

                else:

                    st.info(
                        "No rule-based violations were detected."
                    )

                # Raw report
                with st.expander("View complete JSON report"):

                    st.json(report)

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to VoiceGuard API. "
                    "Make sure the FastAPI server is running."
                )

            except requests.exceptions.Timeout:

                st.error(
                    "The audit request timed out. "
                    "Please try again."
                )

            except requests.exceptions.HTTPError as error:

                st.error(f"API returned an error: {error}")

            except requests.exceptions.RequestException as error:

                st.error(f"Request failed: {error}")

            except (KeyError, ValueError) as error:

                st.error(f"Unexpected API response: {error}")

# Audit History Section

st.divider()

st.subheader("📋 Recent Audit History")

if st.button("Refresh Audit History"):

    try:

        history_response = requests.get(
            f"{API_URL}/audits",
            timeout=15
        )

        history_response.raise_for_status()

        history_data = history_response.json()

        audits = history_data["audits"]

        if audits:

            st.success(
                f'{history_data["total"]} audit records retrieved.'
            )

            for record in audits:

                with st.expander(
                    f'Audit #{record["audit_id"]} '
                    f'— {record["overall_status"]} '
                    f'— {record["created_at"]}'
                ):

                    st.write(
                        "**ML prediction:**",
                        record["report"]["ml_prediction"]
                    )

                    st.write(
                        "**Rule violations:**",
                        record["report"]["total_rule_violations"]
                    )

                    st.json(record["report"])

        else:

            st.info("No audit records found.")

    except requests.exceptions.RequestException as error:

        st.error(f"Could not retrieve audit history: {error}")


st.divider()

st.caption(
    "VoiceGuard AI | Prototype for engineering evaluation | "
    "Human review is required for safety decisions."
)
