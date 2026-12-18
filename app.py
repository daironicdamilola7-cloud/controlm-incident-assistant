import streamlit as st
from pathlib import Path
from diagnose import diagnose

st.title("Control-M Incident Assistant")
uploaded = st.file_uploader("Upload a job log", type="txt")

if uploaded is not None:
    text = uploaded.read().decode("utf-8")
    log_path = Path("uploaded_log.txt")
    log_path.write_text(text)

    with st.spinner("Diagnosing..."):
        result = diagnose(log_path)

    st.subheader("Parsed facts")
    st.write(f"**Job:** {result['job_name']}  |  **Abend:** {result['abend']}  |  **RC:** {result['return_code']}  |  **Step:** {result['failed_step']}")

    st.subheader("Diagnosis")
    st.markdown(result["diagnosis"])