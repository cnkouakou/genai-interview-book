# Q37: some questions need a database query, not chunks.
# Runs with plain Python (sqlite3 is built in).
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE disputes (customer TEXT, state TEXT,
                       month TEXT, amount REAL);
INSERT INTO disputes VALUES
 ('Ana', 'TX', '2026-11', 120), ('Ana', 'TX', '2026-11', 80),
 ('Ana', 'TX', '2026-11', 40),  ('Ana', 'TX', '2026-11', 15),
 ('Ben', 'TX', '2026-11', 300), ('Chloe', 'NC', '2026-11', 50);
""")

question = ("Which Texas customers had more than 3 disputes "
            "in November 2026?")

# A model would write this SQL from the question and the
# table schema. Fixed here for the demo.
sql = """SELECT customer, COUNT(*) AS n FROM disputes
         WHERE state = 'TX' AND month = '2026-11'
         GROUP BY customer HAVING n > 3"""

def run_readonly(sql):
    # Only allow one SELECT statement: never let a model
    # change data. Use a read-only database user as well.
    s = sql.strip().lower()
    if not s.startswith("select") or ";" in s:
        raise ValueError("only single SELECT allowed")
    return db.execute(sql).fetchall()

print(question)
print(run_readonly(sql))
# Text chunks could never count rows exactly like this.
