import sys
from pathlib import Path


CODE_LIST = {'.cpp', '.hpp', '.c', '.h', '.py', '.pyw', '.cs', '.js', '.java'}
WHITE_LIST = CODE_LIST | {'.html', '.json', '.txt', '.ipynb'}
folders = [Path(r'D:\Andrew\C++')]

def kind(extension):
    if extension in CODE_LIST:
        return 'C'
    elif extension in WHITE_LIST:
        return 'W'
    else:
        return 'O'


d = {}
for folder in folders:
    for el in folder.glob('**/*'):
        if el.is_file():
            ext = el.suffix
            if ext in d:
                d[ext] += 1
            else:
                d[ext] = 1


sorted_data = sorted(d.items(), key=lambda x: x[1], reverse=True)


print(f"{'Extension':>10} {'Count':>8}    {'Kind'}")
print("-" * 30)
for ext, count in sorted_data:
    mark = kind(ext)
    print(f"{ext:>10} {count:8} {mark}")