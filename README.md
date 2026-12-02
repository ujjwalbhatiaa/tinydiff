# tinydiff

A small line-based diff tool in pure Python. It computes a longest common subsequence
(dynamic programming) and prints removed lines with `-` and added lines with `+`.

```
python tinydiff.py old.txt new.txt
```

The exit code is 0 when the files match, 1 when they differ and 2 on bad usage.

Run the tests:

```
python -m unittest -v
```

Notes: the table is O(n*m) in time and memory, which is fine for small files. Myers' O(ND)
algorithm would be the next step for large inputs.
