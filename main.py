import ctypes
import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow
from ui.splash import LoadingSplash
from ui.theme import load_app_icon


def _set_windows_app_id():
    if sys.platform != "win32":
        return
    try:
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
            "NINU.AIEP.AISearchVisualizer"
        )
    except Exception:
        pass


def main():
    _set_windows_app_id()

    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setApplicationName("Project for AI")
    app.setWindowIcon(load_app_icon())

    splash = LoadingSplash()
    splash.start()
    app.processEvents()

    window = MainWindow()
    splash.finished.connect(window.show)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
