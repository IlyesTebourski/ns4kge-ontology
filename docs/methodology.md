# NS4KGE — Construction Methodology (V3)

How the NS4KGE V3 resource was built: ontology and extraction refined jointly on development
articles, then a population pipeline with two validations. Details and measures are in the
paper (ESWC 2027 Resources Track) and in the pipeline and KG repositories.

## 1. Joint refinement of schema and extraction

The ontology and the pipeline are not built one after the other:

1. **Competency questions** ([`competency_questions.md`](competency_questions.md)) define what the
   ontology must answer.
2. The pipeline tries to populate each concept on **ten development articles**.
3. A concept is kept only if it is extracted reliably, with values that match these articles;
   otherwise its modelling or the prompts are revised, or the concept is dropped.
4. Steps 2–3 repeat until the extraction is stable; the prompts are then frozen and applied to the
   whole corpus.

For instance, earlier versions linked training settings to each configuration and described
model-specific parameters; these extractions often did not match the articles, and both were
dropped. Training settings are now attached to the article.

## 2. Population pipeline

### 2.1 Parsing and input streams
Articles are converted from PDF to Markdown, with tables in HTML, by LlamaParse (cost-effective
mode), chosen after comparing five parsers on the result values of five articles. Code then splits
each article into two inputs: a **table stream** (result tables only; transcriptions of figures and
tables of dataset statistics, ablations, sensitivity analyses, running times or hyperparameters are
removed) and a **body stream** (text without tables and references, followed by the hyperparameter
tables). Bibliographic metadata come from the corpus table, never from the LLM.

### 2.2 Extraction
Two versioned prompts (v3.1, in the pipeline repository):

- the **body prompt** extracts the NS methods and KGE models that the article proposes or mentions,
  its training settings and its code repository;
- the **tables prompt** extracts configurations: components, task, dataset, metric, score and
  source table. For each (task, dataset, metric) it keeps the three best scores; then each model or
  method with no score kept anywhere in the article receives its single best-ranked score.

Each article is processed by three LLMs: Claude Opus 5.5 (Anthropic API), DeepSeek V4 Pro and
Gemma 4 31B (OpenRouter, temperature 0, seed 0), all with low reasoning effort. Every call is logged
with the returned model identifier, the serving endpoint, the prompt hash, tokens and duration.

### 2.3 Normalization
Alias tables (the `skos:altLabel`s of `ns4kge-kge-vocab.ttl` and `normalization/aliases.json` in the
pipeline) map names of datasets, components, metrics, optimizers, loss functions and hardware to
canonical identifiers, and each component to its NS category or KGE family. Names outside the scope
of the ontology (ablation rows, "Our Methods"...) are rejected. Instances get IRIs
`https://w3id.org/ns4kge/id/<kind>/<slug>`; a configuration IRI is derived from its content, so the
same configuration extracted by several runs is one node.

### 2.4 Validation and fusion
- **Text check** (deterministic): each extracted name is searched in the input the model read; a
  name found nowhere, rejected by the normalization, or given the wrong type is an error.
- **LLM judge**: a model of another provider (GPT-6.2 Sol) checks each configuration of the union
  of the three runs against the result tables, with one false configuration (canary) per article
  to test its reliability.
- **Fusion**: the released graph is the union of the three runs, keeping the configurations the
  judge confirms and the body items the text check confirms; rejected configurations are removed,
  not corrected.
- **SHACL**: the graph is validated against the core and KGE shapes.

## 3. Corpus

217 articles (2011–2026) that propose or evaluate a KGE model or an NS method on benchmarks,
selected from the references of four surveys and from recent citing articles, then checked on the
full text. The selection steps, criteria and per-article decisions are in `corpus/` of the KG
repository.

## 4. Resulting resource

The V3 graph has 178,603 triples: 12,109 configurations from 209 of the 217 articles, 926 KGE
models, 377 NS methods and 136 datasets, with PROV-O provenance for every extracted item. Missing
values are left absent, so incomplete reporting remains queryable.

## 5. Reproducibility and extensibility

The pipeline, prompts, model files and alias tables are in the `ns4kge-extraction-pipeline`
repository. The raw outputs of the three runs, the judge verdicts and the text check are in the
`ns4kge-kg` repository (`runs/`); fusing them rebuilds the released graph. New articles can be added
without changing the ontology, as long as they stay within the scope of the competency questions;
another domain is added as a module, as the GNN module shows
([`ontology_design.md`](ontology_design.md)).
