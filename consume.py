import pika

credentials = pika.PlainCredentials('hilmy', 'hilmy')
connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost', credentials=credentials)
)
channel = connection.channel()

channel.queue_declare(queue='wind_sensor')

def callback(ch, method, properties, body):
    speed = int(body.decode())
    
    if speed > 80:
        print(f"DANGER: Wind speed is {speed} km/h! Storm approaching!")
    elif speed > 40:
        print(f"WARNING: Wind speed is {speed} km/h. Quite windy.")
    else:
        print(f"SAFE: Wind speed is {speed} km/h. Weather is clear.")

channel.basic_consume(
    queue='wind_sensor',
    on_message_callback=callback,
    auto_ack=True
)

print('Waiting for sensor data. Press CTRL+C to exit.')
channel.start_consuming()