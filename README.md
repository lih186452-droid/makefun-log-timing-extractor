[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/rank.svg?repo=lih186452-droid/makefun-log-timing-extractor)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/reward.svg?repo=lih186452-droid/makefun-log-timing-extractor)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

# Smallest Log Timing Extractor

## Method

Read `/input/<id>.in` and write the sum followed by a newline to `/output/<id>.out`. Count every occurrence of `took=` followed immediately by 1–30 digits and then `ms`, anywhere on a line. No matches yields zero.

## Local test

When `/input` is absent, the script reads `input.txt` or uses a built-in sample if the file is missing.

```sh
printf 'took=007ms took=2ms\nstatus=200\ntook=8s\n' > input.txt
python3 main.py
cat output.txt  # 9
```
