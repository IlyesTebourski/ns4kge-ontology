# Changelog

## Unreleased (v3, 2026-12-14)

- `EvaluationSetting`, `hasEvaluationSetting` and the evaluation-setting scheme removed: inductive link prediction and inductive relation prediction are tasks, narrower (`skos:broader`) than their transductive tasks.
- Metrics: 14 metrics added (AUC-PR, precision, recall, micro/macro-F1, AP, MAP@100, NDCG@5, MQ, specificity, SEM@10, CR@1, MedR, AMR); FMRR / Filtered MRR and FMR as alternative labels of MRR and MR; new collection of lower-is-better metrics (MR, MedR, AMR).
- New NS category "Non-sampling" (training without negative sampling: 1-N scoring, NS-KGE) and new KGE family "Rule- and path-based models" (AnyBURL, Neural LP, MINERVA); both are additions of NS4KGE to the reused taxonomies.
- Shapes, example and documentation updated; SHACL conformance of the example checked.
- 2026-12-15: optional alignment module `ns4kge-mls-alignment.ttl` with ML-Schema (subclass and subproperty axioms only) and example query `examples/mls_query.rq`; consistency with the KG checked with HermiT.
