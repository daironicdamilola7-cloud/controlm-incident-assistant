import streamlit as st
from pathlib import Path
from diagnose import diagnose

st.title("Control-M Incident Assistant")
st.caption("Demo project. Upload fictional or sample logs only, never real production data.")
samples = sorted(Path("sample_logs").glob("*.txt"))
sample_names = [s.name for s in samples]

uploaded = st.file_uploader("Upload a job log", type="txt")
choice = st.selectbox("...or try a sample log", ["(none)"] + sample_names)

log_path = None
if uploaded is not None:
    text = uploaded.read().decode("utf-8")
    if len(text) > 20000:
        st.error("Log file is too large. Please upload a smaller file.")
        st.stop()
    log_path = Path("uploaded_log.txt")
    log_path.write_text(text)
elif choice !=  "(none)":
    log_path = Path("sample_logs") / choice

if log_path is not None and st.button("Diagnose"):
    with st.expander("Show raw log"):
        st.code(log_path.read_text())

    with st.spinner("Diagnosing..."):
        result = diagnose(log_path)

    st.subheader("Parsed facts")
    st.write(f"**Job:** {result['job_name']}  |  **Abend:** {result['abend']}  |  **RC:** {result['return_code']}  |  **Step:** {result['failed_step']}")

    st.subheader("Diagnosis")
    st.markdown(result["diagnosis"]) 