<p align="center">
  <img src="https://github.com/kubai087/kubai-icons/blob/master/site/src/app/icon.svg" width="72" height="72" alt="Kubai Icons" />
</p>

<div align="center">
  <sub>Original project owner: <a href="https://github.com/kubai087/kubai-icons">kubai087</a></sub><br>
  <sub>v1.0.0b2</sub>
</div>

<h1 align="center">Kubai Icons Python Library</h1>

<p align="center">
  Download and preview Kubai Icons as RGBA NumPy arrays in Python.
</p>

## Features

- Render icons at sizes from 16 to 2048 pixels
- Use line, duo-tone, or Kubai's dynamic icon API
- Convert SVG icons to RGBA NumPy arrays
- Preview icons in a native PySide6 window
- Replace colors for line and duo-tone icons
- Add an optional badge to dynamic icons

## Requirements

- Python 3.11 or newer

## Installation

```bash
python -m pip install kubai-icons
```

## Quick Start

### Get an icon

```python
from KubaiIconsLib import Icon

icon = Icon(
    name="folder",
    size=64,
    style="line",
    color="#56989B",
)

rgba_array = icon.get_icon()
print(rgba_array.shape)
```

`get_icon()` returns a NumPy RGBA array with shape `(height, width, 4)`.

### Preview an icon

```python
from KubaiIconsLib import KubaiIcons

icon = KubaiIcons(
    name="alarm-clock",
    size=128,
    style="duo-tone",
    color="#56989B",
)

icon.preview_icon()
```

## Icon Styles

The `style` argument controls how the icon is loaded:

| Style | Source | Color behavior |
| --- | --- | --- |
| `line` | Kubai static icon CDN | Replaces `currentColor` |
| `duo-tone` (or `duotone`) | Kubai static icon CDN | Replaces the default duo-tone color |
| `dynamic` | Kubai dynamic icon API | Uses `color` and `variant` |

Any style other than `line`, `duo-tone`, or `duotone` is treated as dynamic.

```python
from KubaiIconsLib import Icon

icon = Icon(
    name="folder",
    size=128,
    style="dynamic",
    color="#56989B",
    variant="soft",
)

rgba_array = icon.get_icon()
```

## Parameters

| Parameter | Type | Default | Description |
| --- | --- | --- | --- |
| `name` | `str` | `"folder"` | Icon name from the Kubai icon catalog |
| `size` | `int` | `32` | Rendered width and height. Valid range is 16–2048; values outside this range fall back to 32 |
| `style` | `str` | `"duo-tone"` | `line`, `duo-tone`, `duotone`, or dynamic |
| `color` | `str` | `"#000000"` | Icon color with or without a leading `#` |
| `variant` | `str` | `"color"` | Dynamic API variant, such as `soft` or `color` |
| `badge` | `str \| None` | `None` | Optional badge for dynamic icons |

## Working with SVG Data

Call `fetch_icon()` to download and convert the SVG, then access `svg_data` directly:

```python
from KubaiIconsLib import Icon

icon = Icon(name="folder", style="line", color="56989B")
icon.fetch_icon()

print(icon.svg_data)
```

Repeated calls to `fetch_icon()` and `get_icon()` are cached for the same `Icon` instance.

## Development

```bash
git clone https://github.com/phucdm2012/KubaiIcons.git
cd KubaiIcons
python -m pip install -e ".[test]"
pytest
```

## Icon Catalog

<sub>Browse available names and styles in the [Kubai Icons catalog](https://icons.kubai.design/icons/).<sub>

<sub>X: [kubai087](https://x.com/Kubai087) • App Icons: [App Icons](https://t.co/oAHM9bmcVq) • Icon Pack & Skill [Icon Pack & Skill](https://t.co/oPVo0h6yeU) • Extension [Extension](https://t.co/ilQfedegp6)</sub>
</sub>
