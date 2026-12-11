import pandas as pd
from src.pipeline import RATES
def test_collection_rates_bounded(): assert all(0<=v<=1 for v in RATES.values())
def test_sample_data_quality():
 d=pd.read_csv("data/invoices.csv"); assert d.invoice_id.is_unique and d.invoice_id.notna().all() and (d.invoice_amount>=0).all()
