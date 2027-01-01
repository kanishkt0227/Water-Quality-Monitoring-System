from pathlib import Path
import csv
base=Path.cwd()
def out(name,header,rows):
 with (base/name).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header.split('|'));w.writerows(rows)
def check(rows):
 ids=[0]+[r[0] for r in rows]+[86401]
 assert (len(ids)-2)==len(set(ids))-2 and all(i<j for i,j in zip(ids,ids[1:]))
 largest=max(b-a for a,b in zip(ids,ids[1:]))
 count=len(rows);resets=sum(r[1] for r in rows);bad=sum(r[2] for r in rows)
 return (count,largest,resets,bad,'Accept' if count>=86314 and largest<=3 and resets==0 and bad==0 else 'Reject')
result=[]
for name,skip,r,b,want in [('clean',[],0,0,'Accept'),('86 isolated',range(100,8700,100),0,0,'Accept'),('87 isolated',range(100,8800,100),0,0,'Reject'),('two together',[1123,1124],0,0,'Accept'),('three together',[1123,1124,1125],0,0,'Reject'),('reset',[],1,0,'Reject'),('invalid marked good',[],0,1,'Reject')]:
 missing=set(skip);v=check([(i,int(i==224 and r),int(i==225 and b)) for i in range(1,86401) if i not in missing]);assert v[-1]==want;result.append([name,*v])
out('D01-recheck.csv','Synthetic trace|Received|Largest separation s|Resets|Invalid shown valid|Rule',result)
print(result)

