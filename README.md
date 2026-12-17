# NS4KGE Ontology

Modular ontology describing the experimental configurations reported in scientific articles,
instantiated for negative sampling (NS) in knowledge graph embeddings (KGE).

Version **3.0.0** (ESWC 2027). DOI: [10.5281/zenodo.25319185](https://doi.org/10.5281/zenodo.25319185). License: CC BY 4.0.
The V2 release used by the ISWC 2026 poster is tag `v1.0.1` (DOI [10.5281/zenodo.20160705](https://doi.org/10.5281/zenodo.20160705)).

## Contents
- `ontology/ns4kge-core.ttl` — domain-independent core (articles, configurations, components, training settings, PROV-O provenance).
- `ontology/ns4kge-kge.ttl` — KGE module (KGE models, NS methods, families, KG benchmarks).
- `ontology/ns4kge-kge-vocab.ttl` — SKOS vocabularies of the KGE module (tasks, metrics, NS categories, KGE families) and reference benchmarks. Its `skos:altLabel`s are the normalisation table of the pipeline.
- `ontology/ns4kge-gnn.ttl` — GNN module (GNN models, pooling methods, number of layers, hidden dimension, dropout); shows the extension mechanism on a second domain. Not used in the released KG; used by the GNN study of the KG repository (`gnn/`, ten graph classification articles).
- `ontology/ns4kge-mls-alignment.ttl` — optional alignment with [ML-Schema](https://ml-schema.github.io/documentation/ML%20Schema.html): datasets, metrics, optimizers, KGE models, NS methods and configurations are subclasses of `mls:Dataset`, `mls:EvaluationMeasure`, `mls:Algorithm` and `mls:ModelEvaluation`; `hasMetric` and `result` are subproperties of `mls:specifiedBy` and `mls:hasValue`. Tasks, training settings and runs are not aligned (reasons in the file). Consistency of the modules, the alignment, ML-Schema and the KG checked with HermiT; `examples/mls_query.rq` queries the KG with ML-Schema terms.
- `shapes/ns4kge-core-shapes.ttl`, `shapes/ns4kge-kge-shapes.ttl`, `shapes/ns4kge-gnn-shapes.ttl` — SHACL constraints (hand-written).
- `examples/minimal_instance.ttl` — synthetic instance with provenance; not derived from any paper.
- `scripts/check.py` — parses all modules and SHACL-validates instance files (`--gnn` for GNN data, with the core and GNN shapes).
- `docs/widoco/` — HTML documentation of each module generated with WIDOCO 1.4.26 (classes, properties,
  WebVOWL diagram, serialisations); entry page `docs/widoco/index.html`.
- `docs/ontology_design.md` — design rationale and V2 → V3 changes.
- `docs/competency_questions.md`, `docs/methodology.md`.

## Modules and identifiers

| Module | Ontology IRI | Namespace | Prefix |
|---|---|---|---|
| core | `https://w3id.org/ns4kge/core` | `https://w3id.org/ns4kge/core#` | `ns4kge` |
| kge | `https://w3id.org/ns4kge/kge` | `https://w3id.org/ns4kge/kge#` | `ns4kge-kge` |
| kge-vocab | `https://w3id.org/ns4kge/kge-vocab` | concepts under `https://w3id.org/ns4kge/id/` | — |
| gnn | `https://w3id.org/ns4kge/gnn` | `https://w3id.org/ns4kge/gnn#` | `ns4kge-gnn` |
| mls-alignment (optional) | `https://w3id.org/ns4kge/mls-alignment` | — | — |

Version IRIs: `<module IRI>/3.0.0`. KG instances and SKOS concepts: `https://w3id.org/ns4kge/id/<kind>/<slug>`.

## Model in short
- `Article` → `Configuration` (one reported result: components + `Dataset` + `Task` + `Metric` + `result`), W3C n-ary relation pattern.
- `Component` is the extension point: `ns4kge-kge:KGEModel`, `ns4kge-kge:NSMethod` are subclasses, `hasKGEModel`/`hasNSMethod` are sub-properties of `hasComponent`.
- `ReportedTrainingSettings` stores parameters as reported in the article (all sub-properties of `trainingParameter`).
- Flat SKOS classifications: `NSCategory`, `KGEFamily`; `isVariantOf` between components of the same type.
- Provenance: `ExtractionRun`, `LLMAgent`, `ParsedDocument`, `ValidationActivity` (PROV-O).
- Reused vocabularies: BIBO, Dublin Core, DCAT, VoID, SKOS, PROV-O, VANN.

**Extension mechanism.** A domain module only subclasses `Component`, `ComponentFamily`,
`Dataset` and sub-properties `hasComponent`, `proposesComponent`, `mentionsComponent`,
`trainingParameter`. It never changes a core class.

See [`docs/ontology_design.md`](docs/ontology_design.md) for the rationale.

## Check

```bash
python scripts/check.py                              # modules + example
python scripts/check.py ../ns4kge-kg/kg/ns4kge_kg_v3.ttl   # the released KG
```

Runs without inference by default: the KG must materialise super-properties (`hasComponent` next to `hasKGEModel`), so a pipeline that forgets them fails. `--rdfs` adds a lenient run with RDFS inference. Requires `rdflib` and `pyshacl`.

## Changelog
- **3.0.0 (V3, ESWC 2027)** — modular core/kge/gnn, SKOS classifications, PROV-O provenance, training settings at article level, `Experimentation` and `EvaluationDimension` removed. Details: [`docs/ontology_design.md` §9](docs/ontology_design.md).
- **1.0.1 (V2, ISWC 2026 poster)** — single ontology `https://w3id.org/ns4kge/ontology`, DOI 10.5281/zenodo.20160705.
- **1.0.0 (V1)** — DOI 10.5281/zenodo.20058306.

## Maintenance
Maintained by Ilyes Tebourski (LISN, Université Paris-Saclay) during the PhD (until at least 2028).
Breaking changes get a new version IRI and release tag; term IRIs of a released version stay stable.

## Limitations
- Describes *reported* configurations, not the internal semantics of methods, and contains no negative triples.
- Training settings are not linked to individual configurations (articles rarely make that link explicit).
- The GNN module is tested on ten articles only and is not part of the released KG.

## Comparison

Same table as in the paper. ✓ supported · △ partial · ✗ no · N/A not applicable (schema only).
*PwC*: Papers with Code; *Bib.*: Semantic Scholar, OpenAlex, DBLP.

| | ORKG | CS-KG | PwC | Bib. | ML-Schema | NS4KGE |
|---|:--:|:--:|:--:|:--:|:--:|:--:|
| Bibliographic metadata | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ |
| Structured experimental information | ✓ | △ | ✓ | ✗ | N/A | ✓ |
| Automated population | △ | ✓ | △ | ✓ | N/A | ✓ |
| Configuration-level results | △ | ✗ | ✓ | ✗ | ✓ | ✓ |
| Cross-paper comparison | ✓ | △ | ✓ | ✗ | N/A | ✓ |
| Separate model and NS method | △ | ✗ | ✗ | ✗ | ✗ | ✓ |
| Training settings | △ | ✗ | ✗ | ✗ | ✓ | ✓ |

## License
Ontology files, documentation, and examples are licensed under CC BY 4.0.
