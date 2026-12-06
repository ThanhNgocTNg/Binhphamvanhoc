# Kiểm tra phân cảnh phủ đủ câu
```python
import re, sys; sys.path.insert(0, "<du_an>")
from script import SEG; from shots import SHOTS
sents=[(s[0],x) for s in SEG for p in s[3].split("\n\n") for x in re.split(r'(?<=[.?!])\s+',p) if x.strip()]
exp=1
for a,b,*_ in SHOTS:
    assert a==exp, (a,exp); assert len({sents[i-1][0] for i in range(a,b+1)})==1, (a,b); exp=b+1
assert exp==len(sents)+1; print(len(SHOTS),"cảnh,",len(sents),"câu – OK")
```
