# Splunk SPL + SPL2 — Complete Reference (v3.0)

A comprehensive, structured reference for Splunk Search Processing Language (SPL) and SPL2, designed for SOC analysts, detection engineers, and Splunk architects.

## Why This Exists

Most Splunk resources teach syntax in isolation. This reference teaches **decision-making**: when to use each command, why alternatives exist, and how they behave differently in search vs. ingestion pipelines.

## Structure

The complete reference lives in a **single unified file**: [spl.md](spl.md)

```
spl.md
├── Chapter 1 — Foundations: Events, Fields, Data Model & Search Fundamentals
├── Chapter 2 — Command Classification Taxonomy
├── Chapter 3 — SPL vs SPL2: Deep Comparison
├── Chapter 4 — Search Commands Reference (Classified) & Time-Based Analysis
├── Chapter 5 — Sequence & Correlation Analysis + SOC Detection Patterns
├── Chapter 6 — Edge/Ingest Processor Pipeline Design + Custom Commands
├── Chapter 7 — Performance, Reference & Cheat Sheets
└── Appendix A — SPL2 Edge Processor Deep Dive (official-doc-cited)

INDEX.md — Complete table of contents (links into spl.md)
labs/    — Hands-on exercises with synthetic data
```

## Key Features

| Feature | Description |
|---------|-------------|
| **Command Classification** | Every command tagged: streaming, non-streaming, distributable, centralized, generating, transforming, dataset-processing, orchestrating |
| **SPL ↔ SPL2 Mapping** | Side-by-side syntax with semantic differences explained |
| **`search` vs `where` Decision Guide** | When to use each, with performance implications |
| **Pipeline vs Search Context** | Same command, different behavior in Edge/Ingest Processor |
| **SOC Patterns** | Real detection logic: brute force, beaconing, exfiltration, lateral movement |
| **Performance Mindset** | tsidx, tstats, indexed fields, search-time vs index-time |

## Quick Navigation (all links go into [spl.md](spl.md))

- **New to Splunk?** Start with [Chapter 1](spl.md#chapter-1--foundations-events-fields-data-model--search-fundamentals) → [Chapter 3](spl.md#chapter-3--spl-vs-spl2-deep-comparison)
- **Know SPL, learning SPL2?** Jump to [Chapter 3](spl.md#chapter-3--spl-vs-spl2-deep-comparison)
- **Building detections?** See [Chapter 5](spl.md#chapter-5--sequence--correlation-analysis--soc-detection-patterns)
- **Edge/Ingest Processor?** See [Chapter 6](spl.md#chapter-6--edgeingest-processor-pipeline-design--custom-commands) and [Appendix A](spl.md#appendix-a--spl2-edge-processor-deep-dive)
- **Command lookup?** Use [Chapter 4](spl.md#chapter-4--search-commands-reference-classified--time-based-analysis) or [Chapter 7 cheat sheets](spl.md#chapter-7--performance-reference--cheat-sheets)

## Command Classification Quick Reference

```
STREAMING (distributed)
├── filter: where, search, regex, match
├── transform: eval, rex, replace, rename, fields
├── enrich: lookup
├── stats: streamstats*, accum, autoregress, delta
└── structure: mvexpand, expand, flatten

STREAMING (centralized)
├── sort, head, tail, dedup
├── streamstats (global/window=0)*, eventstats
└── stats (without BY), chart, timechart

NON-STREAMING (reporting)
├── stats, chart, timechart, top, rare
├── tstats, sichart, sirare, sitop
└── geom, geostats

GENERATING (dataset processing)
├── search, from, inputlookup, inputcsv
├── makeresults, metadata, typeahead
└── rest, savedsearch

ORCHESTRATING (pipeline control)
├── route, thru, branch
├── if, foreach, map
├── append, appendpipe, appendcols
└── join, selfjoin, lookup (subsearch)

CUSTOM COMMAND TYPES
├── Generating (no input)
├── Streaming (event → event)
├── Reporting (events → summary)
└── Distributable vs Centralized
```

* `streamstats` is distributable only when used with `window=` or `global=false`; by default it runs centralized on the search head. See section 2.14 for mode-dependent classification details.

## Prerequisites

- Basic Splunk navigation
- Understanding of events, fields, indexes
- Familiarity with regex concepts

## Evidence Standard (Required for All Examples)

Every substantial example in this reference follows this standard:

| Requirement | Description |
|-------------|-------------|
| **Product & Version** | Splunk Enterprise 9.x / Cloud, Edge Processor, Ingest Processor |
| **Syntax Family** | Classic SPL or SPL2 (explicitly stated) |
| **SPL2 Compatibility Profile** | `splunkd` (Search), `edgeProcessor`, `ingestProcessor`, `federatedSearch` |
| **Input Example** | Small synthetic event showing relevant fields |
| **Exact Query/Pipeline** | Copy-pasteable SPL/SPL2 |
| **Expected Output** | Table or description of result |
| **Why This Command** | Explanation of classification & intent |
| **Execution/Performance Note** | Where it runs, memory impact, boundary crossing |
| **Official Splunk Reference** | Link to current docs |
| **Community/Article Reference** | Only when adding practical context (not overriding docs) |

**Official documentation is the authority.** Community answers and articles are useful for learning patterns and troubleshooting, but must not override current product documentation.

## Sister Repositories

This reference is part of a three-repo detection-language series:

| Repository | Language | Platform | Best for |
|------------|----------|----------|----------|
| [ajettesla/CQL](https://github.com/ajettesla/CQL) | CrowdStrike CQL | Falcon LogScale | Tag-filter queries, threat hunting, MITRE ATT&CK patterns |
| [ajettesla/Spl](https://github.com/ajettesla/Spl) | Splunk SPL/SPL2 | Splunk Enterprise/Cloud | Command classification, SPL2 pipelines, SOC detections |
| [ajettesla/yara-l-Guide](https://github.com/ajettesla/yara-l-Guide) | YARA-L 2.0 | Google SecOps | Detection rules, match/outcome/condition sections |

See the [Common Detection Patterns](spl.md#common-detection-patterns) section in `spl.md` for side-by-side SPL / CQL / YARA-L translations of the same detection logic.

---

## Labs (Hands-On Practice)

This repository includes a synthetic dataset for hands-on validation:

```
labs/
├── data/
│   └── auth_events.csv          # Synthetic auth events (no real data)
├── 01-search-vs-where/          # Lab: when to use each
├── 02-command-execution/        # Lab: Job Inspector evidence
├── 03-statistical-commands/     # Lab: stats vs eventstats vs streamstats
└── 04-spl2-and-pipelines/       # Lab: SPL2 structured vs pipeline vs EP/IP
```

**To use labs:**
1. Import `labs/data/auth_events.csv` into a test Splunk index
2. Run examples after changing the index name
3. Compare result counts and fields
4. Inspect Job Inspector for execution placement
5. Adapt to your own lab only after validating expected output

---

## Contributing

This is a living reference. Issues and PRs welcome for:
- New SPL2 commands/features
- Corrections to command classifications
- Additional SOC patterns
- Performance benchmarks
- Lab exercises with synthetic data

**Contribution requirements:**
1. Provide a reproducible example
2. Identify the product/version/profile
3. Show expected output
4. Cite the official source supporting the claim

## License

MIT — Use freely for learning, teaching, and reference.