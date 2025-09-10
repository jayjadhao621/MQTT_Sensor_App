import paho.mqtt.client as mqtt

class MQTTClient:
    def __init__(self, host, port, client_id="MQTTClient", logger=None):
        self.host = host
        self.port = port
        self.logger = logger

        self.client = mqtt.Client(client_id = client_id)

        # internal callbacks to get more information
        self.client.on_connect = self._on_connect
        self.client.on_disconnect = self._on_disconnect
        self.client.on_message = self._on_message
        self.client.on_publish = self._on_publish
        self.client.on_subscribe = self._on_subscribe

    def connect(self):
        try:
            self.client.connect(self.host, self.port, keepalive=60)
            self.client.loop_start()            # starting thread
        except Exception as e:
            self.logger.log(f"Exception occurred while connecting MQTT Broker: {e}")

    def disconnect(self):
        try:
            self.client.loop_stop()             # stopping thread
            self.client.disconnect()
        except Exception as e:
            self.logger.log(f"Exception occurred while disconnecting MQTT Broker: {e}")

    def publish(self, topic, message, qos=0):
        try:
            self.client.publish(topic, message, qos=qos)
            self.logger.log(f"Publishing message to topic: {topic} and message: {message}")
        except Exception as e:
            self.logger.log(f"Exception occurred while publishing message to {topic}: {e}")

    def subscribe(self, topic, qos=0):
        try:
            self.client.subscribe(topic, qos=qos)
            self.logger.log(f"Subscribing to topic: {topic}")
        except Exception as e:
            self.logger.log(f"Exception occurred while subscribing to {topic}: {e}")

    # definition of internal callbacks
    def _on_connect(self, _client, _userdata, _flags, rc):
        if rc == 0:
            self.logger.log(f"Successfully connected to MQTT Broker")
        else:
            self.logger.log(f"Failed to connect MQTT Broker")

    def _on_disconnect(self, _client, _userdata, rc):
        if rc == 0:
            self.logger.log(f"Disconnected successfully from MQTT Broker")
        else:
            self.logger.log(f"Failed to disconnect MQTT Broker")

    def _on_message(self, _client, _userdata, message):
        try:
            received_message = message.payload.decode("utf-8")
            self.logger.log(f"Received message on {message.topic}: {received_message}")
        except Exception as e:
            self.logger.log(f"Exception occurred while receiving message on the {message.topic}: {e}")

    def _on_publish(self, _client, _userdata, _mid):
        self.logger.log(f"Successfully published")

    def _on_subscribe(self, _client, _userdata, _mid, granted_qos):
        qos = granted_qos[0]
        if qos == 0:
            self.logger.log(f"Successfully subscribed")
        else:
            self.logger.log(f"Failed to subscribe")