import io
from typing import Optional
from functools import cache

import httpx
import numpy as np
import resvg_py
from PIL import Image


MIN_ICON_SIZE = 16
MAX_ICON_SIZE = 2048
STATIC_ICON_URL = "https://cdn.jsdelivr.net/npm/kubai-icons-static@0"


class Icon:
    def __init__(
        self,
        size: int = 32,
        style: str = "duo-tone",
        badge: Optional[str] = None,
        name: str = "folder",
        color: str = "#000000",
        variant: str = "color",
    ):
        self.name = name
        self.size = size
        self.style = style
        self.color = color
        self.badge = badge
        self.variant = variant
        self.svg_data: Optional[str] = None
        self.icon: Optional[np.ndarray] = None

        self._init_icon_url()

    def _init_icon_url(self):
        style = self.style.lower().replace("_", "-")
        rendered_size = self.size if MIN_ICON_SIZE <= self.size <= MAX_ICON_SIZE else 32

        if style in {"duo-tone", "duotone"}:
            self.__icon_url = f"{STATIC_ICON_URL}/svg-duotone/{self.name}.svg"
            self.__icon_params = {"size": rendered_size}
        elif style == "line":
            self.__icon_url = f"{STATIC_ICON_URL}/svg-line/{self.name}.svg"
            self.__icon_params = {"size": rendered_size}
        else:
            self.__icon_url = f"https://icons.kubai.design/api/icon/{self.name}.svg"
            self.__icon_params = {
                "color": self.color,
                "variant": self.variant,
                "size": rendered_size,
            }
            if self.badge is not None:
                self.__icon_params["badge"] = self.badge

    @cache
    def fetch_icon(self) -> "Icon":
        response = httpx.get(
            url=self.__icon_url,
            params=self.__icon_params,
            timeout=15,
        )
        response.raise_for_status()
        self.svg_data = response.text
        if self.style.lower().replace("_", "-") == "line":
            self.svg_data = self.svg_data.replace(
                "currentColor",
                self._normalized_color(),
            )
        elif self.style.lower().replace("_", "-") in {"duo-tone", "duotone"}:
            self.svg_data = self.svg_data.replace(
                "#5A76F2",
                self._normalized_color(),
            )
        return self.svg2png()

    def _normalized_color(self) -> str:
        color = self.color.strip()
        return color if color.startswith("#") else f"#{color}"

    @cache
    def get_icon(self) -> np.ndarray:
        if self.icon is None:
            self.fetch_icon()
        if self.icon is None:
            raise RuntimeError("Icon data could not be loaded.")
        return self.icon

    @cache
    def svg2png(self) -> "Icon":
        if self.svg_data is None:
            raise RuntimeError("Icon data is not loaded. Call fetch_icon() first.")

        rendered_size = self.__icon_params["size"]
        png_data = resvg_py.svg_to_bytes(
            self.svg_data,
            height=rendered_size,
            width=rendered_size,
        )
        icon = Image.open(io.BytesIO(png_data)).convert("RGBA")
        self.icon = np.array(icon, dtype=np.uint8)
        return self
