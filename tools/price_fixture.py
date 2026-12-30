"""Public arithmetic fixture only. Run with Python 3.12."""
from statistics import quantiles,mean
from math import sqrt
from datetime import datetime,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
import csv
out=Path.cwd()
start=datetime(2026,1,12,tzinfo=timezone.utc)
hist=[10]*10+[50]*148+[90]*10
q=quantiles(hist,n=100,method='inclusive')
assert (q[4],q[94])==(10,90)
def extreme(x):return x<q[4] or x>q[94]
def stamp(i):return (start+timedelta(hours=i)).isoformat()
with (out/'history.csv').open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['utc','lmp'])
 w.writerows((stamp(i-168),v) for i,v in enumerate(hist))
rows=[(0,5,2,8),(100,85,80,95),(50,95,40,100),(60,60,55,65)]
for n in [4,48]:
 data=rows+[(50,50,45,55)]*(n-4)
 errors=[]; scores=[]; tp=fp=fn=0
 with (out/f'public{n}.csv').open('w',newline='') as f:
  w=csv.writer(f)
  w.writerow(['utc','actual','point','lower','upper'])
  for i,(y,p,l,u) in enumerate(data):
   w.writerow([stamp(i),y,p,l,u])
   errors.append(abs(p-y))
   scores.append(u-l+20*max(l-y,0,y-u))
   tp+=extreme(y) and extreme(p)
   fp+=not extreme(y) and extreme(p)
   fn+=extreme(y) and not extreme(p)
 assert (tp,fp,fn)==(1,1,1)
 assert sum(errors)==65 and sum(x*x for x in errors)==2275 and sum(scores)==231+10*(n-4)
 print(n,mean(errors),sqrt(mean(x*x for x in errors)),2*tp/(2*tp+fp+fn),mean(scores))
zone=ZoneInfo('America/Los_Angeles')
for m,d,h in [(3,8,23),(11,1,25)]:
 a=datetime(2026,m,d,tzinfo=zone)
 assert ((a+timedelta(days=1)).timestamp()-a.timestamp())/3600==h
 print('DST fixture',m,d,h)
