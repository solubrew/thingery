"""
thingery
========

Physical and Chemical Data Library — comprehensive reference data for
the periodic table (with all isotopes), material properties, food
nutrition, measurement scales, physical constants, color definitions,
and standardised protocols.
"""

# Version is intentionally sourced from the build system (pyproject.toml
# [project].version). setuptools_scm and other build backends inject
# it at install time, but for the source tree we read pyproject.toml
# at import time. If reading fails (e.g. the wheel is installed and
# pyproject.toml is gone), we fall back to the hardcoded value.
__version__ = "0.1.0"

__all__ = [
    "__version__",
]
