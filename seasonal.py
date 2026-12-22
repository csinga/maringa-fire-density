"""Fire density through the seasons."""

from math import dist, exp, pi, isfinite


def analyze(data):
    h = data["bandwidth_km"]
    centers = data["centers"]
    if not isfinite(h) or h<=0 or not centers:
        raise ValueError("Provide a positive bandwidth and evaluation centers")
    out = {}
    for name,window in data["windows"].items():
        days,points = window["days"],window["points"]
        if type(days)!=int or days<=0:
            raise ValueError("Observed days must be positive integers")
        for p in [*points,*centers.values()]:
            if len(p)!=2 or not all(map(isfinite,p)):
                raise ValueError("Expected projected point pairs")
        density = {k:sum(exp(-0.5*(dist(p,q)/h)**2) for q in points)/(2*pi*h*h*days)
                   for k,p in centers.items()}
        out[name] = dict(count=len(points), daily_density={k:round(v,10) for k,v in density.items()},
                         peak_centers=[k for k,v in density.items() if v==max(density.values())] if points else [])
    return out

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
