# Contributing to Splunk SPL + SPL2 Guide

This is a living reference. Contributions are welcome for:

- New detection patterns with working examples
- Corrections to SPL syntax or command classifications
- Additional MITRE ATT&CK technique mappings
- Improved explanations or clearer examples
- Cross-platform translations (YARA-L / CQL → SPL)

## Contribution requirements

1. Provide a reproducible example (tested against Splunk where possible)
2. Identify the product and version (Splunk Enterprise 9.x / Cloud, Edge Processor, Ingest Processor)
3. Show expected output or behavior
4. Cite the official Splunk documentation supporting the claim

## Official documentation is the authority

Community examples are useful for learning patterns but must not override current product documentation. Every substantial example should include:

- Product and version (Splunk Enterprise 9.x / Cloud, Edge Processor, Ingest Processor)
- Syntax family (Classic SPL or SPL2, explicitly stated)
- Input example (small synthetic event showing relevant fields)
- Exact SPL query/pipeline (copy-pasteable)
- Expected result
- Why each command is used (classification & intent)
- Execution/performance note (where it runs, memory impact, boundary crossing)
- Official Splunk documentation reference

## How to contribute

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/your-feature`)
3. Make your changes
4. Test your examples against Splunk
5. Commit your changes (`git commit -m "Add: ..."`)
6. Push to the branch (`git push origin feature/your-feature`)
7. Open a pull request

## Code of conduct

Please be respectful and constructive in all discussions. This is a community learning project.