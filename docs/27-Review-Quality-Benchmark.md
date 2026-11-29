# Review Quality Benchmark

The benchmark evaluator measures finding quality against a small labeled set of pull-request diffs. Each case records the expected category, title, and file path for findings that should be reported.

The evaluator reports true positives, false positives, false negatives, precision, recall, and F1. Matching is exact on normalized category/title and the file path, and duplicate findings are counted once.

The current benchmark implementation is intentionally deterministic and local. Before production release, expand the labeled cases with representative secure, quality, and performance changes, and review labels with an engineering maintainer.
