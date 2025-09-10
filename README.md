# MQTT Sensor App
(Excel -> MQTT -> real-time dashboard: Temperature, Humidity, Sound_Level, Light_Level)

This app reads an excel (.xlsx) file and publishes each row as a JSON message to an MQTT topic whenever you click SEND button.
It also subscribe to a topic and show incoming messages in the UI.
Using Grafana to subscribe via MQTT over WebSockets and visualize the data in real-time.

---------------------

## What it does

1. Publish: Converts the next Excel row to JSON and publishes to `PUB_TOPIC` when you click SEND button.
2. Monitor: Subscribes to `SUB_TOPIC` and prints any incoming messages in the on-screen log.
3. Dashboard: Grafana (or a simple web page) subscribes over WebSockets to generate real-time chart values.

*Example JSON (or first message)*
```json
{
  "Time": "04/01/2023 00:00:00",
  "Temperature": 18,
  "Humidity": 10,
  "Sound_Level": 20,
  "Light_Level": 200
}
```

--------------------------

## What you need

- Python 3.10+ installed
- A running MQTT broker (using Mosquitto)
- Your sensor data excel in `data/` folder with name: `simulated_sensor_data.xlsx`

----------------------------

## Installation procedure

```use CMD OR any IDE Terminal where you would like to run this app
python -m venv .venv
source .venv\Scripts\activate   # considering you are running this app on Windows OS
pip install -U pip
pip install -r requirements.txt
```
----------------------------

## Run
```
python main.py
```

- The UI will show whether the broker is reachable.
- Click SEND button to publish the next row as JSON.
- Messages arriving on `SUB_TOPIC` are printed in the log / display.

----------------------------

## How to configure (MQTT over WebSockets for Dashboard)

Use browser to create real-time dashboard.
Enable WebSocket in Mosquitto so the browser can subscribe

Add both listeners to 'mosquitto.conf' (NOTE: use admin rights)
```
listener 1883
protocol mqtt
allow_anonymous true

listener 9001
protocol websockets
```

Restart 'mosquitto' if running.
Now browser can connect to:
```
ws://localhost:9001
```
------------------------------

## Setup Grafana
1. Install an 'MQTT' as 'data source' that supports WebSocket connection.
2. Create a data source pointing to `ws://locahost:9001`.
3. Subscribe to `m/plc/sensor`.
4. Build panels for Temperature, Humidity, Sound_Level, Light_Level. It will give LIVE data.