"""Validate the workbook structure and calculate cancellation rates from grouped data."""
import csv
import gzip
from collections import defaultdict
from pathlib import Path
import sqlite3
import sys
import xml.etree.ElementTree as ET
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
COLUMNS = ['hotel', 'segment', 'lead_time', 'bookings', 'canceled']


def summarize(file):
    counts = defaultdict(lambda: [0, 0])
    opener = gzip.open if file.suffix == '.gz' else open
    with opener(file, 'rt', encoding='utf-8-sig', newline='') as src:
        for r in csv.DictReader(src):
            days = int(r['lead_time'])
            bucket = '0-7' if days <= 7 else '8-30' if days <= 30 else '31-90' if days <= 90 else '91+'
            pair = counts[r['hotel'], r['market_segment'], bucket]
            pair[0] += 1
            pair[1] += int(r['is_canceled'])
    return [list(key) + counts[key] for key in sorted(counts)]


def verify():
    workbook = ROOT/'workbook'/'Hotel_Booking_Cancellations.twbx'
    with ZipFile(workbook) as f:
        if f.testzip() or not any(i.endswith('.hyper') for i in f.namelist()):
            raise ValueError('Missing or invalid Tableau extract')
        xml = ET.fromstring(f.read(next(i for i in f.namelist() if i.endswith('.twb'))))
        if len(xml.findall('./worksheets/worksheet')) != 4 or len(xml.findall('./dashboards/dashboard')) != 1:
            raise ValueError('Unexpected workbook structure')
    with (ROOT/'data'/'booking_groups.csv').open(newline='') as src:
        r = csv.reader(src)
        if next(r) != COLUMNS:
            raise ValueError('Unexpected columns')
        rows = [v[:3] + list(map(int, v[3:])) for v in r]
    if len(sys.argv) == 2 and rows != summarize(Path(sys.argv[1])):
        raise ValueError('Source data disagrees with grouped file')
    con = sqlite3.connect(':memory:')
    con.execute('CREATE TABLE bookings (hotel TEXT, segment TEXT, lead_time TEXT, bookings INTEGER, canceled INTEGER, PRIMARY KEY (hotel,segment,lead_time))')
    con.executemany('INSERT INTO bookings VALUES (?,?,?,?,?)', rows)
    results = con.execute((ROOT/'analysis.sql').read_text()).fetchall()
    con.close()
    if [row[1:] for row in results] != [(119390,44224,37.0),(9576,7499,78.3)]:
        raise ValueError('Unexpected aggregation results')
    print('One dashboard with four worksheets and a packaged extract.')
    for label, total, canceled, rate in results:
        print(f'{label} | {canceled:,} of {total:,} canceled ({rate:.1f}%)')


if __name__ == '__main__':
    verify()
