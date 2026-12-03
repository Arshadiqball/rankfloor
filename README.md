# rankfloor

A decayed memory is kept only while its rank stays at or above the floor.

`ship` is the new rule. It writes `kept.txt` only when that rule passes. The copied tool `decaycurve` is unchanged.

No API key. Python 3.11 or newer and the standard library.

## Run

```bash
python test_rankfloor.py
```
