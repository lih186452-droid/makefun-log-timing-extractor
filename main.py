import re
from pathlib import Path

folder = Path('/input')
if folder.exists():
    source = next(folder.glob('*.in'))
    output = Path('/output') / (source.stem + '.out')
    output.parent.mkdir(exist_ok=True)
    text = source.read_text()
else:
    source = Path('input.txt')
    output = Path('output.txt')
    text = source.read_text() if source.exists() else 'took=7ms took=2ms'

total = sum(int(m[1]) for m in re.finditer(r'took=(\d{1,30})ms', text))
output.write_text(str(total) + '\n')
