# thingery CLI

## Purpose

Command-line interface for **thingery** — a comprehensive library of
physical and chemical reference data: the periodic table of elements
(with all isotopes), material properties, food nutrition data, common
measurement scales, and standardised protocols.

## Usage

```bash
# Show help
thingery --help
thingery <command> --help

# Periodic table data
thingery list-elements          # all elements, sorted by atomic number
thingery element hydrogen       # details for a single element
thingery element iron --isotopes

# Materials
thingery list-materials
thingery material steel

# Food nutrition
thingery list-foods
thingery food apple

# Measurement scales
thingery list-scales
thingery scale temperature

# Institutional / institutional reference data
thingery institutions

# Protocols (standard procedures)
thingery list-protocols
thingery protocol <name>
```

## Arguments

| Argument        | Type    | Required | Default | Description                                                  |
|-----------------|---------|----------|---------|--------------------------------------------------------------|
| `name`          | string  | varies   | —       | Element / material / food / protocol name (singular forms)   |
| `--isotopes`    | flag    | no       | off     | Include isotope data when querying an element                |
| `--format`      | choice  | no       | `table` | Output format: `table`, `json`, `yaml`, `csv`               |
| `--limit`       | int     | no       | `0`     | Maximum number of rows to return (0 = no limit)              |
| `--filter`      | string  | no       | —       | Substring filter applied to names                            |
| `--unit-system` | choice  | no       | `si`    | Unit system for displayed values: `si` or `imperial`         |

## Global Options

| Option      | Description                                            |
|-------------|--------------------------------------------------------|
| `--version` | Show thingery version and exit                         |
| `--help`    | Show help message for a command (use with `<command>`)  |
| `--quiet`   | Suppress informational output (errors still shown)     |
| `--verbose` | Enable verbose logging (debug-level diagnostics)        |

## Commands

### `thingery list-elements`

List every element in the periodic table. Output is sorted by atomic
number.

```bash
thingery list-elements
thingery list-elements --format json
thingery list-elements --filter "trans"
```

| Option    | Description                                       |
|-----------|---------------------------------------------------|
| `--format`| Output format (`table`, `json`, `yaml`, `csv`)    |
| `--filter`| Substring filter applied to element names         |
| `--limit` | Maximum number of rows (0 = unlimited)            |

### `thingery element <name>`

Show full details for a single element.

```bash
thingery element hydrogen
thingery element iron --isotopes
```

| Option       | Description                                       |
|--------------|---------------------------------------------------|
| `--isotopes` | Include all known isotopes with mass and stability |
| `--format`   | Output format                                     |

### `thingery list-materials`

List every material in the database.

```bash
thingery list-materials --filter alloy
```

### `thingery material <name>`

Show properties of a single material.

```bash
thingery material steel --unit-system imperial
```

### `thingery list-foods`

List food nutrition entries.

```bash
thingery list-foods --format csv
```

### `thingery food <name>`

Show nutrition profile for a single food.

```bash
thingery food apple
```

### `thingery list-scales`

List measurement scales (temperature, pressure, distance, etc.).

### `thingery scale <name>`

Show conversion formulas and units for a single scale.

### `thingery institutions`

List institutional reference data.

### `thingery list-protocols`

List standardised protocols.

### `thingery protocol <name>`

Show steps and prerequisites for a single protocol.

## Examples

```bash
# Quick lookup of an element
thingery element carbon

# JSON export of every element
thingery list-elements --format json > elements.json

# Find a material by partial name
thingery list-materials --filter "stain"

# Nutrition data for a food in imperial units
thingery food beef --unit-system imperial
```

## Exit codes

| Code | Meaning                                           |
|------|---------------------------------------------------|
| 0    | Success                                           |
| 1    | Invalid arguments or unknown subcommand           |
| 2    | Resource not found (e.g. unknown element name)    |
| 3    | I/O error (network, filesystem, malformed input)  |
