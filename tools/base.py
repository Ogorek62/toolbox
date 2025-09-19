from __future__ import annotations
from dataclasses import dataclass
from typing import Type

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QDialog, QWidget


class ToolWindow(QDialog):
    """Bazowa klasa dla okien narzędzi."""

    WINDOW_TITLE: str = "Tool"
    DESCRIPTION: str = ""

    def __init__(self, parent: QWidget | None = None):
        super().__init__(parent)
        self.setWindowModality(Qt.ApplicationModal)
        self.setWindowTitle(self.WINDOW_TITLE)
        self.setMinimumSize(640, 420)
        self.build_ui()

    def build_ui(self) -> None:  # pragma: no cover
        raise NotImplementedError


@dataclass
class ToolSpec:
    tool_id: str
    title: str
    description: str
    window_cls: Type[ToolWindow]
    icon: object | None = None  # QIcon opcjonalnie