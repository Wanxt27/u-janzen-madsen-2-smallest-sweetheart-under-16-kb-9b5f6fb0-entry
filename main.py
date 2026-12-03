import json,glob,os,re
W=re.compile(r'[^\W_]+').findall
M='yay wonderful delighted celebrate glad sunshine|sorry hug comfort gentle tissues heart|rest nap cozy recharge cheer pillow|breathe steady safe calm slowly grounded|vent unfair fuming rant frustrating steam|thrilling buzzing woohoo eager ecstatic hype|company together friend beside alone visit|game puzzle adventure explore riddle quest'.split('|')
O='happy sad tired anxious angry excited lonely bored'.split()
def s(c):
 n,m,h=c['name'],c['message'],c['history']
 w=W(m);L={x.lower() for x in w if len(x)>2}
 u=[t[6:] for t in h if t[:6]=='user: ']
 p=[t[11:] for t in h if t[:11]=='companion: ']
 r=list(dict.fromkeys(x for t in u if L&{y.lower() for y in W(t)} for x in W(t) if x!='I' and x[0].isupper()))
 g=list(dict.fromkeys(x for x in w if x!='I' and x[0].isupper()))
 q=n+', '+M[O.index(c['mood'])].split()[0]+(' '+' '.join(r) if r else '')+' again'
 e=['today','now','always'];i=0
 while p and [x.lower() for x in W(q)]==[x.lower() for x in W(p[-1])]:
  q+=' '+e[i%3];i+=1
 return {'reply':q,'remember':['met '+x for x in g[:10]]}
os.makedirs('/output',exist_ok=True)
for f in glob.glob('/input/*.in'):
 d=json.load(open(f,encoding='utf-8'))
 open('/output/'+f[7:-3]+'.out','w',encoding='utf-8').write(json.dumps(s(d),ensure_ascii=False)+'\n')
