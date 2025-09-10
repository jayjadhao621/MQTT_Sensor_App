from pathlib import Path
import os

class CONFIG:
    ROOT = Path(__file__).parent.parent

    DATA_FILE = (ROOT / "data" / os.getenv("DATA_FILE", "simulated_sensor_data.xlsx")).resolve()
    UI_FILE   = (ROOT / "ui"   / os.getenv("UI_FILE",   "qt_mqtt_sensor_ui.ui")).resolve()

    MQTT_HOST = os.getenv("MQTT_HOST", "localhost")
    MQTT_PORT = int(os.getenv("MQTT_PORT", "1883"))

    PUB_TOPIC = os.getenv("PUB_TOPIC", "m/plc/sensor")
    SUB_TOPIC = os.getenv("SUB_TOPIC", "m/MES/UnitsProduced")