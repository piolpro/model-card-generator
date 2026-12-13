# model-card-generator

Generate evidence-linked model cards and benchmark comparison tables from local evaluation JSON results.

![CI](https://github.com/piolpro/model-card-generator/actions/workflows/ci.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

`model-card-generator` turns benchmark output into concise model cards with explicit evidence, limitations and comparison tables. It is designed for local model workflows where claims should trace back to measured JSON files rather than memory.

## Features

- Model-card Markdown generation
- Benchmark comparison tables
- Evidence file references
- Limitations and intended-use sections
- Works with local-model-bench or compatible JSON

## Install

```bash
pip install .
```

For development, clone the repository and run it directly:

```bash
python -m pip install -e .
```

## Quick start

```bash
model-card-generator build examples/benchmark.json --model "My local model" --output MODEL_CARD.md
```

## Test

```bash
python -m unittest discover -s tests -v
```

The core library uses only the Python standard library unless explicitly documented otherwise.

## License

MIT. See [LICENSE](LICENSE).
