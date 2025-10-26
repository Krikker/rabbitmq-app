import pika
import time
import json
import os
import random

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")

def main():
    connection = pika.BlockingConnection(pika.ConnectionParameters(RABBITMQ_HOST))
    channel = connection.channel()

    # Объявляем exchange и очереди
    channel.exchange_declare(exchange='calc_exchange', exchange_type='direct')

    operations = ['add', 'multiply', 'divide', 'invalid_op']
    for i in range(10):
        op = random.choice(operations)
        msg = {
            'operation': op,
            'a': random.randint(1, 100),
            'b': random.randint(1, 100)
        }
        routing_key = 'calc.task'
        channel.basic_publish(
            exchange='calc_exchange',
            routing_key=routing_key,
            body=json.dumps(msg),
            properties=pika.BasicProperties(
                delivery_mode=2,  # persistent
            )
        )
        print(f"[Producer] Sent: {msg}")
        time.sleep(2)

    connection.close()

if __name__ == "__main__":
    main()
