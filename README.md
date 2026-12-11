
# Accounts Receivable & Collections Intelligence

Automates invoice ageing, customer exposure analysis, collections prioritisation and a 30-day expected-receipts estimate.

## Run
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python -m src.pipeline
streamlit run app.py
pytest -q
```
Synthetic dataset: 240 invoices, 60 customer IDs. Reporting date is 1 December 2026 (set `AS_OF_DATE` in `src/pipeline.py` to change it).

## Deliverables
- Invoice ageing buckets: current, 1–30, 31–60, 61–90 and 90+ days
- Rule-based priority score and recommended collection action
- Customer exposure and 30-day expected collections estimates
- Excel workbook with four review sheets
- SQLite reporting database, CSV outputs and interactive dashboard

Collection rates are illustrative assumptions by ageing bucket, not a trained forecast. Replace them with historical collection curves before operational use. Reconcile to the general ledger and bank receipts, validate disputes/credit notes, and protect customer financial information.

## Portfolio description
Built a finance-operations analytics workflow with Python, pandas, SQL, Excel and Streamlit to automate receivables ageing, rank collection actions, analyse customer exposure and estimate near-term cash receipts.
