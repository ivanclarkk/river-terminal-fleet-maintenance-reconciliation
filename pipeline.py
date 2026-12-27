import sqlite3
import pandas as pd

# 1. INGEST
ops = pd.read_csv("rig_maintenance_logs.csv")
bill = pd.read_csv("diesel_vendor_invoices.csv")

# 2. SANITIZE
pii_cols = ["mechanic_name", "mechanic_phone", "vendor_contact"]
ops = ops.drop(columns=pii_cols, errors="ignore")
bill = bill.drop(columns=pii_cols, errors="ignore")
ops["work_order_id"] = ops["work_order_id"].astype(str).str.strip().str.upper()
bill["work_order_id"] = bill["work_order_id"].astype(str).str.strip().str.upper()
ops = ops.drop_duplicates(subset=["work_order_id"])
bill = bill.drop_duplicates(subset=["work_order_id"])

# 3. RECONCILE
conn = sqlite3.connect(":memory:")
ops.to_sql("ops", conn, index=False)
bill.to_sql("bill", conn, index=False)

query = """
SELECT o.terminal_dock, o.work_order_id, o.logged_labor_hrs, b.billed_labor_hrs,
    CASE
        WHEN o.logged_labor_hrs IS NULL OR o.logged_labor_hrs <= 0 THEN 'INVALID'
        WHEN b.work_order_id IS NULL THEN 'UNBILLED'
        WHEN o.logged_labor_hrs <> b.billed_labor_hrs THEN 'MISMATCH'
        ELSE 'CLEAN'
    END AS status
FROM ops o
LEFT JOIN bill b ON o.work_order_id = b.work_order_id
"""
res = pd.read_sql_query(query, conn)

# 4. AGGREGATE and EXPORT
summary = res.groupby(["terminal_dock", "status"])["logged_labor_hrs"].agg(["count", "sum"])
res[res["status"] == "CLEAN"].to_csv("clean.csv", index=False)
res[res["status"] != "CLEAN"].to_csv("exceptions.csv", index=False)
summary.to_csv("summary.csv")