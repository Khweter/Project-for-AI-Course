from __future__ import annotations
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QFrame, QLabel, QProgressBar, QGraphicsDropShadowEffect,
)
from PyQt6.QtCore import Qt, QTimer, QVariantAnimation, QEasingCurve, pyqtSignal
from PyQt6.QtGui import QColor, QGuiApplication

from ui.theme import load_app_icon, load_scaled_logo


class LoadingSplash(QWidget):

    finished = pyqtSignal()

    STEPS = [
        (0, "Initializing search registry..."),
        (30, "Loading Grid, Romania Graph & 8-Puzzle..."),
        (65, "Configuring interactive canvases..."),
        (90, "Preparing workspace..."),
    ]

    def __init__(self, duration_ms: int = 1700, parent=None):
        super().__init__(parent)
        self.setObjectName("splash-root")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.setWindowIcon(load_app_icon())
        self.setFixedSize(464, 360)

        self._duration_ms = max(200, int(duration_ms))
        self._build_ui()
        self._center_on_screen()

        self._anim = QVariantAnimation(self)
        self._anim.setStartValue(0)
        self._anim.setEndValue(1000)
        self._anim.setDuration(self._duration_ms)
        self._anim.setEasingCurve(QEasingCurve.Type.InOutCubic)
        self._anim.valueChanged.connect(self._on_anim_value)
        self._anim.finished.connect(self._on_anim_finished)

    def _build_ui(self):
        self.setStyleSheet("#splash-root { background: transparent; }")
        outer = QVBoxLayout(self)
        outer.setContentsMargins(14, 14, 14, 14)

        card = QFrame()
        card.setObjectName("splash-card")
        card.setStyleSheet(
            "#splash-card {"
            "  background-color: #0B192C;"
            "  border: 1.5px solid #D4AF37;"
            "  border-radius: 14px;"
            "}"
        )
        shadow = QGraphicsDropShadowEffect(card)
        shadow.setBlurRadius(24)
        shadow.setOffset(0, 6)
        shadow.setColor(QColor(0, 0, 0, 120))
        card.setGraphicsEffect(shadow)

        cl = QVBoxLayout(card)
        cl.setContentsMargins(28, 24, 28, 22)
        cl.setSpacing(6)

        logo_lbl = QLabel()
        logo_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        logo_lbl.setStyleSheet("background: transparent; border: none;")
        logo_pix = load_scaled_logo(140, self.devicePixelRatioF())
        if not logo_pix.isNull():
            logo_lbl.setPixmap(logo_pix)
        logo_lbl.setFixedHeight(146)
        cl.addWidget(logo_lbl)

        cl.addSpacing(4)

        title = QLabel("AI Search Algorithms Visualizer")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet(
            "background: transparent; border: none; "
            "font-size: 19px; font-weight: 700; color: #F8FAFC;"
        )
        cl.addWidget(title)

        sub = QLabel("NINU / AIEP · Classical Search Suite")
        sub.setAlignment(Qt.AlignmentFlag.AlignCenter)
        sub.setStyleSheet(
            "background: transparent; border: none; "
            "font-size: 12px; font-weight: 600; color: #D4AF37;"
        )
        cl.addWidget(sub)

        cl.addStretch()

        self.status_lbl = QLabel(self.STEPS[0][1])
        self.status_lbl.setAlignment(Qt.AlignmentFlag.AlignLeft)
        self.status_lbl.setStyleSheet(
            "background: transparent; border: none; "
            "font-size: 11px; color: #9FB3C8;"
        )
        cl.addWidget(self.status_lbl)

        self.progress = QProgressBar()
        self.progress.setRange(0, 1000)
        self.progress.setValue(0)
        self.progress.setTextVisible(False)
        self.progress.setFixedHeight(6)
        self.progress.setStyleSheet(
            "QProgressBar { background-color: #162B47; border-radius: 3px; border: none; }"
            "QProgressBar::chunk {"
            "  background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #D4AF37, stop:1 #F5D372);"
            "  border-radius: 3px;"
            "}"
        )
        cl.addWidget(self.progress)

        outer.addWidget(card)

    def _center_on_screen(self):
        screen = QGuiApplication.primaryScreen()
        if screen is None:
            return
        geo = screen.availableGeometry()
        self.move(
            geo.x() + (geo.width() - self.width()) // 2,
            geo.y() + (geo.height() - self.height()) // 2,
        )

    def start(self):
        self._center_on_screen()
        self.progress.setValue(0)
        self.status_lbl.setText(self.STEPS[0][1])
        self.show()
        self.raise_()
        self._anim.start()

    def _on_anim_value(self, value: int):
        self.progress.setValue(value)
        pct = value / 10.0
        active_msg = self.STEPS[0][1]
        for threshold, msg in self.STEPS:
            if pct >= threshold:
                active_msg = msg
        self.status_lbl.setText(active_msg)

    def _on_anim_finished(self):
        self.progress.setValue(1000)
        self.status_lbl.setText(self.STEPS[-1][1])
        QTimer.singleShot(120, self._finish)

    def _finish(self):
        self.close()
        self.finished.emit()
