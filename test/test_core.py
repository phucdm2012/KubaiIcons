import io
from unittest.mock import patch

import numpy as np
from PIL import Image

from KubaiIconsLib.icon import Icon


class StubResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        return None


def test_fetch_icon_builds_request_and_saves_svg():
    output = io.BytesIO()
    Image.new("RGBA", (128, 128), (83, 147, 255, 255)).save(output, format="PNG")

    with (
        patch("KubaiIconsLib.icon.httpx.get", return_value=StubResponse("<svg />")) as get,
        patch(
            "KubaiIconsLib.icon.resvg_py.svg_to_bytes",
            return_value=output.getvalue(),
        ) as render,
    ):
        icon = Icon(name="folder", size=128, color="#5393FF")
        result = icon.fetch_icon()

    assert result is icon
    assert icon.svg_data == "<svg />"
    assert icon.icon.shape == (128, 128, 4)
    get.assert_called_once_with(
        url="https://icons.kubai.design/api/icon/folder.svg",
        params={
            "color": "#5393FF",
            "variant": "color",
            "size": 128,
        },
        timeout=15,
    )
    render.assert_called_once_with("<svg />", height=128, width=128)


def test_svg2png_requires_fetched_svg():
    icon = Icon()

    try:
        icon.svg2png()
    except RuntimeError as error:
        assert "fetch_icon" in str(error)
    else:
        raise AssertionError("Expected svg2png() to require fetched SVG data")


def test_svg2png_returns_rgba_array():
    output = io.BytesIO()
    Image.new("RGBA", (16, 16), (83, 147, 255, 255)).save(output, format="PNG")

    icon = Icon(size=16)
    icon.svg_data = "<svg />"

    with patch(
        "KubaiIconsLib.icon.resvg_py.svg_to_bytes",
        return_value=output.getvalue(),
    ) as render:
        result = icon.svg2png()

    assert result is icon
    assert icon.icon.shape == (16, 16, 4)
    assert icon.icon.dtype == np.uint8
    render.assert_called_once_with("<svg />", height=16, width=16)


def test_get_icon_fetches_and_returns_rgba_array():
    output = io.BytesIO()
    Image.new("RGBA", (16, 16), (83, 147, 255, 255)).save(output, format="PNG")
    icon = Icon(size=16)

    with (
        patch(
            "KubaiIconsLib.icon.httpx.get",
            return_value=StubResponse("<svg />"),
        ),
        patch(
            "KubaiIconsLib.icon.resvg_py.svg_to_bytes",
            return_value=output.getvalue(),
        ),
    ):
        result = icon.get_icon()

    assert result is icon.icon
    assert result.shape == (16, 16, 4)
    assert result.dtype == np.uint8
