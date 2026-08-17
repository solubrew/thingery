# Getting Started

## Install

```bash
pip install thingery
```

From source:

```bash
git clone https://github.com/solubrew/thingery.git
cd thingery
pip install -e ".[dev]"
```

Runtime dependencies: `click`, `pyyaml`. Development: `pytest`,
`pytest-cov`, `ruff`, `mkdocs`, `mkdocstrings`.

## Query an element

```python
from thingery.elements import ELEMENTS

# ELEMENTS is keyed by atomic number
hydrogen_class = ELEMENTS[1]
h = hydrogen_class()
print(h.name, h.symbol, h.atomic_number, h.atomic_mass)
# Hydrogen H 1 1.008

carbon_class = ELEMENTS[6]
c = carbon_class()
print(c.name, c.symbol, c.atomic_number, c.atomic_mass)
# Carbon C 6 12.011
```

## Use the dataclass directly

```python
from thingery.models import Element

custom = Element(
    name="Testium",
    symbol="Te",
    atomic_number=123,
    atomic_mass=123.45,
    category="synthetic",
    phase="solid",
    density=1.0,
    melting_point=300.0,
    boiling_point=400.0,
    electron_config="[Xe] 4f14 5d10 6p6 7s1",
)
```

## Use the CLI

```bash
thingery --help
thingery list-elements
thingery element hydrogen --isotopes
thingery food apple
```

## Run the tests

```bash
pip install -e ".[dev]"
pytest tests/ -v
```
