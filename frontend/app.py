import streamlit as st
import requests
import os
import pandas as pd
from PIL import Image

# Configuration
API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="AI Business Reporting System", layout="wide")

st.title("📊 Multi-Agent Business Reporting System")
st.markdown("""
This system uses a team of AI agents (Planner, SQL Expert, Analyst, and Writer) to generate comprehensive business reports from your sales data.
""")

with st.sidebar:
    st.header("Settings")
    api_endpoint = st.text_input("API Endpoint", value=API_URL)
    st.info("Ensure the FastAPI backend is running.")

# Main Interface
report_query = st.text_area("What report would you like to generate?", 
                            placeholder="e.g., Generate a monthly sales performance report for the last 6 months including top products and regional performance.")

if st.button("Generate Report", type="primary"):
    if not report_query:
        st.error("Please enter a report query.")
    else:
        with st.spinner("Agents are collaborating to generate your report..."):
            try:
                response = requests.post(f"{api_endpoint}/generate-report", json={"task": report_query})
                if response.status_code == 200:
                    data = response.json()
                    st.success("Report generated successfully!")
                    
                    # Display Results
                    col1, col2 = st.columns([1, 1])
                    
                    with col1:
                        st.subheader("Key Performance Indicators")
                        analysis = data.get("analysis", {})
                        if analysis:
                            kpis = {k: v for k, v in analysis.items() if k != 'chart_paths'}
                            st.table(pd.DataFrame(list(kpis.items()), columns=["Metric", "Value"]))
                        
                        st.subheader("Strategic Insights")
                        for insight in data.get("insights", []):
                            st.write(f"✅ {insight}")
                    
                    with col2:
                        st.subheader("Visualizations")
                        # Note: In a real app, we'd serve these via the API. 
                        # Here, we assume they are in the 'charts' folder accessible to streamlit.
                        chart_files = [f for f in os.listdir("charts") if f.endswith(".png")]
                        for cf in chart_files:
                            img = Image.open(os.path.join("charts", cf))
                            st.image(img, caption=cf.replace(".png", "").replace("_", " ").title())
                    
                    # Downloads
                    st.divider()
                    st.subheader("Download Reports")
                    d_col1, d_col2 = st.columns(2)
                    
                    with d_col1:
                        pdf_response = requests.get(f"{api_endpoint}/download-pdf")
                        if pdf_response.status_code == 200:
                            st.download_button("Download PDF Report", data=pdf_response.content, file_name="business_report.pdf", mime="application/pdf")
                    
                    with d_col2:
                        ppt_response = requests.get(f"{api_endpoint}/download-ppt")
                        if ppt_response.status_code == 200:
                            st.download_button("Download PowerPoint slide deck", data=ppt_response.content, file_name="business_presentation.pptx", mime="application/vnd.openxmlformats-officedocument.presentationml.presentation")
                
                else:
                    st.error(f"Error: {response.json().get('detail', 'Unknown error')}")
            except Exception as e:
                st.error(f"Failed to connect to the backend: {str(e)}")

# Footer
st.divider()
st.caption("Powered by LangGraph, FastAPI, and OpenAI")
