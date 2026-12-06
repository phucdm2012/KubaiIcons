try:
    from .icon import Icon
    from .preview import show_icon_preview
except ImportError:
    from KubaiIconsLib.icon import Icon
    from KubaiIconsLib.preview import show_icon_preview


class KubaiIcons(Icon):
    def __init__(
        self,
        size: int = 32,
        badge: str | None = None,
        name: str = "folder",
        color: str = "#000000",
        variant: str = "color",
    ):
        super().__init__(size, badge, name, color, variant)

    def preview_icon(self):
        self._preview_app, self._preview_window = show_icon_preview(self.get_icon())
        return self._preview_window


if __name__ == "__main__":
    KubaiIcons(32).preview_icon()
