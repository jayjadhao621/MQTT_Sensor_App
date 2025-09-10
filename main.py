import sys
from PyQt5 import QtWidgets
from src.ui_controller import UiController

def main():
    app = QtWidgets.QApplication(sys.argv)
    window = UiController()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()