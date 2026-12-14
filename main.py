import sys
from PyQt6.QtWidgets import QApplication, QSystemTrayIcon, QMenu
from PyQt6.QtGui import QAction, QActionGroup, QIcon
from cat_widget import CatWidget
from autostart import is_autostart_enabled, enable_autostart, disable_autostart
from resource_path import resource_path

APP_NAME = "DeskPet Reminder"

class ReminderApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)

        # 1. Khởi tạo QSystemTrayIcon mà không cần tham số để tránh lỗi Linter
        self.tray = QSystemTrayIcon()

        # 2. Set icon sau bằng phương thức riêng (an toàn hơn)
        self.tray.setIcon(QIcon(resource_path("icon.ico")))
        self.tray.setToolTip(APP_NAME)

        # Ba con mèo desktop pet; menu tray quyết định số con đang hiển thị
        self.cats = [CatWidget() for _ in range(3)]
        for cat in self.cats:
            cat.show()

        menu = QMenu()

        cat_count_menu = menu.addMenu("Số lượng mèo")
        cat_count_actions = QActionGroup(cat_count_menu)
        for count in (1, 2, 3):
            action = QAction(f"{count} con", cat_count_menu)
            action.setCheckable(True)
            cat_count_actions.addAction(action)
            cat_count_menu.addAction(action)
            action.triggered.connect(
                lambda checked=False, value=count: self.set_cat_count(value)
            )
            action.setChecked(count == 2)

        speed_menu = menu.addMenu("Tốc độ di chuyển")
        speed_actions = QActionGroup(speed_menu)
        speed_options = (
            ("Chậm", 0.5),
            ("Bình thường", 1.0),
            ("Nhanh", 1.5),
        )
        for label, multiplier in speed_options:
            action = QAction(label, speed_menu)
            action.setCheckable(True)
            speed_actions.addAction(action)
            speed_menu.addAction(action)
            action.triggered.connect(
                lambda checked=False, value=multiplier: [
                    cat.set_speed_multiplier(value) for cat in self.cats
                ]
            )
            action.setChecked(multiplier == 1.0)

        self.action_quit = QAction("Thoát", menu)
        self.action_quit.triggered.connect(self.app.quit)

        self.action_autostart = QAction("Khởi động cùng Windows", menu)
        self.action_autostart.setCheckable(True)
        self.action_autostart.setChecked(is_autostart_enabled())
        self.action_autostart.triggered.connect(self.toggle_autostart)

        menu.addAction(self.action_autostart)
        menu.addSeparator()
        menu.addAction(self.action_quit)

        self.tray.setContextMenu(menu)
        self.tray.show()

        self.set_cat_count(2)

    def set_cat_count(self, count):
        for index, cat in enumerate(self.cats):
            cat.setVisible(index < count)

    def toggle_autostart(self):
        if self.action_autostart.isChecked():
            enable_autostart()
            self.tray.showMessage(
                APP_NAME, "Đã bật khởi động cùng Windows.",
                QSystemTrayIcon.MessageIcon.Information, 2000
            )
        else:
            disable_autostart()
            self.tray.showMessage(
                APP_NAME, "Đã tắt khởi động cùng Windows.",
                QSystemTrayIcon.MessageIcon.Information, 2000
            )

    def run(self):
        sys.exit(self.app.exec())

if __name__ == "__main__":
    reminder = ReminderApp()
    reminder.run()
