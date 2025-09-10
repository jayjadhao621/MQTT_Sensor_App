from PyQt5.QtCore import QObject, pyqtSignal

class Logger(QObject):
    message = pyqtSignal(str)   # Qt signal message carrying a string

    def __init__(self):
        super().__init__()

    def log(self, text: str):
        if text:
            self.message.emit(text)