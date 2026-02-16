import sys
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



monthly_stats = {}
for folder in folders:
    for el in folder.glob('**/*'):
        if el.is_file() and el.suffix in WHITE_LIST:
            y, m = created_at(el)

            if (y > 2024) or (y == 2024 and m >= 9):
                key = (y, m)
                monthly_stats.setdefault(key, [0, 0, 0])

                monthly_stats[key][0] += 1
                monthly_stats[key][1] += el.stat().st_size
                if kind(el.suffix) == 'C':
                    monthly_stats[key][2] += lines_counter(el)


sorted_months = sorted(monthly_stats.items())
print(f"{'Year':<6} {'Mon':<4} {'Cnt':<7} {'Size':<12} {'Lines':<8} {'AvgSize':<10} {'AvgLines':<8}")
print("---------------------------------------------------------------")

for (year, mon), values in sorted_months:
    cnt, size, lines = values
    avg_size = size / cnt if cnt > 0 else 0
    avg_lines = lines / cnt if cnt > 0 else 0
    print(f"{year:<6} {mon:02}{' ':<2} {cnt:<7} {size:<12} {lines:<8} {avg_size:<10.1f} {avg_lines:<8.1f}")