import paho.mqtt.client as mqtt

student_id = "12143683"
topic = f"iot/{student_id}/temp"

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = mqtt.Client(client_id="TempSubscriber_" + student_id)
client.on_message = on_message
client.connect("localhost", 1883, 60)
client.subscribe(topic)

print("Listening for TEMP messages...")
client.loop_forever()
