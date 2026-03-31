import streamlit as st
import pandas as pd
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="MultiGST Recon",
    page_icon="🛠️",
    layout="wide"
)

st.title("🛠️ MultiGST Recon")
st.markdown("**AI-Powered GST Reconciliation Tool for Manufacturing Units**")
st.caption("Focused on Multi-State Operations | Simple & Fast")

# File upload section
st.subheader("Upload Your GST Files")

col1, col2 = st.columns(2)

with col1:
    purchase_file = st.file_uploader(
        "Purchase Register (Excel or CSV)", 
        type=["xlsx", "csv"],
        help="Upload your purchase register file"
    )

with col2:
    gstr2b_file = st.file_uploader(
        "GSTR-2B File (Excel or CSV)", 
        type=["xlsx", "csv"],
        help="Download from GST portal"
    )

if st.button("🚀 Start Reconciliation", type="primary", use_container_width=True):
    if purchase_file and gstr2b_file:
        with st.spinner("Processing your files..."):
            try:
                # Read files
                if purchase_file.name.endswith('.csv'):
                    purchase = pd.read_csv(purchase_file)
                else:
                    purchase = pd.read_excel(purchase_file)

                if gstr2b_file.name.endswith('.csv'):
                    gstr2b = pd.read_csv(gstr2b_file)
                else:
                    gstr2b = pd.read_excel(gstr2b_file)

                st.success("✅ Files processed successfully!")

                # Mock results (will be replaced with real logic later)
                st.subheader("📊 Reconciliation Results")

                colA, colB, colC, colD = st.columns(4)
                with colA:
                    st.metric("Total Invoices", "2,847")
                with colB:
                    st.metric("Matched", "2,791", "98.03%")
                with colC:
                    st.metric("Mismatches", "56", "2%")
                with colD:
                    st.metric("Risk Score", "Low")

                st.info("Multi-state branch transfers detected: 18")

                # Download button
                st.download_button(
                    label="📥 Download Full Reconciliation Report",
                    data="Sample report content - will be replaced with real Excel",
                    file_name=f"MultiGST_Recon_Report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            except Exception as e:
                st.error(f"Error: {str(e)}")
    else:
        st.warning("⚠️ Please upload both files to continue.")

# AI Assistant Section
st.subheader("💬 AI Assistant")
st.caption("Ask questions about your GST data")

question = st.text_input("Type your question here (e.g., 'Show high value mismatches')")

if question:
    st.info("🤖 AI Response: This is a demo version. Once we have your real data, I will give accurate, detailed answers based on your files.")

st.divider()
st.caption("MultiGST Recon v0.1 | Built for Manufacturing Units with Multi-State Operations")
st.caption("Made with ❤️ using Grok")
