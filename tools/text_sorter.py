from __future__ import annotations
from typing import List

from PySide6.QtWidgets import (
    QVBoxLayout, QLabel, QPlainTextEdit, QHBoxLayout, QComboBox, QCheckBox, QPushButton, QMessageBox
)

from .base import ToolWindow


class TextSorterWindow(ToolWindow):
    WINDOW_TITLE = "Sorter tekstu (linie)"
    DESCRIPTION = "Wklej tekst i posortuj linie z opcjami (rosnąco/malejąco, unikalne, ignoruj wielkość liter)."

    def build_ui(self) -> None:
        root = QVBoxLayout(self)

        lbl_in = QLabel("Wejście (wklej tekst, każda linia będzie traktowana osobno):")
        self.in_edit = QPlainTextEdit()
        self.in_edit.setPlaceholderText("Wklej tekst tutaj…")
        self.in_edit.setTabChangesFocus(True)

        opts_row = QHBoxLayout()
        self.cmb_order = QComboBox()
        self.cmb_order.addItems(["Rosnąco A→Z", "Malejąco Z→A"])  # 0 asc, 1 desc
        self.chk_unique = QCheckBox("Tylko unikalne")
        self.chk_ignore_case = QCheckBox("Ignoruj wielkość liter")
        self.chk_trim = QCheckBox("Przytnij spacje")
        self.chk_skip_empty = QCheckBox("Pomiń puste linie")
        for w in (self.cmb_order, self.chk_unique, self.chk_ignore_case, self.chk_trim, self.chk_skip_empty):
            opts_row.addWidget(w)
        opts_row.addStretch(1)

        btn_row = QHBoxLayout()
        self.btn_sort = QPushButton("Sortuj →")
        self.btn_sort.setDefault(True)
        self.btn_copy = QPushButton("Kopiuj wynik")
        self.btn_clear = QPushButton("Wyczyść")
        btn_row.addWidget(self.btn_sort)
        btn_row.addWidget(self.btn_copy)
        btn_row.addStretch(1)
        btn_row.addWidget(self.btn_clear)

        lbl_out = QLabel("Wynik:")
        self.out_edit = QPlainTextEdit()
        self.out_edit.setReadOnly(True)
        self.out_edit.setPlaceholderText("Tu pojawi się wynik…")

        self.btn_sort.clicked.connect(self._do_sort)
        self.btn_copy.clicked.connect(self._copy_out)
        self.btn_clear.clicked.connect(self._clear_all)

        root.addWidget(lbl_in)
        root.addWidget(self.in_edit, 2)
        root.addLayout(opts_row)
        root.addLayout(btn_row)
        root.addWidget(lbl_out)
        root.addWidget(self.out_edit, 2)

    def _do_sort(self) -> None:
        text = self.in_edit.toPlainText()
        lines = text.splitlines()

        if self.chk_trim.isChecked():
            lines = [ln.strip() for ln in lines]
        if self.chk_skip_empty.isChecked():
            lines = [ln for ln in lines if ln != ""]

        key_fn = (lambda s: s.lower()) if self.chk_ignore_case.isChecked() else None
        reverse = self.cmb_order.currentIndex() == 1

        try:
            lines.sort(key=key_fn, reverse=reverse)
        except Exception as e:
            QMessageBox.warning(self, "Błąd sortowania", f"Wystąpił problem: {e}")
            return

        if self.chk_unique.isChecked():
            dedup: List[str] = []
            for ln in lines:
                if not dedup or ln != dedup[-1]:
                    dedup.append(ln)
            lines = dedup

        self.out_edit.setPlainText("".join(lines))

    def _copy_out(self) -> None:
        from PySide6.QtWidgets import QApplication
        out = self.out_edit.toPlainText()
        QApplication.clipboard().setText(out)
        QMessageBox.information(self, "Skopiowano", "Wynik skopiowany do schowka.")

    def _clear_all(self) -> None:
        self.in_edit.clear()
        self.out_edit.clear()