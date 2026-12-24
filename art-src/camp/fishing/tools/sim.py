from math import erf,sqrt
from functools import lru_cache
G=[("흔함",.30,1600,2),("드묾",.22,1300,3),("희귀",.16,1100,3),("전설",.12,950,4)]
R=[("낡은",1.0,2),("참나무",1.15,2),("강철",1.3,3),("심연",1.5,3)]
def ph(win,s): return erf(win/2/s/sqrt(2))
def rate(w,per,need,mult,M,s):
    @lru_cache(None)
    def f(h,m):
        if h>=need: return 1.0
        if m>=M: return 0.0
        p=ph(w*mult*per*.85**h/2,s)
        return p*f(h+1,m)+(1-p)*f(h,m+1)
    return f(0,0)
for s in (60,40,25):
    print("sigma",s)
    for r in R:
        print(" ",r[0],[f"{g[0]} {rate(g[1],g[2],g[3],r[1],r[2],s)*100:.0f}%" for g in G], "첫 창", [round(g[1]*r[1]*g[2]/2) for g in G])
