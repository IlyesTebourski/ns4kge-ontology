# NS4KGE Ontology V3 — Design Rationale

Why each concept of NS4KGE V3 exists, and what changed since V2 (v1.0.x, ISWC 2026 poster).

## 1. Principles

- **Use-driven.** Every concept answers a competency question ([`competency_questions.md`](competency_questions.md)).
- **Extractability.** Only concepts that the pipeline can populate reliably at corpus scale are modelled.
- **Reporting practice, not algorithm semantics.** The ontology describes what articles *report*
  (configurations, settings), not how methods work internally. It does not contain negative triples.

## 2. Modules

| Module | IRI | Prefix | Role |
|---|---|---|---|
| core | `https://w3id.org/ns4kge/core` | `ns4kge` | Domain-independent: articles, configurations, components, datasets, training settings, provenance |
| kge | `https://w3id.org/ns4kge/kge` | `ns4kge-kge` | KGE models, NS methods, KGE families, NS categories, KG benchmarks |
| kge-vocab | `https://w3id.org/ns4kge/kge-vocab` | — | SKOS concepts (tasks, metrics, categories, families) and reference benchmarks |
| gnn | `https://w3id.org/ns4kge/gnn` | `ns4kge-gnn` | **Illustrative**, not populated: shows that a second domain plugs into the core |

**Extension mechanism.** A module only specialises the extension points of the core:
classes `Component`, `ComponentFamily`, `Dataset` (subclasses) and properties
`hasComponent`, `proposesComponent`, `mentionsComponent`, `trainingParameter`
(sub-properties). It never modifies a core class. The GNN module shows this on a second
domain. This shows the extensibility of the *schema*, not the transferability of the pipeline.

## 3. Core concepts

**Configuration** is the central concept: one reported result (one row of a results table).
It follows the W3C *n-ary relation* pattern: 1..n typed components + dataset + task + metric
+ evaluation setting + result. The role of a component is given by its class (a KGE model,
an NS method); this is sufficient as long as an element does not play two roles in the same
configuration, which holds for KGE.

**Article → Configuration** directly. The V2 `Experimentation` node was removed: it added a
hop without information, and the pipeline cannot group configurations into experiments.

**ReportedTrainingSettings** replaces V2 `TrainingProtocol`. Articles rarely say which
learning rate applies to which result, so parameters are stored *as reported* at the article
level, possibly several values per parameter, one settings node per extraction run (plus an
optional aggregated node, `prov:wasDerivedFrom`). Every parameter is a sub-property of the hook
`trainingParameter`, so `?s ns4kge:trainingParameter ?v` retrieves all extracted parameters.

**Proposed / mentioned / evaluated.** `proposesComponent` (contribution), `mentionsComponent`
(cited, compared) and, inferred by the property chain `hasConfiguration ∘ hasComponent`,
`evaluatesComponent` (actually appears in a configuration).

**isVariantOf** links a variant or ablation to its main component (same type, checked by SHACL).

Inductive evaluation is a task, not a separate dimension: `Inductive Link Prediction` and
`Inductive Relation Prediction` are narrower than their transductive task (`skos:broader`), so
their scores are never compared with transductive ones and both remain reachable from the
general task. A separate `EvaluationSetting` was dropped: it only ever applied to these two tasks.

## 4. Classifications in SKOS

V2 modelled NS categories and subcategories as classes, which reviewers questioned
("why not subClassOf?"). In V3, `NSCategory` and `KGEFamily` are flat SKOS concept schemes,
the W3C standard for classifications. Task, Metric, Optimizer and LossFunction
are also `skos:Concept` subclasses: distinct OWL ranges plus controlled
vocabularies (`prefLabel`, `altLabel`). The `altLabel`s of `ns4kge-kge-vocab.ttl` are the
published normalisation table used by the pipeline.

## 5. Datasets

`ns4kge:Dataset ⊑ dcat:Dataset`; `ns4kge-kge:KGDataset ⊑ ns4kge:Dataset, void:Dataset`
(VoID only applies to RDF-like graphs, not to e.g. Cora or OGB). Derived benchmarks use
`prov:wasDerivedFrom` (FB15k-237 → FB15k, WN18RR → WN18) instead of V2 `void:subset`: a
filtered benchmark is not a strict subset.

## 6. Bibliographic metadata

Minimal: `dcterms:title`, `dcterms:issued` (xsd:gYear), `bibo:doi`, `rdfs:seeAlso` to OpenAlex
(not `owl:sameAs`: identity is not guaranteed) and `codeRepository` (official code only).
Authors, venues and citations stay in OpenAlex / DBLP, reachable through the DOI. A frozen
release still answers all the queries of the paper on its own.

## 7. Provenance (PROV-O)

- `ExtractionRun ⊑ prov:Activity`: one per article × input stream (body / tables) × LLM.
  Carries the call parameters: `promptVersion`, `pipelineVersion` (commit hash),
  `temperature`, `maxTokens`, `prov:startedAtTime`.
- `LLMAgent ⊑ prov:SoftwareAgent`: carries only the exact `modelId`.
- `ParsedDocument ⊑ prov:Entity`: the parsed Markdown (`parser`), `prov:wasDerivedFrom` the article.
- Raw configurations and training settings are `prov:wasGeneratedBy` a run.
- `ValidationActivity`: a corrected configuration is generated by it and points to its raw
  version with `prov:wasRevisionOf`; raw versions live in a separate raw graph. Removed false
  positives get `prov:wasInvalidatedBy` in the raw graph. Deterministic normalisation is not a revision.

## 8. Constraints

Completeness and integrity constraints are in SHACL only (`shapes/`), not duplicated as OWL
cardinalities. The KG materialises super-properties (`hasComponent` next to `hasKGEModel`),
so the shapes and generic queries work without a reasoner. KGE: at most one KGE model and
at most one NS method per configuration, both optional. Results of bounded metrics (members of the SKOS collection `id/collection/bounded-metric`) must lie in [0,1]; the pipeline reads the same collection to convert percentages.

## 9. Changes from V2

| V2 (v1.0.x) | V3 (3.0.0) |
|---|---|
| One file, namespace `…/ontology#` | Modules core / kge / gnn, namespaces `…/core#`, `…/kge#`, `…/gnn#` |
| `KGEModel`, `NSMethod` standalone | Subclasses of `Component`; `hasKGEModel ⊑ hasComponent` |
| `Experimentation` | Removed; `Article → Configuration` |
| `TrainingProtocol` (learningRate, nsRatio) | `ReportedTrainingSettings` + epochs, batchSize, hardware (core), embeddingDimension (kge) |
| `Category` / `Subcategory` classes | `NSCategory`, `KGEFamily` flat SKOS schemes |
| `EvaluationDimension` + 5 subclasses | Removed (never populated) |
| `ns4kge:title`, `ns4kge:date` | `dcterms:title`, `dcterms:issued` |
| `Dataset ⊑ void:Dataset`, `void:subset` | `Dataset ⊑ dcat:Dataset`, `KGDataset ⊑ void:Dataset`, `prov:wasDerivedFrom` |
| Inverse properties, `hasArticleConfiguration` | Dropped (use SPARQL `^`); chains `usesDataset`, `evaluatesComponent` |
| No provenance | PROV-O runs and validation revisions |
| — | `isVariantOf`, `codeRepository`, `sourceTable`; inductive tasks |
