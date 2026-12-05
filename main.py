#!/usr/bin/env python3
"""Estimate room reverberation time with the Sabine approximation."""
import argparse,json,math,sys
from pathlib import Path
def estimate(length,width,height,surfaces):
 if any(not math.isfinite(x) or x<=0 for x in (length,width,height)): raise ValueError("dimensions must be positive finite numbers")
 absorption=0.0
 for s in surfaces:
  area=float(s["area"]); alpha=float(s["absorption"])
  if not math.isfinite(area) or not math.isfinite(alpha) or area<0 or not 0<=alpha<=1: raise ValueError("area must be >=0 and absorption must be 0..1")
  absorption+=area*alpha
 if absorption<=0: raise ValueError("equivalent absorption area must be positive")
 volume=length*width*height
 return {"volume_m3":volume,"absorption_m2_sabin":absorption,"rt60_seconds":0.161*volume/absorption}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("room",nargs="?"); p.add_argument("--json",action="store_true"); p.add_argument("--self-test",action="store_true"); a=p.parse_args()
 if a.self_test:
  r=estimate(5,4,2.5,[{"area":50,"absorption":0.5}]); assert abs(r["rt60_seconds"]-0.322)<1e-9; print("Self-test passed"); return 0
 if not a.room: print("Provide a room JSON file",file=sys.stderr); return 2
 try:
  d=json.loads(Path(a.room).read_text(encoding="utf-8")); r=estimate(float(d["length"]),float(d["width"]),float(d["height"]),d["surfaces"])
 except (OSError,json.JSONDecodeError,KeyError,TypeError,ValueError) as e: print(e,file=sys.stderr); return 2
 if a.json: print(json.dumps(r,indent=2))
 else:
  print(f"Volume: {r['volume_m3']:.2f} m³\nEquivalent absorption: {r['absorption_m2_sabin']:.2f} m² sabin\nEstimated RT60: {r['rt60_seconds']:.2f} s")
  print("Simplified estimate; real absorption varies by frequency and room geometry.")
 return 0
if __name__=="__main__": raise SystemExit(main())
