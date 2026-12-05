import json,os,re
F=re.compile(r'[^\W_]+').findall
U=lambda w:w[0].isupper()and w!='I'
N=lambda s:[w for w in F(s)if U(w)]
L=lambda s:[w.lower()for w in F(s)]
M={'happy':'yay wonderful delighted celebrate glad sunshine','sad':'sorry hug comfort gentle tissues heart','tired':'rest nap cozy recharge cheer pillow','anxious':'breathe steady safe calm slowly grounded','angry':'vent unfair fuming rant frustrating steam','excited':'thrilling buzzing woohoo eager ecstatic hype','lonely':'company together friend beside alone visit','bored':'game puzzle adventure explore riddle quest'}
def a(c):
 n,m,h,g=c['name'],c['mood'],c['history'],c['message']
 w=set(x for x in L(g)if len(x)>2);r=[]
 for x in h:
  if x.startswith('user: ')and any(len(y)>2 and y.lower()in w for y in F(x[6:])):r+=[z for z in N(x[6:])if z not in r]
 e=[];k=N(g)
 if k:
  t='noted'
  for x in k:
   if len(t)+1+len(x)>100:e.append(t);t='noted '+x
   else:t+=' '+x
  e.append(t)
 p=[x[11:]for x in h if x.startswith('companion: ')]
 for x in M[m].split():
  s='Oh '+n+', '+x+(', I remember '+' and '.join(r)if r else '')+'.'
  if not p or L(p[-1])!=L(s):return{'reply':s,'remember':e}
 return{'reply':s+', tell me more.','remember':e}
i=os.environ.get('MAKEFUN_INPUT_DIR','/input');o=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
for d in os.listdir(i):
 if d.endswith('.in'):
  c=json.load(open(os.path.join(i,d),encoding='utf-8'))
  open(os.path.join(o,d[:-3]+'.out'),'w',encoding='utf-8').write(json.dumps(a(c),ensure_ascii=False)+'\n')
