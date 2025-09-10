import socket

from PyQt5 import QtWidgets, uic

from src.data_reader import DataReader
from src.json_converter import JsonConverter
from src.logger import Logger
from src.mqtt_client import MQTTClient
from src.config import CONFIG

# UI App for Pulish and Subscribe
class UiController(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        uic.loadUi((CONFIG.UI_FILE), self)

        # UI Display handler
        self.display = self.DISPLAY
        self.logger = Logger()
        self.logger.message.connect(self.display.append)
        self.logger.log("Application started...")

        # UI Send Button handler
        self.send_button = self.SEND_BUTTON
        self.send_button.clicked.connect(self._on_send_clicked)

        if not self._is_port_open(CONFIG.MQTT_HOST, CONFIG.MQTT_PORT):
            self.logger.log(f"MQTT broker not reachable at {CONFIG.MQTT_HOST}:{CONFIG.MQTT_PORT}. f""Start Mosquitto first.")
        else:
            self.logger.log("MQTT broker running...")
            self.mqtt = MQTTClient(CONFIG.MQTT_HOST, CONFIG.MQTT_PORT, logger=self.logger)
            self.mqtt.connect()
            self.mqtt.subscribe(CONFIG.SUB_TOPIC)

        # sensor data reader handler
        try:
            self.reader = DataReader(CONFIG.DATA_FILE)
            self.logger.log("Successfully sensor data file loaded. Click SEND to Publish next sensor data")
            self.send_button.setEnabled(True)
        except Exception as e:
            self.reader = None
            self.logger.log(f"Failed to load data: {e}")

    def _on_send_clicked(self):
        # additional checks
        if self.reader is None:
            self.logger.log("Sensor data not available in the file.")
            return

        row = self.reader.get_next_record()
        if row is None:
            self.logger.log("All rows have been read from the sensor data file.")
            self.send_button.setEnabled(False)
            return

        json_message = JsonConverter.row_to_json(row)
        if json_message is None:
            self.logger.log("Could not convert row to JSON.")
            return

        # publish finally after checking
        self.mqtt.publish(CONFIG.PUB_TOPIC, json_message)

    @staticmethod
    def _is_port_open(host: str, port: int) -> bool:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(1.0)
        try:
            return s.connect_ex((host, port)) == 0
        finally:
            s.close()