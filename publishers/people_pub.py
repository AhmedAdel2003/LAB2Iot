import paho.mqtt.client as mqtt
import time, random

student_id = "12143683"
student_name = "Ahmad Adel"
topic = f"iot/{student_id}/people"

client = mqtt.Client(client_id="PeoplePublisher_" + student_id)
client.connect("localhost", 1883, 60)

while True:
    people = random.randint(0, 20)
    message = f"StudentID:{student_id} | Name:{student_name} | PeopleCount:{people}"
    client.publish(topic, message)
    print("Published:", message)
    time.sleep(3)
