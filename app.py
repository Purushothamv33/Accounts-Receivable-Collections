from pathlib import Path
import pandas as pd, plotly.express as px, streamlit as st
O=Path(__file__).resolve().parent/"outputs"; st.set_page_config(page_title="AR Collections Intelligence",layout="wide")
st.title("Accounts Receivable & Collections Intelligence"); st.caption("Invoice ageing • collections priorities • expected receipts")
p=O/"invoice_aging.csv"
if not p.exists(): st.warning("Run python -m src.pipeline first."); st.stop()
d=pd.read_csv(p); a,b,c=st.columns(3); a.metric("Open invoices",len(d)); b.metric("Open receivables",f"${d.invoice_amount.sum():,.0f}"); c.metric("Expected 30-day receipts",f"${d.expected_collection_30d.sum():,.0f}")
x=d.groupby("aging_bucket",as_index=False).invoice_amount.sum(); st.plotly_chart(px.bar(x,x="aging_bucket",y="invoice_amount"),use_container_width=True)
st.subheader("Prioritised collections queue"); buckets=st.multiselect("Ageing",sorted(d.aging_bucket.unique()),default=sorted(d.aging_bucket.unique())); q=d[d.aging_bucket.isin(buckets)].sort_values("priority_score",ascending=False)
st.dataframe(q,use_container_width=True,hide_index=True); st.download_button("Download queue",q.to_csv(index=False),"collections_worklist.csv","text/csv")
st.info("Synthetic data and illustrative collection assumptions. Validate against ledger and payment history.")
