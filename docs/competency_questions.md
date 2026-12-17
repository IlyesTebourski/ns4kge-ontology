# Competency Questions

The twelve competency questions (CQs) of NS4KGE V3, grouped by use case as in the paper (Table 2).
Each CQ is a SPARQL query in the pipeline repository: `queries/cq01.rq` … `queries/cq12.rq`
([ns4kge-extraction-pipeline](https://github.com/IlyesTebourski/ns4kge-extraction-pipeline)),
run with `uv run nofacts-query --data ../ns4kge-kg/kg/ns4kge_kg_v3.ttl`.

## UC1 — Experimental coverage

*Which components and datasets recur in the literature, and which are evaluated together.*

- **CQ1:** Which datasets are most often used to evaluate NS methods?
- **CQ2:** Which KGE models are most often combined with each NS method?
- **CQ3:** Which evaluation metrics are reported, and in how many articles?
- **CQ4:** Which KGE models and NS methods are evaluated in the same articles?
- **CQ5:** Which configurations are the most frequent for link prediction?

## UC2 — Evaluation gaps

*Which components are evaluated on few or unsound benchmarks.*

- **CQ6:** Which NS methods have been evaluated on a given dataset?
- **CQ7:** Which NS methods proposed in the corpus have been evaluated on the fewest datasets and KGE models?
- **CQ8:** Which methods and models proposed in the corpus were evaluated only on benchmarks with known test leakage?

## UC3 — Comparability and reporting

*How completely articles report their training settings, and whether settings explain diverging scores.*

- **CQ9:** For each training parameter, in how many articles is it reported or missing?
- **CQ10:** Which articles do not report some training parameters?
- **CQ11:** Which identical configurations (task, dataset, KGE model, NS method, metric) are reported by several articles with diverging results?
- **CQ12:** For the same configuration, do articles reporting different optimizers or loss functions report different results?
