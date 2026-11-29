#!/usr/bin/env python3
"""Offline bird-sighting notebook with Darwin Core-style CSV export."""
import argparse,csv,sqlite3,sys
from datetime import date
def db_open(path):
    db=sqlite3.connect(path); db.row_factory=sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS sightings(id INTEGER PRIMARY KEY,observed_on TEXT NOT NULL,common_name TEXT NOT NULL,scientific_name TEXT NOT NULL,count INTEGER NOT NULL,location TEXT NOT NULL,latitude REAL,longitude REAL,notes TEXT NOT NULL DEFAULT '')""")
    db.commit(); return db
def validate(observed_on,common_name,scientific_name,count,location,latitude=None,longitude=None):
    date.fromisoformat(observed_on)
    if not common_name.strip() or not scientific_name.strip() or not location.strip(): raise ValueError("species names and location are required")
    if count<1: raise ValueError("count must be at least one")
    if (latitude is None)!=(longitude is None): raise ValueError("latitude and longitude must be supplied together")
    if latitude is not None and not -90<=latitude<=90: raise ValueError("latitude must be between -90 and 90")
    if longitude is not None and not -180<=longitude<=180: raise ValueError("longitude must be between -180 and 180")
def add(path,**r):
    validate(r["observed_on"],r["common_name"],r["scientific_name"],r["count"],r["location"],r.get("latitude"),r.get("longitude"))
    with db_open(path) as db:
        cur=db.execute("INSERT INTO sightings(observed_on,common_name,scientific_name,count,location,latitude,longitude,notes) VALUES(?,?,?,?,?,?,?,?)",(r["observed_on"],r["common_name"].strip(),r["scientific_name"].strip(),r["count"],r["location"].strip(),r.get("latitude"),r.get("longitude"),r.get("notes","")))
        return cur.lastrowid
def search(path,term=None):
    with db_open(path) as db:
        if term:
            like=f"%{term}%"; rows=db.execute("SELECT * FROM sightings WHERE common_name LIKE ? OR scientific_name LIKE ? OR location LIKE ? ORDER BY observed_on,id",(like,like,like))
        else: rows=db.execute("SELECT * FROM sightings ORDER BY observed_on,id")
        return [dict(x) for x in rows]
def export(path,out):
    rows=search(path)
    fields=["eventDate","vernacularName","scientificName","individualCount","locality","decimalLatitude","decimalLongitude","occurrenceRemarks"]
    with open(out,"w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
        for r in rows: w.writerow(dict(zip(fields,[r["observed_on"],r["common_name"],r["scientific_name"],r["count"],r["location"],r["latitude"],r["longitude"],r["notes"]])))
    return len(rows)
def main(argv=None):
    p=argparse.ArgumentParser(description="Keep bird observations locally.")
    p.add_argument("--db",default="birdlog.sqlite3"); sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("add"); a.add_argument("--date",dest="observed_on",default=date.today().isoformat()); a.add_argument("--common-name",required=True); a.add_argument("--scientific-name",required=True); a.add_argument("--count",type=int,default=1); a.add_argument("--location",required=True); a.add_argument("--latitude",type=float); a.add_argument("--longitude",type=float); a.add_argument("--notes",default="")
    s=sub.add_parser("search"); s.add_argument("term",nargs="?")
    e=sub.add_parser("export"); e.add_argument("output")
    x=p.parse_args(argv)
    try:
        if x.cmd=="add": print(f"Saved observation #{add(x.db,**vars(x))}")
        elif x.cmd=="search":
            for r in search(x.db,x.term): print(f"{r['observed_on']} · {r['common_name']} ({r['scientific_name']}) · {r['count']} · {r['location']}")
        else: print(f"Exported {export(x.db,x.output)} observation(s)")
    except (ValueError,sqlite3.Error,OSError) as e: print(f"error: {e}",file=sys.stderr); return 2
    return 0
if __name__=="__main__": raise SystemExit(main())
