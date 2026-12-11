from pathlib import Path
import sqlite3
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/"outputs"
AS_OF_DATE=pd.Timestamp("2026-12-01")
RATES={"Current":.92,"1-30 days":.78,"31-60 days":.52,"61-90 days":.28,"90+ days":.12}
def run():
 OUT.mkdir(exist_ok=True); df=pd.read_csv(ROOT/"data/invoices.csv")
 if df.invoice_id.isna().any() or not df.invoice_id.is_unique: raise ValueError("Invoice IDs must be unique")
 df["due_date"]=pd.to_datetime(df.due_date); df["invoice_amount"]=pd.to_numeric(df.invoice_amount,errors="raise")
 if (df.invoice_amount<0).any(): raise ValueError("Negative invoice amount")
 o=df[~df.paid].copy(); o["days_overdue"]=(AS_OF_DATE-pd.to_datetime(o.due_date)).dt.days.clip(lower=0)
 def bucket(x):
  if pd.Timestamp(x.due_date)>AS_OF_DATE:return "Current"
  d=x.days_overdue
  return "1-30 days" if d<=30 else "31-60 days" if d<=60 else "61-90 days" if d<=90 else "90+ days"
 o["aging_bucket"]=o.apply(bucket,axis=1)
 o["priority_score"]=(o.days_overdue.clip(upper=120)/120*60+o.invoice_amount.rank(pct=True)*40).round(1)
 o["expected_collection_30d"]=(o.invoice_amount*o.aging_bucket.map(RATES)).round(2)
 actions={"Current":"Monitor due date","1-30 days":"Send payment reminder","31-60 days":"Call and confirm payment date","61-90 days":"Escalate to account owner","90+ days":"Senior review / dispute resolution"}
 o["recommended_action"]=o.aging_bucket.map(actions); o=o.sort_values("priority_score",ascending=False)
 o.to_csv(OUT/"invoice_aging.csv",index=False); o.to_csv(OUT/"collections_worklist.csv",index=False)
 cust=o.groupby("customer_id",as_index=False).agg(open_invoices=("invoice_id","count"),open_balance=("invoice_amount","sum")).sort_values("open_balance",ascending=False)
 cust.to_csv(OUT/"customer_exposure.csv",index=False)
 fc=o.groupby("aging_bucket",as_index=False).agg(open_balance=("invoice_amount","sum"),expected_collection_30d=("expected_collection_30d","sum"))
 fc.to_csv(OUT/"cash_forecast.csv",index=False)
 with pd.ExcelWriter(OUT/"ar_review.xlsx",engine="openpyxl") as w:
  o.to_excel(w,sheet_name="Invoice Ageing",index=False); o.to_excel(w,sheet_name="Collections Queue",index=False); cust.to_excel(w,sheet_name="Customer Exposure",index=False); fc.to_excel(w,sheet_name="30-Day Forecast",index=False)
 with sqlite3.connect(OUT/"ar_reporting.sqlite") as c:
  df.to_sql("invoices",c,if_exists="replace",index=False); o.to_sql("open_invoice_analysis",c,if_exists="replace",index=False)
 return {"invoices":len(df),"open_invoices":len(o),"open_balance":round(o.invoice_amount.sum(),2),"expected_30d":round(o.expected_collection_30d.sum(),2)}
if __name__=="__main__":print(run())
