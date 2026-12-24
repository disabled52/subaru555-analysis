"""Run with Python 3. No third-party dependencies."""
from pathlib import Path
import sqlite3

def effect(volume, before, after, hourly_rate, monthly_cost):
    hours = (before - after) * volume / 60
    return hours, hours * hourly_rate - monthly_cost

if __name__ == "__main__":
    query = Path(__file__).with_name("kpi.sql").read_text(encoding="utf-8")
    with sqlite3.connect(":memory:") as db:
        rows = db.execute(query).fetchall()
    print("stage | n | lead_min | sla_pct | error_pct")
    for row in rows:
        print(*row, sep=" | ")
    assert rows == [("A", 3, 40, 33.3, 33.3), ("B", 3, 20, 66.7, 0)]
    hours, value = effect(150, 8, 3, 600, 2500)
    assert (hours, value) == (12.5, 5000)
    print(f"Monthly scenario: {hours} hours, {value} RUB")
