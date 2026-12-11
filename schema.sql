CREATE TABLE invoices(invoice_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, invoice_date TEXT NOT NULL, due_date TEXT NOT NULL, invoice_amount REAL NOT NULL CHECK(invoice_amount>=0), business_unit TEXT NOT NULL, paid INTEGER NOT NULL CHECK(paid IN (0,1)));
CREATE INDEX idx_invoice_customer ON invoices(customer_id);
CREATE INDEX idx_invoice_due ON invoices(due_date);
