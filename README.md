# river-terminal-fleet-maintenance-reconciliation

• Automated Python & SQL reconciliation pipeline for river terminal rig maintenance and diesel fleet operations—detecting unbilled vendor repairs, engine-hour mismatches, and duplicate work orders.


# River Terminal Fleet & Diesel Rig Maintenance Reconciliation Pipeline

An automated Python (`pandas`) and SQL (`sqlite3`) audit pipeline designed for river terminal logistics and heavy equipment fleets—reconciling daily rig maintenance logs (`diesel engines, hydraulic systems, crane/boom lifts, and filter intervals`) against vendor service and parts invoices.

## Operational Problem Solved
River terminals and stevedoring operations run heavy diesel rigs, material handlers, and cranes under tight vessel schedules. When field maintenance logs fail to match vendor invoices, terminals lose 2%–5%+ to unbilled warranty repairs, duplicate parts charges, and missed preventive maintenance (`PM`) intervals. This 4-stage pipeline isolates every discrepancy in seconds:

1. **Ingest:** Loads daily field maintenance logs (`rig_maintenance_logs.csv`) and vendor billing exports (`diesel_vendor_invoices.csv`).
2. **Sanitize:** Strips mechanic and vendor contact fields (`pii_cols`), normalizes work-order IDs (`.strip().str.upper()`), and removes duplicate log entries.
3. **Reconcile:** Uses an in-memory SQL `LEFT JOIN` and `CASE` validation rules to classify every work order as `CLEAN`, `UNBILLED`, `MISMATCH`, or `INVALID`.
4. **Aggregate & Export:** Outputs `clean.csv`, `exceptions.csv`, and a terminal-by-terminal `summary.csv` rollup.

## How to Run
```bash
pip install pandas
python pipeline.py
```