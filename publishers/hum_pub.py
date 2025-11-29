import paho.mqtt.client as mqtt
import time, random

student_id = "12143683"
student_name = "Ahmad Adel"
topic = f"iot/{student_id}/hum"

client = mqtt.Client(client_id="HumPublisher_" + student_id)
client.connect("localhost", 1883, 60)

while True:
    hum = round(random.uniform(30, 70), 2)
    message = f"StudentID:{student_id} | Name:{student_name} | Humidity:{hum}"
    client.publish(topic, message)
    print("Published:", message)
    time.sleep(2)
