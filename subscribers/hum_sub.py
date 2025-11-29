import paho.mqtt.client as mqtt

student_id = "12143683"
topic = f"iot/{student_id}/hum"

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = mqtt.Client(client_id="HumSubscriber_" + student_id)
client.on_message = on_message
client.connect("localhost", 1883, 60)
client.subscribe(topic)

print("Listening for HUMIDITY messages...")
client.loop_forever()
