from __future__ import annotations
import sys

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QScrollArea, QGridLayout, QSizePolicy, QSpacerItem, QMessageBox, QPushButton
from PySide6.QtGui import QAction
from PySide6.QtCore import Qt

# Motyw ciemny: spróbuj obie nazwy modułu (moduł z paczki pyqtdarktheme)

import qdarktheme as _qdt  # prawidłowy alias modułu


from tools.base import ToolSpec
from tools.text_sorter import TextSorterWindow
from tools.counter import CounterWindow

# Rejestr narzędzi — dodaj tutaj nowe wpisy
TOOLS: list[ToolSpec] = [
    ToolSpec(
        tool_id="text_sorter",
        title="Sorter tekstu",
        description=TextSorterWindow.DESCRIPTION,
        window_cls=TextSorterWindow,
    ),
    ToolSpec(
        tool_id="counter",
        title="Licznik słów",
        description=CounterWindow.DESCRIPTION,
        window_cls=CounterWindow,
    ),
]


class MainWindow(QMainWindow):
    APP_TITLE = "🧰 Moje Narzędzia (Python + Qt)"

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle(self.APP_TITLE)
        self.setMinimumSize(900, 600)

        central = QWidget()
        self.setCentralWidget(central)
        outer = QVBoxLayout(central)

        title = QLabel(self.APP_TITLE)
        title.setObjectName("appTitle")
        subtitle = QLabel("Kliknij przycisk, aby otworzyć narzędzie w nowym oknie.")
        subtitle.setObjectName("subtitle")
        outer.addWidget(title)
        outer.addWidget(subtitle)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        holder = QWidget()
        grid = QGridLayout(holder)
        grid.setHorizontalSpacing(16)
        grid.setVerticalSpacing(16)

        max_cols = 3
        row = col = 0
        for spec in TOOLS:
            btn_card = self._make_tool_button(spec)
            grid.addWidget(btn_card, row, col)
            col += 1
            if col >= max_cols:
                col = 0
                row += 1

        grid.addItem(QSpacerItem(0, 0, QSizePolicy.Expanding, QSizePolicy.Expanding), row + 1, 0, 1, max_cols)
        scroll.setWidget(holder)
        outer.addWidget(scroll, 1)

        self.statusBar().showMessage("Gotowy")

        about_act = QAction("O aplikacji", self)
        about_act.triggered.connect(self._show_about)
        quit_act = QAction("Zamknij", self)
        quit_act.triggered.connect(self.close)
        menu = self.menuBar().addMenu("Pomoc")
        menu.addAction(about_act)
        menu.addAction(quit_act)

        self._apply_styles()

    def _make_tool_button(self, spec: ToolSpec) -> QWidget:
        card = QWidget()
        from PySide6.QtWidgets import QVBoxLayout, QLabel, QPushButton
        lay = QVBoxLayout(card)
        lay.setContentsMargins(16, 16, 16, 16)

        btn = QPushButton(spec.title)
        btn.setMinimumHeight(48)
        btn.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        if spec.icon:
            btn.setIcon(spec.icon)
        desc = QLabel(spec.description)
        desc.setWordWrap(True)
        desc.setObjectName("cardDesc")
        btn.clicked.connect(lambda _=False, s=spec: self._open_tool(s))
        lay.addWidget(btn)
        lay.addWidget(desc)
        card.setObjectName("toolCard")
        return card

    def _open_tool(self, spec: ToolSpec) -> None:
        win = spec.window_cls(self)
        win.show()
        win.raise_()
        win.activateWindow()

    def _show_about(self) -> None:
        QMessageBox.information(
            self,
            "O aplikacji",
            """
            🧰 Modularne narzędzia tekstowe — PySide6


            • Każde narzędzie to osobne okno klasy ToolWindow.

            • Aby dodać nowe narzędzie, dopisz klasę i wpisz ją do listy TOOLS w main.py.
            """.strip(),
        )

    def _apply_styles(self) -> None:
        # Zastosuj motyw jeśli dostępny (różne API w wersjach)
        from PySide6.QtWidgets import QApplication
        app = QApplication.instance()
        themed = False
        if _qdt:
            try:
                if hasattr(_qdt, "setup_theme"):
                    _qdt.setup_theme("auto")
                    themed = True
                elif hasattr(_qdt, "load_stylesheet") and app is not None:
                    app.setStyleSheet(_qdt.load_stylesheet())
                    themed = True
            except Exception:
                themed = False

        base_css = (
            """
            QLabel#appTitle { font-size: 28px; font-weight: 700; margin-top: 8px; }
            QLabel#subtitle { margin-bottom: 12px; }
            QWidget#toolCard { border-radius: 12px; }
            QLabel#cardDesc {}
            QPushButton { border-radius: 8px; padding: 8px 14px; }
            """
        )

        if themed:
            self.setStyleSheet(
                self.styleSheet()
                + base_css
                + """
                QLabel#subtitle { color: palette(mid); }
                QWidget#toolCard { border: 1px solid palette(mid); }
                QLabel#cardDesc { color: palette(mid); }
                """
            )
        else:
            self.setStyleSheet(
                base_css
                + """
                QLabel#subtitle { color: #666; }
                QWidget#toolCard { border: 1px solid #ddd; }
                QLabel#cardDesc { color: #666; }
                """
            )


def main() -> int:
    import faulthandler
    faulthandler.enable()

    app = QApplication(sys.argv)
    app.setApplicationName("Moje Narzędzia")

    mw = MainWindow()
    mw.show()
    mw.raise_()
    mw.activateWindow()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())