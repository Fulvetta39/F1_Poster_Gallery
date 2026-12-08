import json,math,sys
d=json.load(open(sys.argv[1]))
ids=["bh-2002","us-2023","es-2026","mx-1962","my-1999","us-2022","au-1953","jp-1962","mc-1929","be-1925","hu-1986","it-1922","br-1940","ca-1978","de-1932","gb-1948","tr-2005","nl-1948","ae-2009"]
out={}
for f in d['features']:
    i=f['properties']['id']
    if i not in ids: continue
    c=f['geometry']['coordinates']
    lat0=sum(p[1] for p in c)/len(c)
    k=math.cos(math.radians(lat0))
    pts=[(p[0]*k*111320, -p[1]*110540) for p in c]  # meters, y down
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    mx,my=min(xs),min(ys); w=max(xs)-mx; h=max(ys)-my
    s=1000/max(w,h)
    P=[((x-mx)*s,(y-my)*s) for x,y in pts]
    # drop near duplicates
    Q=[P[0]]
    for p in P[1:]:
        if math.dist(p,Q[-1])>1.2: Q.append(p)
    closed=math.dist(Q[0],Q[-1])<25
    if math.dist(Q[0],Q[-1])<3: Q=Q[:-1]
    # meters per unit for scale bar
    out[i]={"p":[round(v,1) for q in Q for v in q],"w":round(w*s,1),"h":round(h*s,1),"mpu":round(1/s,4),"start":[round(Q[0][0],1),round(Q[0][1],1)],"next":[round(Q[3][0],1),round(Q[3][1],1)],"n":len(Q),"closed":closed}
    print(i,len(c),len(Q),closed,round(w),round(h),file=sys.stderr)
json.dump(out,open(sys.argv[2],'w'))
