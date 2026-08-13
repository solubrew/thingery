# Materials

thingery bundles a curated set of common materials with their
physical and chemical properties. Each material is defined in its
own module under `thingery/materials/`.

## Querying

```python
from thingery import materials
# materials exposes a registry similar to elements
```

See [`thingery.materials`](api/materials.md) for the API.

## Common material data

Each material exposes fields such as:

- `name`
- `category` (metal, polymer, ceramic, etc.)
- `density`
- `tensile_strength`
- `melting_point`
- `electrical_resistivity`
- `thermal_conductivity`
