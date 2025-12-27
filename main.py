from PySide6 import QtWidgets

from new_year_boss_control import NewYearBossControl

if __name__ == '__main__':
    app = QtWidgets.QApplication()
    control = NewYearBossControl()
    control.show()
    app.exec()
