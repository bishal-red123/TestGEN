import streamlit as st
import os
from utils.excel_loader import process_excel_file
from agents.gemini_agent import generate_test_script
from executor.test_runner import run_test_scripts
import pandas as pd
from PIL import Image
import base64

# Load logos
jsp_logo = Image.open("Jindallogo.png")
testgen_logo = Image.open("Testgen.png")

# Streamlit Page Configuration
st.set_page_config(
    page_title="TestGen - AI Automated Testing Engine",
    page_icon="🧪",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Custom CSS for styling
st.markdown("""
    <style>
        .logo {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        .testgen-logo {
            display: block;
            margin-left: auto;
            margin-right: auto;
            width: 50%;
        }
        .tabs > div {
            font-size: 18px !important;
        }
        .uploadbox {
            border: 2px dashed #e0e0e0;
            padding: 2rem;
            border-radius: 10px;
            text-align: center;
            background-color: #f9f9f9;
        }
        .custom-button {
            width: 100%;
            padding: 0.75rem;
            border-radius: 8px;
            font-weight: bold;
        }
    </style>
""", unsafe_allow_html=True)

# Header Section with Logo
with st.container():
    col1, col2 = st.columns([1, 2])
    with col1:
        st.image(jsp_logo, width=120)
    with col2:
        st.image(testgen_logo, use_container_width=True)

st.markdown("### <center>An Automated Testing Engine</center>", unsafe_allow_html=True)
st.markdown("---")

# --- Custom Navigation Buttons ---
if 'page' not in st.session_state:
    st.session_state.page = 'Upload'

nav_col1, nav_col2, nav_col3 = st.columns(3)
with nav_col1:
    if st.button("📤 Upload"):
        st.session_state.page = 'Upload'
with nav_col2:
    if st.button("⚙️ Generate & Validate"):
        st.session_state.page = 'Generate'
with nav_col3:
    if st.button("📈 Results"):
        st.session_state.page = 'Results'

st.markdown("---")

# --- Page Rendering Logic ---
if st.session_state.page == 'Upload':
    st.subheader("Upload Test Case File")
    st.markdown("Upload an Excel file containing your test cases to get started.")

    with st.container():
        with st.form("upload_form"):
            uploaded_file = st.file_uploader("Choose Excel Test Case File", type=["xlsx"])
            submit_btn = st.form_submit_button("Upload")

            if submit_btn and uploaded_file is not None:
                os.makedirs("uploads", exist_ok=True)
                with open("uploads/test_cases.xlsx", "wb") as f:
                    f.write(uploaded_file.read())
                st.session_state.pop("test_cases", None)  # <-- Add this line
                st.success("Test case file uploaded successfully! Proceed to Generate tab.")
            elif submit_btn:
                st.warning("Please upload a valid Excel file before generating.")

elif st.session_state.page == 'Generate':
    st.subheader("Generate Selenium Scripts ")
    st.info("Powered by gemini ")

    if st.button("Generate 🤖"):
        # Load test cases from uploaded Excel file
        excel_path = os.path.join("uploads", "test_cases.xlsx")
        if not os.path.exists(excel_path):
            st.error("No uploaded Excel file found. Please upload a test case file first.")
        else:
            try:
                test_cases = process_excel_file(excel_path)
                if not test_cases:
                    st.warning("No valid test cases found in the Excel file.")
                else:
                    from executor.script_writer import save_script_to_file
                    generated = 0
                    for case in test_cases:
                        script = generate_test_script(case)
                        save_script_to_file(case['Test  ID '], script)
                        generated += 1
                    st.success(f"{generated} Selenium test scripts generated and saved!")
            except Exception as e:
                st.error(f"Error generating scripts: {e}")

elif st.session_state.page == 'Results':
    st.subheader("Test Results")
    st.success("Execution summary and screenshots will appear here after testing is done.")

    # Button to run tests and generate report in one step
    if st.button("▶️ Run Tests & Generate Report"):
        from executor.report_generator import run_tests_and_generate_report
        run_tests_and_generate_report()
        st.session_state["report_ready"] = True
        st.success("Tests executed and report generated! Download below.")

    # Enable download if report exists
    report_path = "reports/final_test_report.xlsx"
    if os.path.exists(report_path):
        with open(report_path, "rb") as f:
            st.download_button("📥 Download Report", data=f, file_name="test_report.xlsx")
    else:
        st.download_button("📥 Download Report", data=b'', file_name="test_report.xlsx", disabled=True)