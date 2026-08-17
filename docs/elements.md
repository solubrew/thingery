# Elements

thingery ships a periodic table with full isotope data for every
element. Each element is a dataclass subclass of
[`thingery.models.Element`](api/models.md), defined in its own
module under `thingery/elements/`.

## Querying

```python
from thingery.elements import ELEMENTS

# ELEMENTS is keyed by atomic number (int), value is the element class.
hydrogen_cls = ELEMENTS[1]
hydrogen = hydrogen_cls()
print(hydrogen.name, hydrogen.symbol, hydrogen.atomic_number)
# Hydrogen H 1
```

The `__init__.py` of `thingery.elements` re-exports each element class
by name as well:

```python
from thingery.elements import Hydrogen, Carbon, Iron
print(Hydrogen().atomic_mass)  # 1.008
print(Carbon().atomic_mass)     # 12.011
print(Iron().atomic_mass)       # 55.845
```

## Isotopes

Each element module also exports its isotopes. For example:

```python
from thingery.elements.hydrogen import Hydrogen, Deuterium, Tritium
print(Deuterium().mass_number)   # 2
print(Tritium().mass_number)     # 3
```

## Common element data

Each element class returns an `Element` instance with these fields
(see [`thingery.models.Element`](api/models.md) for the full list):

- `atomic_number`
- `symbol`
- `name`
- `atomic_mass`
- `category` (nonmetal, metal, noble gas, etc.)
- `phase` at standard temperature and pressure
- `density` (g/cm³)
- `melting_point`, `boiling_point` (K)
- `electron_config`
- `electronegativity`
- `ionization_energy`
- `isotopes`
