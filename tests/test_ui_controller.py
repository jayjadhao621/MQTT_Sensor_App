import sys
from PyQt5 import QtWidgets, uic
from src.data_reader import DataReader
from src.json_converter import JsonConverter

class Test_UIController(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()

        uic.loadUi("../ui/qt_mqtt_sensor_ui.ui", self)

        self.reader = DataReader("../data/simulated_sensor_data.xlsx")  # Object for reading excel data

        self.SEND_BUTTON.clicked.connect(self.handle_send)         # Connecting the SEND button

    def handle_send(self):
        row_data = self.reader.get_next_record()                # Extracting row data
        json_output = JsonConverter.row_to_json(row_data)       # Converting to JSON

        '''
        if json_output:
            #self.sendButton.setPlainText(json_output)
            self.DISPLAY.append(json_output)                    # Displaying the JSON data as Testing to check functionality of csv_reader, json_convertor and ui_contoller
        else:
            #self.sendButton.setPlainText("No more data to display.")
            self.DISPLAY.append("No more data to display.")
        '''
        self.DISPLAY.append(json_output if json_output else "No more data to display.")

app = QtWidgets.QApplication(sys.argv)
window = Test_UIController()
window.show()
sys.exit(app.exec_())