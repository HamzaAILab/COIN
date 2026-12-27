"""Build a self-contained interactive HTML report from fresh Python runs."""
import argparse
import json
from pathlib import Path
from coin import DATA, run


def build(output, graph=None, labels=None):
    sources = {"Figure 3": (DATA/"figure3.csv", None),
               "Star example": (DATA/"star.csv", None),
               "Karate": (DATA/"karate.csv", DATA/"karate_labels.csv")}
    if graph:
        sources = {"Custom network": (graph, labels), **sources}
    results = {}
    for name, (path, truth) in sources.items():
        results[name] = {}
        for order in ("first", "largest"):
            for samples in (0, 1024, 4096):
                try:
                    results[name][order+str(samples)] = run(path, truth, samples, order)
                except ValueError as error:
                    if "above size 22" not in str(error):
                        raise
                    results[name][order+str(samples)] = {"error":str(error)}
    html = (DATA.parent/"template.html").read_text(encoding="utf8")
    Path(output).write_text(html.replace("RESULTS_HERE", json.dumps(results).replace("<", r"\u003c")), encoding="utf8")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("graph", nargs="?")
    p.add_argument("--labels")
    p.add_argument("--output", default="COIN.html")
    args = p.parse_args()
    build(args.output, args.graph, args.labels)
