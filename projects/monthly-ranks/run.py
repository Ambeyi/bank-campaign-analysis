import argparse
import csv
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent


def compare(rows):
    with sqlite3.connect(':memory:') as db:
        db.execute('''CREATE TABLE monthly (
            month TEXT PRIMARY KEY CHECK(length(month)>0),
            records INTEGER CHECK(records>0),
            subscriptions INTEGER CHECK(subscriptions BETWEEN 0 AND records)
        )''')
        data = [(r['segment'].strip().lower(), int(r['records']), int(r['subscriptions']))
                for r in rows if r['dimension'] == 'month']
        if not data:
            raise ValueError('No monthly rows')
        db.executemany('INSERT INTO monthly VALUES (?, ?, ?)', data)
        db.row_factory = sqlite3.Row
        return [dict(r) for r in db.execute((HERE/'monthly.sql').read_text())]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Compare monthly campaign ranks')
    parser.add_argument('source', type=Path)
    parser.add_argument('--output', type=Path, default=HERE/'results/months.csv')
    args = parser.parse_args()
    with args.source.open(encoding='utf-8-sig', newline='') as stream:
        result = compare(csv.DictReader(stream))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=list(result[0]))
        writer.writeheader()
        writer.writerows(result)
