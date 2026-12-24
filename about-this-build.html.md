# About this build

This documentation was built on **2026-12-24 09:39 UTC** from commit f583652 on branch master, for **pchealthstream2py 0.1.7** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.7) is behind the latest release on PyPI (0.1.8): `pip install pchealthstream2py` gives newer code than these docs describe.

## Source

|                     |                                             |
|---------------------|---------------------------------------------|
| Commit              | f583652e0964b494bb9a55e742585f460590e2ad    |
| Branch              | master                                      |
| Tags at this commit | none                                        |
| Working tree        | clean                                       |
| Remote              | https://github.com/i2mint/pchealthstream2py |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/pchealthstream2py                                                      |
| Run          | 51557298222                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | f583652e0964b494bb9a55e742585f460590e2ad (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #3752a0                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.8, newer than the documented version (0.1.7).

## Reproduce

```bash
git clone https://github.com/i2mint/pchealthstream2py && cd pchealthstream2py
git checkout f583652e0964b494bb9a55e742585f460590e2ad
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
