import pika
import time
import random

credentials = pika.PlainCredentials('hilmy', 'hilmy')
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', credentials=credentials)
)
channel = connection.channel()

channel.queue_declare(queue='wind_sensor')

print("Starting wind sensor... Press CTRL+C to stop.")

try:
    while True:
        speed = random.randint(10, 100)
        message = str(speed)
        
        channel.basic_publish(
            exchange='',
            routing_key='wind_sensor',
            body=message
        )
        print(f"Sent data: Wind speed {message} km/h")
        
        time.sleep(5)
except KeyboardInterrupt:
    print("Sensor stopped.")
    connection.close()