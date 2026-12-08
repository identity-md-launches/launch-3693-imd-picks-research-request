import json,math,sys
G=json.load(open(sys.argv[1]))
teams=sorted({r[1] for r in G}|{r[4] for r in G})
ix={t:i for i,t in enumerate(teams)}
n=len(teams)
att=[0.0]*n;de=[0.0]*n;home=0.15;mu=math.log(sum(r[2]+r[3] for r in G)/(2*len(G)))
lam=float(sys.argv[4])
lr=0.02
for it in range(6000):
  ga=[0]*n;gd=[0]*n;gh=0;gm=0
  for d,h,hs,as_,a,_ in G:
    i,j=ix[h],ix[a]
    lh=math.exp(mu+home+att[i]+de[j]); la=math.exp(mu+att[j]+de[i])
    ga[i]+=hs-lh; gd[j]+=hs-lh; ga[j]+=as_-la; gd[i]+=as_-la; gh+=hs-lh; gm+=hs-lh+as_-la
  for k in range(n):
    att[k]+=lr*(ga[k]-lam*att[k]); de[k]+=lr*(gd[k]-lam*de[k])
  home+=lr*(gh-30*(home-math.log(1.2)))/len(G)*0.5; mu+=lr*gm/len(G)*0.5
# prior home adv clamp
def pois(l,k): return math.exp(-l)*l**k/math.factorial(k)
def probs(lh,la):
  M=[[pois(lh,i)*pois(la,j) for j in range(11)] for i in range(11)]
  P=lambda f: sum(M[i][j] for i in range(11) for j in range(11) if f(i,j))
  r={'H':P(lambda i,j:i>j),'D':P(lambda i,j:i==j),'A':P(lambda i,j:i<j),
     'O1.5':P(lambda i,j:i+j>=2),'O2.5':P(lambda i,j:i+j>=3),'O3.5':P(lambda i,j:i+j>=4),
     'BTTS':P(lambda i,j:i>0 and j>0)}
  for L in (1,2,3):
    r[f'H-{L}.5']=P(lambda i,j:i-j>L) ; r[f'A-{L}.5']=P(lambda i,j:j-i>L)
  r['H_DNB']=r['H']/(r['H']+r['A']); r['A_DNB']=r['A']/(r['H']+r['A'])
  # whole-line -1 / -2 home: win, push
  r['H-1 win/push']=(P(lambda i,j:i-j>=2),P(lambda i,j:i-j==1))
  r['H-2 win/push']=(P(lambda i,j:i-j>=3),P(lambda i,j:i-j==2))
  r['A-1 win/push']=(P(lambda i,j:j-i>=2),P(lambda i,j:j-i==1))
  return r
out={'mu':mu,'home':home,'teams':{t:(att[ix[t]],de[ix[t]]) for t in teams},'fixtures':{}}
fx=json.load(open(sys.argv[2]))
for num,away,homet in fx:
  i,j=ix[homet],ix[away]
  lh=math.exp(mu+home+att[i]+de[j]); la=math.exp(mu+att[j]+de[i])
  sc={}
  for name,mh,ma in [('base',1,1),('home rotated/weakened (-15% home xG)',0.85,1),('away rotated/weakened (-15% away xG)',1,0.85),('cagey/low tempo (-15% both)',0.85,0.85),('open game (+15% both)',1.15,1.15)]:
    sc[name]=probs(lh*mh,la*ma)
  out['fixtures'][num]={'home':homet,'away':away,'lh':lh,'la':la,'sc':sc}
json.dump(out,open(sys.argv[3],'w'),indent=1)
print('mu',round(math.exp(mu),3),'homeadv',round(math.exp(home),3))
for t in teams: print(f"{t:25s} att {att[ix[t]]:+.2f} def {de[ix[t]]:+.2f}")
for k,v in out['fixtures'].items():
  b=v['sc']['base']
  rng=lambda key: (min(s[key] for s in v['sc'].values() if not isinstance(s[key],tuple)),max(s[key] for s in v['sc'].values()))
  print(k,v['away'],'@',v['home'],'xG %.2f-%.2f'%(v['lh'],v['la']),{kk:(round(vv,3) if not isinstance(vv,tuple) else tuple(round(x,3) for x in vv)) for kk,vv in b.items()})
  print('   ranges',{kk:tuple(round(x,3) for x in rng(kk)) for kk in ['H','D','A','O2.5','O3.5','BTTS','H-1.5','H-2.5','H_DNB','A_DNB']})
