# Q92: the model picks a metric and filters from a
# semantic layer; code builds safe SQL from them.
# Runs with plain Python (sqlite3 is built in).
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE txns (region TEXT, product TEXT,
                   month TEXT, amount REAL, status TEXT);
INSERT INTO txns VALUES
 ('South','card','2026-10',120,'ok'),
 ('South','card','2026-11',200,'ok'),
 ('South','loan','2026-11',900,'ok'),
 ('North','card','2026-11',150,'ok'),
 ('North','card','2026-11',80,'refunded');
""")

# Business definitions live here, not in the model
METRICS = {
    "revenue": "SUM(CASE WHEN status='ok' THEN amount END)",
    "transactions": "COUNT(*)",
}
DIMENSIONS = {"region", "product", "month"}

def build_sql(plan):
    metric = METRICS[plan["metric"]]           # KeyError = no
    group = [d for d in plan["group_by"] if d in DIMENSIONS]
    where, params = [], []
    for col, val in plan["filters"].items():
        if col not in DIMENSIONS:
            raise ValueError(f"filter on {col} not allowed")
        where.append(f"{col} = ?")
        params.append(val)
    sql = f"SELECT {', '.join(group + [metric])} FROM txns"
    if where:
        sql += " WHERE " + " AND ".join(where)
    if group:
        sql += " GROUP BY " + ", ".join(group)
    return sql, params

# "What was card revenue by region in November?"
# A model returns this plan (fixed here for the demo):
plan = {"metric": "revenue", "group_by": ["region"],
        "filters": {"product": "card", "month": "2026-11"}}
sql, params = build_sql(plan)
print(sql, params)
print(db.execute(sql, params).fetchall())
