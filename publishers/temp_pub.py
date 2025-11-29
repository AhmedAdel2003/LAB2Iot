import paho.mqtt.client as mqtt
import time, random

student_id = "12143683"
student_name = "Ahmad Adel"
topic = f"iot/{student_id}/temp"

client = mqtt.Client(client_id="TempPublisher_" + student_id)

client.connect("localhost", 1883, 60)

while True:
    temp = round(random.uniform(20, 35), 2)
    message = f"StudentID:{student_id} | Name:{student_name} | Temperature:{temp}"
    client.publish(topic, message)
    print("Published:", message)
    time.sleep(2)
