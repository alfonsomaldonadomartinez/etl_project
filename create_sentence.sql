CREATE TABLE IF NOT EXISTS sales (
    transaction_id TEXT PRIMARY KEY,
    customer_id TEXT,
    product_id TEXT,
    quantity INTEGER,
    sale_date DATETIME
);
