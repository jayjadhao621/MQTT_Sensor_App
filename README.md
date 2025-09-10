# MQTT Sensor App
(Excel -> MQTT -> Telegraf -> InfluxDB -> (Grafana) real-time dashboard: Temperature, Humidity, Sound_Level, Light_Level)

This app:
1. Reads an excel (.xlsx) file and publishes each row as a JSON message to an MQTT topic whenever you click SEND button.
2. It subscribe to a topic and display incoming messages in the UI.
3. Telegraf consumes MQTT message from a topic and stores into InfluxDB (database).
4. Using Grafana queries InfluxDB and visualize the data in real-time (dashboards).

---------------------

## What it does

1. Publish: Converts the next Excel row to JSON and publishes to `PUB_TOPIC` when you click SEND button.
2. Monitor: Subscribes to `SUB_TOPIC` and prints any incoming messages in the on-screen log.
3. Dashboard: Telegraf consumes `m/plc/sensor`, store to InfluxDB bucket `sensors`. Grafana quries InfluxDB and generate/show real-time chart values.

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
- Sensor data excel in `data/` folder with name: `simulated_sensor_data.xlsx`
- InlfuxDB
- Telegraf
- Grafana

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

## Setup Telegraf
Config file `telegraf.conf`
```
[agent]
  interval = "1s"
  flush_interval = "1s"
  omit_hostname = true

[[inputs.mqtt_consumer]]
  servers   = ["tcp://localhost:1883"]
  topics    = ["m/plc/sensor"]
  qos       = 0
  client_id = "telegraf-mqtt-plc"
  data_format = "json"

  # Use your JSON "Time" field as the timestamp
  json_time_key    = "Time"
  json_time_format = "01-02-2006 15:04:05"   # matches "04-14-2023 06:45:00" time paramter of Sensor data

  name_override = "plc_sensor"

[[outputs.influxdb_v2]]
  urls          = ["http://localhost:8086"]
  token         = "YOUR TOKEN"
  organization  = "Personal"
  bucket        = "sensors"
```
------------------------------

## Setup Grafana
1. Install an 'InfluxDB' as 'data source' that supports connection.
2. Create a data source pointing to URL: `http://locahost:8086`.
3. Org: `Personal`
4. Bucket: `sensros`
5. Token: "YOUR TOKEN"

# Setup Grafana Dashboard
A ready to use dashboard JSON is included in `dashboard/JSON_Model.json`
How to import:
1. In Grafana → Dashboards → New → Import
2. Upload the JSON file
3. Select your InfluxDB datasource (`influxdb`)
4. Save → you’ll see all 4 sensor panels arranged in a 2×2 grid