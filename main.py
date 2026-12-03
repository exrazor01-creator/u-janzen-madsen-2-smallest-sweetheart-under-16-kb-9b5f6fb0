import json,os,re,sys
W=re.compile(r'[^\W_]+')
def ws(t):return W.findall(t)
def ns(t):return [x for x in ws(t) if x[0].isupper() and x!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
a=sys.argv[1:]
p=a[0] if a else '/input/'+[x for x in sorted(os.listdir('/input')) if x.endswith('.in')][0]
d=json.load(open(p,encoding='utf-8'))
m={x.lower() for x in ws(d['message']) if len(x)>2}
r=[]
for h in d['history']:
 if h.startswith('user:'):
  t=h.split(': ',1)[1]
  if m&{x.lower() for x in ws(t) if len(x)>2}:r+=[x for x in ns(t) if x not in r]
q=[x for x in r if x not in ws(d['name'])]
s=d['name']+', '+M[d['mood']]+(' '+' '.join(q) if q else '')+' tell me more about that please'
c=[h.split(': ',1)[1] for h in d['history'] if h.startswith('companion:')]
if c and [x.lower() for x in ws(s)]==[x.lower() for x in ws(c[-1])]:s+=' again'
n=ns(d['message'])
n=[x for i,x in enumerate(n) if x not in n[:i]]
e=n if len(n)<11 else [' '.join(n)]
o=a[1] if len(a)>1 else '/output/'+os.path.basename(p)[:-3]+'.out'
os.makedirs('/output',exist_ok=True)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':s,'remember':e},ensure_ascii=False)+'\n')
