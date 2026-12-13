<p align="center">
  <img src="https://github.com/kubai087/kubai-icons/blob/master/site/src/app/icon.svg" width="72" height="72" alt="" />
</p>

<div align="center">
  <sub>Original project owner: <a href="https://github.com/kubai087/kubai-icons">kubai087</a></sub>
</div>

<h1 align="center">Kubai Icons Python Lib</h1>

## Install lib

```bash
python3 -m pip install kubai-icons
```

## How to use

Preview the icon:
```python
from KubaiIconsLib import KubaiIcon

icon = KubaiIcon(size=86, color="000000", name="folder", variant="soft")
icon.preview_icon()
```

Get the icon:
```python
import KubaiIconsLib.KubaiIcon as kbi

kbi_icon = kbi(size=24, color="56989B", name="alarm-clock", variant="color")
icon = kbi_icon.get_icon()
```

Icon compilation page: [Kubai design](https://icons.kubai.design/icons/)
