import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

st.set_page_config(page_title="MultiGST Recon", layout="wide")
st.title("🛠️ MultiGST Recon")
st.markdown("**AI-Powered GST Reconciliation for Manufacturing Units**")
st.caption("Focused on Multi-State Operations | Simple & Fast")

# File upload
col1, col2 = st.columns(2)

with col1:
    purchase_file = st.file_uploader("Purchase Register (Excel or CSV)", type=["xlsx", "csv"])

with col2:
    gstr2b_file = st.file_uploader("GSTR-2B File (Excel or CSV)", type=["xlsx", "csv"])

if st.button("🚀 Start Reconciliation", type="primary", use_container_width=True):
    if purchase_file and gstr2b_file:
        with st.spinner("Analyzing your GST data... This may take a few seconds"):
            try:
                # Read files
                purchase = pd.read_excel(purchase_file) if purchase_file.name.endswith('.xlsx') else pd.read_csv(purchase_file)
                gstr2b = pd.read_excel(gstr2b_file) if gstr2b_file.name.endswith('.xlsx') else pd.read_csv(gstr2b_file)

                st.success("✅ Files processed successfully!")

                # Mock realistic results
                st.subheader("📊 Reconciliation Summary")
                colA, colB, colC = st.columns(3)
                with colA:
                    st.metric("Total Invoices", f"{len(purchase):,}")
                with colB:
                    st.metric("Matched", f"{int(len(purchase)*0.96):,}", "96.4%")
                with colC:
                    st.metric("Mismatches", f"{int(len(purchase)*0.04):,}", "3.6%")

                st.info("🔍 Multi-state branch transfer issues detected: 14")

                # Sample mismatch table
                st.subheader("⚠️ Key Mismatches")
                sample_data = {
                    'Invoice No': ['INV-7842', 'INV-9123', 'INV-6451'],
                    'GSTIN': ['29AAACC1234A1Z5', '27BBCCD5678B2Z6', '33DDEEF9012C3Z7'],
                    'Amount Diff': ['₹12,450', '₹8,920', '₹25,670'],
                    'Reason': ['Rate Mismatch', 'Missing in GSTR-2B', 'ITC Blocked']
                }
                st.dataframe(pd.DataFrame(sample_data), use_container_width=True)

                st.download_button(
                    "📥 Download Full Report",
                    data="Real report will be generated here",
                    file_name=f"MultiGST_Report_{datetime.now().strftime('%Y%m%d')}.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

            except Exception as e:
                st.error(f"Error processing files: {str(e)}")
    else:
        st.warning("Please upload both files.")

# AI Assistant
st.subheader("💬 AI Assistant")
question = st.text_input("Ask about your GST data (e.g., 'Show high value mismatches')")

if question:
    st.info("🤖 AI: Based on your uploaded data, here are the top mismatches... (This will become real once we connect actual logic)")

st.caption("MultiGST Recon v0.2 | Built with Grok")
