"""Underdog vs sportsbook (OddsPapi backfill) comparison on our logged NBA lines. Needs box scores saved to /tmp/nba_box2.csv
(see nba/grade.box_scores). Prints log loss, EV-at-Underdog-price bets and line-gap results, opening and closing."""
import sys, glob, re, unicodedata, numpy as np, pandas as pd
sys.path[:0]=['nba','.']
import grade, market_weights as mw
from pricing import two_sided_profits
box=pd.read_csv('/tmp/nba_box2.csv')
L=grade.load_logged_lines(sorted(glob.glob('data/nba_lines/*.csv')))
d,_=grade.attach_results(L[L.date.isin(set(box.date))],box)
d=mw.prepare(d)                          # adds p_model, p_mkt (Underdog no-vig), y; drops pushes/unpriced
H=pd.concat([pd.read_csv(f) for f in glob.glob('data/nba_book_hist/2026-*.csv')])
MK={"points":"Points","rebounds":"Rebounds","assists":"Assists","threes":"3 Point FG","pra":"Points + Assists + Rebounds",
    "pr":"Points + Rebounds","pa":"Points + Assists","ra":"Assists + Rebounds","steals":"Steals","blocks":"Blocks"}
inv={f"Over Under Player {v} (incl. overtime)":k for k,v in MK.items()}
H=H[H.market.isin(inv)].copy(); H["stat"]=H.market.map(inv)
norm=lambda s: re.sub(r"[^a-z]","",unicodedata.normalize("NFKD",str(s)).encode("ascii","ignore").decode().lower().replace(" jr","").replace(" iii","").replace(" ii",""))
H["key"]=H.player.map(norm); d["key"]=d.player.map(norm)
H["side"]=H.side.str.lower()
w=H.pivot_table(index=["date","book","key","stat","line"],columns="side",values="close_price",aggfunc="last").dropna(subset=["over","under"]).reset_index()
w["p_book"]=(1/w.over)/((1/w.over)+(1/w.under))
# main line per book/player/stat = line whose over/under prices are closest to even
w["even"]=(w.p_book-0.5).abs()
main=w.sort_values("even").groupby(["date","book","key","stat"]).head(1)
print("logged lines graded & priced:", len(d))
for book in ["fanduel","draftkings","pinnacle"]:
    ex=d.merge(w[w.book==book][["date","key","stat","line","p_book"]],on=["date","key","stat","line"])
    mn=d.merge(main[main.book==book][["date","key","stat","line"]].rename(columns={"line":"bline"}),on=["date","key","stat"])
    print(f"\n== {book}: same-line matches {len(ex)}, main-line matches {len(mn)}")
    if len(ex)>50:
        y=ex.y.to_numpy(); ll=lambda p:-(y*np.log(np.clip(p,1e-4,1-1e-4))+(1-y)*np.log(np.clip(1-p,1e-4,1-1e-4))).mean()
        print("  log loss  model %.4f | underdog %.4f | %s %.4f"%(ll(ex.p_model),ll(ex.p_mkt),book,ll(ex.p_book)))
        # bet the Underdog side the book says is underpriced: book no-vig chance vs UD break-even
        ex["prof_o"]=[two_sided_profits(o)[0] if two_sided_profits(o) else np.nan for o in ex.odds]
        ex["prof_u"]=[two_sided_profits(o)[1] if two_sided_profits(o) else np.nan for o in ex.odds]
        for thr in [0.0,0.03,0.06]:
            evo=ex.p_book*(1+ex.prof_o)-1; evu=(1-ex.p_book)*(1+ex.prof_u)-1
            side=np.where(evo>=evu,"o","u"); ev=np.maximum(evo,evu); m=ev>thr
            win=np.where(side=="o",ex.y==1,ex.y==0); prof=np.where(side=="o",ex.prof_o,ex.prof_u)
            u=np.where(win,prof,-1)[m]
            print(f"  bets where {book} says EV>{int(thr*100)}% at Underdog price: {m.sum()} bets, hit {win[m].mean():.1%}, {np.nansum(u):+.1f}u ({np.nanmean(u):+.1%}/bet)")
    if len(mn)>50:
        mn["gap"]=mn.bline-mn.line          # book's main line minus Underdog's line (>0: book expects more)
        mn["gb"]=pd.cut(mn.gap,[-99,-1.5,-0.25,0.25,1.5,99],labels=["book ≤-2","book -1","same","book +1","book ≥+2"])
        print("  Underdog over-rate by line gap:"); print(mn.groupby("gb",observed=True).y.agg(["size","mean"]).round(3).to_string())

print("\n\n######## money test: bet the Underdog side the book's main line points to")
for which in ["open_price","close_price"]:
    w2=H.pivot_table(index=["date","book","key","stat","line"],columns="side",values=which,aggfunc="last").dropna(subset=["over","under"]).reset_index()
    w2["p"]=(1/w2.over)/((1/w2.over)+(1/w2.under)); w2["even"]=(w2.p-0.5).abs()
    mn2=w2.sort_values("even").groupby(["date","book","key","stat"]).head(1)
    for book in ["fanduel","draftkings"]:
        m=d.merge(mn2[mn2.book==book][["date","key","stat","line"]].rename(columns={"line":"bline"}),on=["date","key","stat"])
        m["gap"]=m.bline-m.line
        po=[two_sided_profits(o) for o in m.odds]
        m["prof_o"]=[p[0] if p else np.nan for p in po]; m["prof_u"]=[p[1] if p else np.nan for p in po]
        for lo,lab in [(0.75,"gap ≥1"),(1.75,"gap ≥2")]:
            k=m.gap.abs()>=lo; s=np.where(m.gap>0,"o","u")
            win=np.where(s=="o",m.y==1,m.y==0); prof=np.where(s=="o",m.prof_o,m.prof_u); u=np.where(win,prof,-1)
            print(f"{which[:-6]:5s} {book:10s} {lab}: {k.sum():4d} bets, hit {win[k].mean():.1%}, avg payout {np.nanmean(1+prof[k]):.2f}x, {np.nansum(u[k]):+.1f}u ({np.nanmean(u[k]):+.1%}/bet)")
        if which=="open_price":
            kk=m.gap.abs()>=1.75
            for half,(a,b) in {"Nov 25-Dec 3":("2026-11-25","2026-12-03"),"Dec 4-10":("2026-12-04","2026-12-10")}.items():
                h=kk&(m.date>=a)&(m.date<=b); s=np.where(m.gap>0,"o","u"); win=np.where(s=="o",m.y==1,m.y==0); prof=np.where(s=="o",m.prof_o,m.prof_u); u=np.where(win,prof,-1)
                print(f"      {half}: {h.sum()} bets, hit {win[h].mean():.1%}, {np.nansum(u[h]):+.1f}u")
            print(m[kk].groupby("stat").size().to_dict())

print("\n######## exact-line EV test with OPENING book prices")
w3=H.pivot_table(index=["date","book","key","stat","line"],columns="side",values="open_price",aggfunc="last").dropna(subset=["over","under"]).reset_index()
w3["p_book"]=(1/w3.over)/((1/w3.over)+(1/w3.under))
for book in ["fanduel","draftkings","pinnacle"]:
    ex=d.merge(w3[w3.book==book][["date","key","stat","line","p_book"]],on=["date","key","stat","line"])
    po=[two_sided_profits(o) for o in ex.odds]; ex["prof_o"]=[p[0] if p else np.nan for p in po]; ex["prof_u"]=[p[1] if p else np.nan for p in po]
    evo=ex.p_book*(1+ex.prof_o)-1; evu=(1-ex.p_book)*(1+ex.prof_u)-1
    side=np.where(evo>=evu,"o","u"); ev=np.maximum(evo,evu); win=np.where(side=="o",ex.y==1,ex.y==0); prof=np.where(side=="o",ex.prof_o,ex.prof_u); u=np.where(win,prof,-1)
    for thr in [0.0,0.03]:
        m=ev>thr; print(f"{book:10s} EV>{int(thr*100)}%: {m.sum()} bets, hit {win[m].mean():.1%}, {np.nansum(u[m]):+.1f}u ({np.nanmean(u[m]):+.1%}/bet)")
