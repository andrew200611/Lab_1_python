import sys
import csv
from pathlib import Path
from datetime import datetime as dt


CODE_LIST = {'.cpp', '.hpp', '.c', '.h', '.py', '.pyw', '.cs', '.js', '.java'}
WHITE_LIST = CODE_LIST | {'.html', '.json', '.txt', '.ipynb'}
folders = [Path(r'D:\Andrew\C++')]



def _created_at_Linux(path):
    ctime = path.stat().st_ctime
    cdate = dt.fromtimestamp(ctime)
    return cdate.year, cdate.month


def _created_at_Windows(path):
    ctime = path.stat().st_birthtime
    cdate = dt.fromtimestamp(ctime)
    return cdate.year, cdate.month


if sys.platform.startswith('win'):
    created_at = _created_at_Windows
else:
    created_at = _created_at_Linux


def kind(extension):
    if extension in CODE_LIST: return 'C'
    return 'W' if extension in WHITE_LIST else 'O'


def lines_counter(path):
    count = 0
    try:
        with open(path) as f:
            for line in f:
                if not line.isspace():
                    count += 1
    except:
        return 0
    return count



d_csv = {}
for folder in folders:
    for el in folder.glob('**/*'):
        if el.is_file() and el.suffix in WHITE_LIST:
            y, m = created_at(el)
            ext = el.suffix
            key = (y, m, ext)

            d_csv.setdefault(key, [0, 0, 0])
            d_csv[key][0] += 1
            d_csv[key][1] += el.stat().st_size
            if kind(ext) == 'C':
                d_csv[key][2] += lines_counter(el)


sorted_list = sorted(d_csv.items())
csv_rows = []
for key, values in sorted_list:
    row = list(key) + values

    if row[5] == 0:
        row[5] = None
    csv_rows.append(row)


headers = ['year', 'mon', 'ext', 'cnt', 'size', 'lines']
with open('lab1_1.csv', 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(csv_rows)

print("Done")