[![make.fun bounty](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) [![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Hagai17/json-cleanup-dec17/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88) [![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/Hagai17/json-cleanup-dec17/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

A Node.js 22 program (standard library only) that reads a JSON array of
objects from stdin, keeps the first record for each `id`, sorts the survivors
by ascending numeric id (negatives and large safe integers handled
numerically), and writes the resulting JSON array to stdout with every field
preserved. Deduplication is a single pass through a `Map`; empty input yields
`[]`.

## Run

`main.py` writes the entry program to `/output/entry.txt`
(override the destination with the `ENTRY_OUTPUT` environment variable):

```sh
python3 main.py
echo '[{"id":2,"name":"b"},{"id":1,"name":"a"},{"id":2,"name":"dup"}]' | node /output/entry.txt
# [{"id":1,"name":"a"},{"id":2,"name":"b"}]
```
