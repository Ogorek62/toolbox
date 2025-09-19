from __future__ import annotations

from PySide6.QtWidgets import QVBoxLayout, QLabel, QPlainTextEdit

from .base import ToolWindow


class CounterWindow(ToolWindow):
    WINDOW_TITLE = "Licznik słów/znaków"
    DESCRIPTION = "Wklej tekst i sprawdź liczbę słów, znaków (z/bez spacji) oraz linii."

    def build_ui(self) -> None:
        root = QVBoxLayout(self)
        lbl = QLabel("Wklej tekst do analizy:")
        self.edit = QPlainTextEdit()
        self.edit.textChanged.connect(self._update_stats)

        self.lbl_words = QLabel("Słowa: 0")
        self.lbl_chars = QLabel("Znaki (z/bez spacji): 0 / 0")
        self.lbl_lines = QLabel("Linie: 0")

        root.addWidget(lbl)
        root.addWidget(self.edit, 2)
        root.addWidget(self.lbl_words)
        root.addWidget(self.lbl_chars)
        root.addWidget(self.lbl_lines)

    def _update_stats(self) -> None:
        txt = self.edit.toPlainText()
        words = [w for w in txt.split() if w]
        chars_with = len(txt)
        chars_no = len(txt.replace(" ", ""))
        lines = txt.count("") + (1 if txt else 0)
        self.lbl_words.setText(f"Słowa: {len(words)}")
        self.lbl_chars.setText(f"Znaki (z/bez spacji): {chars_with} / {chars_no}")
        self.lbl_lines.setText(f"Linie: {lines}")