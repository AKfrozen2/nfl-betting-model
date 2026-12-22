"""Underdog (as logged in the morning) vs. sportsbook OPENING and CLOSING prices, old games vs. new. Closing prices include news
from after we logged, so a closing-price edge is not one we could have bet at the logged price. usage: python tools/book_timing_test.py"""
import sys,glob,re,unicodedata; sys.path[:0]=['nba','.']
import numpy as np,pandas as pd,grade,market_weights as mw
from pricing import two_sided_profits
fs=glob.glob('data/nba_book_hist/2026-*.csv'); ds=sorted({f.split('/')[-1][:10] for f in fs}); box=grade.box_scores(ds); box.to_csv('/tmp/nba_box2.csv',index=False)
L=grade.load_logged_lines(sorted(glob.glob('data/nba_lines/*.csv'))); d,_=grade.attach_results(L[L.date.isin(set(box.date))],box); d=mw.prepare(d)
H=pd.concat([pd.read_csv(f) for f in fs]); MK={"points":"Points","rebounds":"Rebounds","assists":"Assists","threes":"3 Point FG","pra":"Points + Assists + Rebounds","pr":"Points + Rebounds","pa":"Points + Assists","ra":"Assists + Rebounds","steals":"Steals","blocks":"Blocks"}
inv={f"Over Under Player {v} (incl. overtime)":k for k,v in MK.items()}; H=H[H.market.isin(inv)].copy(); H['stat']=H.market.map(inv)
norm=lambda s: re.sub(r"[^a-z]","",unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().replace(" jr","").replace(" iii","").replace(" ii",""))
H['key']=H.player.map(norm); d['key']=d.player.map(norm); H['side']=H.side.str.lower()
px=[two_sided_profits(o) or (np.nan,np.nan) for o in d.odds]; d['po']=[a for a,_ in px]; d['pu']=[b for _,b in px]
ll=lambda p,y:-(y*np.log(p.clip(1e-4,1-1e-4))+(1-y)*np.log((1-p).clip(1e-4,1-1e-4))).mean(); rng=np.random.default_rng(0)
for when in('open_price','close_price'):
  for book in('pinnacle','fanduel','draftkings'):
    w=H[H.book==book].pivot_table(index=['date','key','stat','line'],columns='side',values=when,aggfunc='last').dropna(subset=['over','under']).reset_index(); w['pb']=(1/w.over)/((1/w.over)+(1/w.under))
    x=d.merge(w[['date','key','stat','line','pb']],on=['date','key','stat','line']).dropna(subset=['po','pu'])
    for nm,q in(('old ≤Dec10',x.date<='2026-12-10'),('NEW Dec11+',x.date>'2026-12-10')):
        z=x[q]; y=z.y.astype(float); print(f"\n{when[:5]} {book} {nm}: n={len(z)} log loss model {ll(z.p_model,y):.4f} UD {ll(z.p_mkt,y):.4f} book {ll(z.pb,y):.4f}",end=' ')
        eo,eu=z.pb*(1+z.po)-1,(1-z.pb)*(1+z.pu)-1; ov=(eo>=eu).to_numpy(); ev=np.maximum(eo,eu).to_numpy(); u=np.where(np.where(ov,y==1,y==0),np.where(ov,z.po,z.pu),-1.0)
        for th in(0,.03,.06):
            k=u[ev>th]
            if len(k): b=[k[rng.integers(0,len(k),len(k))].mean() for _ in range(500)]; print(f"| >{th:.0%}: {int((k>0).sum())}-{int((k<0).sum())} {k.sum():+.1f}u ({k.mean():+.1%} [{np.quantile(b,.05):+.0%},{np.quantile(b,.95):+.0%}])",end=' ')
print()
