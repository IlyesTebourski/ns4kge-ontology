"""Parse every ontology module, then SHACL-validate instance files.

Usage: python scripts/check.py [--rdfs] [--gnn] [data.ttl ...]
       (default data: examples/minimal_instance.ttl)

Default mode runs WITHOUT inference: the released KG must materialise
super-properties (ns4kge:hasComponent next to ns4kge-kge:hasKGEModel...) so that
generic queries work without a reasoner, and this mode catches a pipeline that
forgets them. The TBox modules are added to the data graph so that sh:class and
sh:targetClass still follow rdfs:subClassOf, as the SHACL spec allows.
--rdfs additionally runs with RDFS inference (lenient mode).
--gnn validates GNN data (e.g. the GNN study of the KG repository) with the GNN module and shapes.
"""

import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent
MODULES = ["ns4kge-core.ttl", "ns4kge-kge.ttl", "ns4kge-kge-vocab.ttl", "ns4kge-gnn.ttl", "ns4kge-mls-alignment.ttl"]
DATA_MODULES = MODULES[:3]  # gnn is illustrative, not part of the KG
SHAPES = ["ns4kge-core-shapes.ttl", "ns4kge-kge-shapes.ttl"]
GNN_SHAPES = ["ns4kge-core-shapes.ttl", "ns4kge-gnn-shapes.ttl"]


def run(data: Graph, shapes: Graph, inference: str) -> bool:
    conforms, _, text = validate(data, shacl_graph=shapes, inference=inference,
                                 advanced=True, allow_warnings=True)
    print(f"SHACL conforms (inference={inference}):", conforms)
    if not conforms:
        print(text)
    return conforms


def main() -> int:
    args = sys.argv[1:]
    lenient = "--rdfs" in args
    gnn = "--gnn" in args
    data_files = [a for a in args if a not in ("--rdfs", "--gnn")] or [str(ROOT / "examples" / "minimal_instance.ttl")]

    for m in MODULES:
        print(f"{m}: {len(Graph().parse(ROOT / 'ontology' / m))} triples")
    shapes = Graph()
    for s in GNN_SHAPES if gnn else SHAPES:
        shapes.parse(ROOT / "shapes" / s)

    data = Graph()
    for f in data_files:
        data.parse(f)
    for m in DATA_MODULES + (["ns4kge-gnn.ttl"] if gnn else []):
        data.parse(ROOT / "ontology" / m)

    ok = run(data, shapes, "none")
    if lenient:
        ok = run(data, shapes, "rdfs") and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
