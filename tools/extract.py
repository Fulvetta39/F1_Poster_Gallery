import csv,json,sys
D=sys.argv[1]
want=[(1988,"japan"),(1992,"monaco"),(1996,"japan"),(2000,"belgium"),(2000,"japan"),(2005,"japan"),(2006,"hungary"),(2008,"italy"),(2008,"brazil"),(2011,"canada"),(2012,"malaysia"),(2014,"canada"),(2019,"germany"),(2019,"italy"),(2020,"great-britain"),(2020,"italy"),(2020,"turkey"),(2021,"netherlands"),(2021,"abu-dhabi"),(2024,"australia"),(2024,"miami"),(2024,"monaco"),(2024,"hungary"),(2021,"great-britain"),(2021,"hungary"),(2021,"italy"),(2021,"sao-paulo"),(2022,"bahrain"),(2022,"great-britain"),(2022,"japan"),(2022,"sao-paulo"),(2023,"las-vegas"),(2024,"great-britain"),(2024,"sao-paulo"),(2024,"las-vegas"),(2024,"abu-dhabi"),(2025,"monaco"),(2025,"great-britain"),(2025,"abu-dhabi"),(2026,"australia"),(2026,"italy"),(2026,"spain"),(2026,"mexico")]
rd=lambda f:list(csv.DictReader(open(f"{D}/f1db-{f}.csv",encoding="utf-8")))
races={(int(r["year"]),r["grandPrixId"]):r for r in rd("races")}
drv={d["id"]:d for d in rd("drivers")}
con={c["id"]:c for c in rd("constructors")}
eng={c["id"]:c for c in rd("engine-manufacturers")}
res=rd("races-race-results");pit=rd("races-pit-stops");std=rd("races-driver-standings")
out={}
for y,g in want:
    r=races[(y,g)];rid=r["id"]
    rows=[x for x in res if x["raceId"]==rid]
    rows.sort(key=lambda x:int(x["positionDisplayOrder"]))
    stops={}
    for p in pit:
        if p["raceId"]==rid: stops.setdefault(p["driverId"],[]).append(int(p["lap"]))
    st={x["driverId"]:(x["positionNumber"],x["points"]) for x in std if x["raceId"]==rid}
    L=[]
    for x in rows:
        d=drv[x["driverId"]];c=con[x["constructorId"]];e=eng.get(x["engineManufacturerId"],{}).get("name","")
        team=c["name"] if (not e or e==c["name"]) else (f'{c["name"]}-{e[len(c["name"]):].strip()}' if e.startswith(c["name"]+" ") else f'{c["name"]}-{e}')
        L.append({"ab":d["abbreviation"],"id":x["driverId"],"n":d["firstName"]+" "+d["lastName"],"ln":d["lastName"],"no":x["driverNumber"],"t":team,"tf":c["name"],"pos":x["positionText"],"pn":int(x["positionNumber"]) if x["positionNumber"] else None,"grid":x["gridPositionText"] or "","laps":int(x["laps"] or 0),"time":x["time"] or "","gap":x["gap"] or "","gl":x["gapLaps"] or "","why":x["reasonRetired"] or "","pts":x["points"] or "","pit":stops.get(x["driverId"],[]),"cp":st.get(x["driverId"],("",""))[0],"cpp":st.get(x["driverId"],("",""))[1]})
    out[f"{y}-{g}"]={"laps":int(r["laps"]),"pitdata":bool(stops),"res":L}
    w=L[0];print(y,g,r["circuitId"],r["laps"],r["distance"],r["date"],"|",*[f'{x["pos"]}:{x["n"]}({x["t"]},g{x["grid"]},{x["gap"] or x["time"]},{x["why"]},cp{x["cp"]}/{x["cpp"]})' for x in L[:4]],file=sys.stderr)
json.dump(out,open(sys.argv[2],"w"),ensure_ascii=False,separators=(",",":"))
