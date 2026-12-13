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
        style: str = "duo-tone",
        badge: str | None = None,
        name: str = "folder",
        color: str = "#000000",
        variant: str = "color",
    ) -> None:
        super().__init__(
            size=size,
            style=style,
            badge=badge,
            name=name,
            color=color,
            variant=variant,
        )

    def preview_icon(self):
        self._preview_app, self._preview_window = show_icon_preview(self.get_icon())
        return self._preview_window


if __name__ == "__main__":
    KubaiIcons(32, "line", color="ffffff").preview_icon()
