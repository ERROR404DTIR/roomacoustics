#!/usr/bin/env python3
"""Estimate reverberation time (RT60) with the Sabine equation."""
import argparse, json, math, sys
from pathlib import Path

def estimate(length,width,height,surfaces):
    dims=(length,width,height)
    if any(not math.isfinite(x) or x<=0 for x in dims): raise ValueError("room dimensions must be positive finite numbers")
    volume=length*width*height
    area=0.0
    for item in surfaces:
        try: a=float(item["area"]); alpha=float(item["absorption"])
        except (KeyError,TypeError,ValueError): raise ValueError("each surface needs numeric area and absorption")
        if not math.isfinite(a) or not math.isfinite(alpha) or a<0 or not 0<=alpha<=1:
            raise ValueError("surface area must be >= 0 and absorption must be between 0 and 1")
        area += a*alpha
    if area<=0: raise ValueError("total equivalent absorption area must be greater than zero")
    return {"volume_m3":volume,"absorption_m2":area,"rt60_seconds":0.161*volume/area}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("room",help="JSON file with length, width, height and surfaces")
    p.add_argument("--json",action="store_true",help="print machine-readable JSON")
    p.add_argument("--self-test",action="store_true")
    a=p.parse_args()
    if a.self_test:
        r=estimate(5,4,2.5,[{"area":50,"absorption":0.5}])
        assert abs(r["rt60_seconds"]-0.161*50/25)<1e-9
        print("Self-test passed."); return 0
    try:
        d=json.loads(Path(a.room).read_text(encoding="utf-8"))
        r=estimate(float(d["length"]),float(d["width"]),float(d["height"]),d["surfaces"])
    except (OSError,json.JSONDecodeError,KeyError,TypeError,ValueError) as e:
        print(f"roomacoustics: {e}",file=sys.stderr); return 2
    if a.json: print(json.dumps(r,indent=2))
    else:
        print(f"Room volume: {r['volume_m3']:.2f} m³")
        print(f"Equivalent absorption: {r['absorption_m2']:.2f} m² sabin")
        print(f"Estimated RT60: {r['rt60_seconds']:.2f} seconds")
        print("Estimate only: real rooms vary with frequency, furnishings and geometry.")
    return 0

if __name__=="__main__": raise SystemExit(main())
