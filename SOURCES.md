# Source Register

**Review date:** 13 December 2026

This repository uses official Splunk documentation as the authority for syntax, function behavior, product support, and version compatibility. Community and independent sources are included as secondary explanations and practical examples.

## Official Splunk Documentation

### Search Processing Language (SPL)

- [Search Reference](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference)
- [Search Manual](https://docs.splunk.com/Documentation/Splunk/latest/Search)
- [SPL2 Search Reference](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference/SPL2SearchRef)
- [SPL2 to SPL Cheat Sheet](https://docs.splunk.com/Documentation/Splunk/latest/Search/SPL2toSPLCheatSheet)

### Eval Functions

- [Eval Functions](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference/EvalFunctions)
- [Multivalue Eval Functions](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference/MultivalueEvalFunctions)
- [Statistical Aggregation Functions](https://docs.splunk.com/Documentation/Splunk/latest/SearchReference/StatisticalAggregationFunctions)

### Data Ingestion & Parsing

- [Getting Data In](https://docs.splunk.com/Documentation/Splunk/latest/Data)
- [props.conf](https://docs.splunk.com/Documentation/Splunk/latest/Admin/Propsconf)
- [transforms.conf](https://docs.splunk.com/Documentation/Splunk/latest/Admin/Transformsconf)
- [inputs.conf](https://docs.splunk.com/Documentation/Splunk/latest/Admin/Inputsconf)

### Edge/Ingest Processor

- [Edge Processor Documentation](https://docs.splunk.com/Documentation/Splunk/latest/Data/Useedgeprocessorsforsplunkcloudplatform)
- [Ingest Processor Documentation](https://docs.splunk.com/Documentation/Splunk/latest/Data/Useingestprocessortotransferdata)
- [SPL2 Pipeline Commands](https://docs.splunk.com/Documentation/Splunk/latest/Data/SPL2pipelinecommands)

### Dashboards & Visualization

- [Dashboard Overview](https://docs.splunk.com/Documentation/Splunk/latest/Viz/Overview)
- [Visualization Reference](https://docs.splunk.com/Documentation/Splunk/latest/Viz/Visualizationreference)

### MITRE ATT&CK

- [MITRE ATT&CK Enterprise Matrix](https://attack.mitre.org/matrices/enterprise/)
- [MITRE ATT&CK for Cloud](https://attack.mitre.org/matrices/enterprise/cloud/)

## Splunk Community & GitHub

- [Splunk Security Content (ESCU)](https://github.com/splunk/security_content)
- [Splunk SDK for Python](https://github.com/splunk/splunk-sdk-python)
- [Splunk Community](https://community.splunk.com/)
- [Splunk Answers](https://answers.splunk.com/)

## Evidence Standard

Every substantial example in this guide includes:

- Product & Version (Splunk Enterprise 9.x / Cloud, Edge Processor, Ingest Processor)
- Syntax Family (Classic SPL or SPL2, explicitly stated)
- SPL2 Compatibility Profile (`splunkd`, `edgeProcessor`, `ingestProcessor`, `federatedSearch`)
- Input Example (small synthetic event showing relevant fields)
- Exact Query/Pipeline (copy-pasteable SPL/SPL2)
- Expected Output (table or description of result)
- Why This Command (explanation of classification & intent)
- Execution/Performance Note (where it runs, memory impact, boundary crossing)
- Official Splunk Reference (link to current docs)

**Official documentation is the authority.** Community examples are useful for learning patterns but must not override current product documentation.