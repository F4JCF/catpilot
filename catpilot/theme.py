"""Thèmes d'affichage (noir classique, ambre, nuit) et taille du texte."""

THEMES = {
    "jour": {
        "bg": "#050505", "panel": "#000", "border": "#5a5a5a", "text": "#e6e6e6",
        "amber": "#f2b705", "green": "#8cff3a", "red": "#e5463b", "hint": "#8a8a8a",
        "btn1": "#4a4a4a", "btn2": "#262626", "btn_hover": "#555", "btn_border": "#1a1a1a",
        "checked_border": "#f0f0f0", "checked_bg": "#2a2a2a", "disabled": "#555",
        "disabled_bg": "#181818", "field": "#111", "groove": "#888", "handle": "#1f8f2a",
        "handle_border": "#0b4d12", "header_bg": "#e8e8e8", "header_fg": "#000",
        "freq_border": "#d0d0d0", "arc_ok": "#2fbf3a", "needle": "#ff4d2e", "status": "#bdbdbd",
        "toolbar": "#0b0b0b",
    },
    # Graphite et or, cadrans crème, pastilles lumineuses en haut à droite (au choix : Affichage > Thème).
    "ambre": {
        "bg": "#121212", "panel": "#1a1a1a", "border": "#2e2e2e", "text": "#e8e8e8",
        "amber": "#f0a321", "green": "#f5b936", "red": "#e5463b", "hint": "#8c8c8c",
        "btn1": "#262626", "btn2": "#202020", "btn_hover": "#333333", "btn_border": "#383838",
        "checked_border": "#f0a321", "checked_bg": "#3a2a0e", "disabled": "#5a5a5a",
        "disabled_bg": "#1a1a1a", "field": "#0f0f0f", "groove": "#474747", "handle": "#f0a321",
        "handle_border": "#8a5a10", "header_bg": "#1e1e1e", "header_fg": "#c8c8c8",
        "freq_border": "#4d3c1c", "arc_ok": "#2a2a2a", "needle": "#141414", "status": "#a0a0a0",
        "toolbar": "#161616",
        # options propres à ce thème
        "modern": True, "blue": "#2f7fe0", "select": "#5b4520", "alt_row": "#171717",
        "meter_face": "#eee4c6", "meter_text": "#202020", "meter_title": "#7a1d12",
    },
    # Tout en rouge sombre : n'éblouit pas et préserve la vision de nuit en portable.
    "nuit": {
        "bg": "#000", "panel": "#000", "border": "#3a0d08", "text": "#b8321f",
        "amber": "#c8401f", "green": "#ff3b22", "red": "#ff6a4a", "hint": "#6e1c12",
        "btn1": "#240806", "btn2": "#120302", "btn_hover": "#33100a", "btn_border": "#3a0d08",
        "checked_border": "#ff3b22", "checked_bg": "#1c0503", "disabled": "#4a120a",
        "disabled_bg": "#080101", "field": "#0a0201", "groove": "#5a1a10", "handle": "#8a1c10",
        "handle_border": "#3a0a05", "header_bg": "#2a0805", "header_fg": "#ff5a3a",
        "freq_border": "#5a1408", "arc_ok": "#7a1c10", "needle": "#ff3020", "status": "#8a2414",
        "toolbar": "#050000",
    },
}


def make_style(name="jour", scale=1.0):
    c = THEMES.get(name, THEMES["jour"])
    f = lambda pt: f"{pt * scale:.1f}pt"
    return f"""
QMainWindow, QWidget {{ background: {c['bg']}; color: {c['text']};
    font-family: "Segoe UI", sans-serif; font-size: {f(9)}; }}
QFrame#panel {{ background: {c['panel']}; border: 1px solid {c['border']}; border-radius: 3px; }}
QLabel#ptitle {{ color: {c['amber']}; font-weight: bold; font-size: {f(9.5)}; }}
QLabel#freq {{ color: {c['green']}; background: {c['panel']}; border: 2px solid {c['freq_border']}; border-radius: 3px;
    font-family: Consolas, "DejaVu Sans Mono", monospace; font-size: {f(38)}; padding: 0 14px; }}
QLabel#vfob {{ color: {c['green']}; background: {c['panel']}; border: 2px solid {c['freq_border']}; border-radius: 3px;
    font-family: Consolas, "DejaVu Sans Mono", monospace; font-size: {f(15)}; padding: 1px 10px; }}
QLabel#cfreq {{ color: {c['green']}; background: {c['panel']}; border: 1px solid {c['freq_border']}; border-radius: 3px;
    font-family: Consolas, "DejaVu Sans Mono", monospace; font-size: {f(22)}; padding: 0 8px; }}
QLabel#info {{ color: {c['amber']}; font-weight: bold; }}
QLabel#value {{ color: {c['amber']}; }}
QLabel#hint {{ color: {c['hint']}; }}
QPushButton {{ background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 {c['btn1']}, stop:1 {c['btn2']});
    border: 1px solid {c['btn_border']}; border-radius: 3px; padding: 4px 8px; min-height: 18px; color: {c['text']}; }}
QPushButton:hover {{ background: {c['btn_hover']}; }}
QPushButton:checked {{ border: 2px solid {c['checked_border']}; color: {c['green']}; background: {c['checked_bg']}; }}
QPushButton:disabled {{ color: {c['disabled']}; background: {c['disabled_bg']}; }}
QPushButton#ptt {{ font-size: {f(13)}; font-weight: bold; min-height: 34px; }}
QPushButton#ptt:checked {{ background: #a01d15; border-color: #ff6a5e; color: #fff; }}
QSlider::groove:horizontal {{ height: 3px; background: {c['groove']}; }}
QSlider::groove:vertical {{ width: 3px; background: {c['groove']}; }}
QSlider::handle:horizontal {{ background: {c['handle']}; border: 1px solid {c['handle_border']}; width: 11px; margin: -8px 0; border-radius: 3px; }}
QSlider::handle:vertical {{ background: {c['handle']}; border: 1px solid {c['handle_border']}; height: 11px; margin: 0 -8px; border-radius: 3px; }}
QSlider::handle:disabled {{ background: {c['disabled_bg']}; border-color: {c['disabled']}; }}
QComboBox, QLineEdit, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextEdit {{ background: {c['field']};
    border: 1px solid {c['border']}; border-radius: 3px; padding: 2px 6px; }}
QComboBox QAbstractItemView {{ background: {c['field']}; selection-background-color: {c['btn_hover']}; }}
QProgressBar {{ background: {c['field']}; border: 1px solid {c['border']}; border-radius: 2px; }}
QProgressBar::chunk {{ background: {c['amber']}; }}
QTableWidget, QListWidget, QTreeWidget {{ background: {c['panel']}; gridline-color: {c['border']}; color: {c['amber']};
    selection-background-color: {c['btn_hover']}; }}
QHeaderView::section {{ background: {c['header_bg']}; color: {c['header_fg']}; border: 1px solid {c['border']}; padding: 2px; }}
QDockWidget {{ color: {c['amber']}; font-weight: bold; }}
QTabBar::tab {{ background: {c['btn2']}; color: {c['text']}; padding: 4px 10px; border: 1px solid {c['border']}; }}
QTabBar::tab:selected {{ color: {c['green']}; border-bottom: 2px solid {c['green']}; }}
QStatusBar {{ color: {c['status']}; }}
QToolBar {{ background: {c['toolbar']}; border-bottom: 1px solid {c['border']}; spacing: 6px; padding: 3px; }}
QMenuBar {{ background: {c['toolbar']}; }}
QMenuBar::item:selected, QMenu::item:selected {{ background: {c['btn_hover']}; }}
QMenu {{ background: {c['field']}; border: 1px solid {c['border']}; }}
QCheckBox {{ spacing: 6px; }}
QCheckBox::indicator {{ width: 13px; height: 13px; border: 1px solid {c['groove']}; background: {c['field']}; }}
QCheckBox::indicator:checked {{ background: {c['green']}; }}
""" + (_modern(c, f) if c.get("modern") else "")


def _modern(c, f):
    """Compléments du thème « ambre » : coins arrondis, titres à liseré doré, tableaux à lignes dorées."""
    return f"""
QFrame#panel {{ border-radius: 7px; border: 1px solid {c['border']}; }}
QLabel#ptitle {{ color: {c['text']}; border-left: 4px solid {c['amber']}; padding: 1px 0 1px 7px;
    font-size: {f(9.5)}; font-weight: bold; }}
QLabel#freq {{ color: {c['green']}; background: #0b0b0b; border: 1px solid {c['freq_border']}; border-radius: 7px; }}
QLabel#vfob {{ color: {c['text']}; background: #0b0b0b; border: 1px solid {c['border']}; border-radius: 6px; }}
QLabel#cfreq {{ color: {c['green']}; background: #0b0b0b; border: 1px solid {c['freq_border']}; border-radius: 6px; }}
QPushButton {{ background: {c['btn1']}; border: 1px solid {c['btn_border']}; border-radius: 5px; padding: 4px 9px; }}
QPushButton:hover {{ background: {c['btn_hover']}; border-color: #4a4a4a; }}
QPushButton:checked {{ background: {c['checked_bg']}; border: 1px solid {c['checked_border']}; color: {c['amber']}; }}
QPushButton:pressed {{ background: {c['select']}; }}
QPushButton#ptt:checked {{ background: #a01d15; border-color: #ff6a5e; color: #fff; }}
QToolBar#paneltoolbar QPushButton {{ border-radius: 7px; padding: 4px 11px; }}
QToolBar#paneltoolbar QPushButton:checked {{ background: #12233b; border: 1px solid {c['blue']}; color: #ffffff; }}
QComboBox, QLineEdit, QSpinBox, QDoubleSpinBox, QPlainTextEdit, QTextEdit {{ border-radius: 5px; border-color: {c['btn_border']}; }}
QComboBox:focus, QLineEdit:focus, QSpinBox:focus, QPlainTextEdit:focus, QTextEdit:focus {{ border-color: {c['amber']}; }}
QTableView, QTableWidget, QListWidget, QTreeWidget, QTreeView, QListView {{ background: {c['panel']};
    alternate-background-color: {c['alt_row']}; gridline-color: #242424; color: {c['text']};
    selection-background-color: {c['select']}; selection-color: #ffffff; border: 1px solid {c['border']}; border-radius: 4px; }}
QHeaderView::section {{ background: {c['header_bg']}; color: {c['header_fg']}; border: none;
    border-right: 1px solid #262626; border-bottom: 1px solid #333; padding: 4px 6px; font-weight: bold; }}
QDockWidget {{ color: {c['text']}; }}
QDockWidget::title {{ background: #1c1c1c; border-left: 4px solid {c['amber']}; padding: 5px 8px; text-align: left; }}
QTabBar::tab {{ background: {c['btn1']}; border: 1px solid {c['btn_border']}; border-radius: 6px; margin: 2px; padding: 4px 11px; }}
QTabBar::tab:selected {{ color: {c['amber']}; border: 1px solid {c['amber']}; background: {c['checked_bg']}; }}
QProgressBar {{ border-radius: 4px; }}
QProgressBar::chunk {{ background: {c['amber']}; border-radius: 3px; }}
QScrollBar:vertical {{ background: #141414; width: 10px; margin: 0; }}
QScrollBar:horizontal {{ background: #141414; height: 10px; margin: 0; }}
QScrollBar::handle:vertical, QScrollBar::handle:horizontal {{ background: #3a3a3a; border-radius: 4px; min-height: 24px; min-width: 24px; }}
QScrollBar::handle:hover {{ background: {c['amber']}; }}
QScrollBar::add-line, QScrollBar::sub-line {{ width: 0; height: 0; }}
QCheckBox::indicator {{ border-radius: 3px; border-color: #555; }}
QCheckBox::indicator:checked {{ background: {c['amber']}; border-color: {c['amber']}; }}
QMenuBar {{ background: {c['toolbar']}; border-bottom: 1px solid {c['border']}; }}
QMenu {{ border-radius: 4px; }}
QMenu::item:selected, QMenuBar::item:selected {{ background: {c['select']}; }}
QToolTip {{ background: #222; color: {c['text']}; border: 1px solid {c['amber']}; }}
"""
