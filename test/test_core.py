from unittest.mock import patch

from KubaiIconsLib import Icon


class StubResponse:
    def __init__(self, text):
        self.text = text

    def raise_for_status(self):
        return None


def test_line_style_fetches_line_static_svg():
    icon = Icon(size=32, style="line", name="folder", color="FFAE86")

    with (
        patch(
            "KubaiIconsLib.icon.httpx.get",
            return_value=StubResponse(
                '<svg><path stroke="currentColor" /></svg>'
            ),
        ) as get,
        patch.object(Icon, "svg2png", return_value=icon),
    ):
        icon.fetch_icon()

    get.assert_called_once_with(
        url="https://cdn.jsdelivr.net/npm/kubai-icons-static@0/svg-line/folder.svg",
        params={"size": 32},
        timeout=15,
    )
    assert icon.svg_data == '<svg><path stroke="#FFAE86" /></svg>'


def test_duotone_alias_fetches_duotone_static_svg():
    icon = Icon(size=32, style="duo-tone", name="folder", color="FFAE86")

    with (
        patch(
            "KubaiIconsLib.icon.httpx.get",
            return_value=StubResponse(
                '<svg><path fill="#5A76F2" /></svg>'
            ),
        ),
        patch.object(Icon, "svg2png", return_value=icon),
    ):
        icon.fetch_icon()

    assert icon.svg_data == '<svg><path fill="#FFAE86" /></svg>'
