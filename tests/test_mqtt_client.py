from src.logger import Logger
from src.mqtt_client import MQTTClient
import time

BROKER_HOST = "localhost"
BROKER_PORT = 1883
TEST_TOPIC = "test/topic"
TEST_MESSAGE = "Hello MQTT from client"

# Create client with logger
testmqttclient = MQTTClient(host=BROKER_HOST, port= BROKER_PORT, logger=Logger())

testmqttclient.connect() # connect client
time.sleep(1)   #wait

# subscribe to test topic
testmqttclient.subscribe(TEST_TOPIC)
print("Successfully Subscribed")

# publish test message
time.sleep(1)  # wait
testmqttclient.publish(TEST_TOPIC, "TEST_MESSAGE")
print(f"Published with message: {TEST_MESSAGE}")

time.sleep(3) # wait

testmqttclient.disconnect()  # disconnect client
print("Disconnected")
print("Test done. Connection with broker is working...")