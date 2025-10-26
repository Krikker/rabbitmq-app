import pika
import json
import os
import logging
import time

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST", "localhost")

logging.basicConfig(level=logging.INFO)

def callback(ch, method, properties, body):
    try:
        # Имитация, чтобы сообщение висело в очереди
        logging.info("[Consumer] Получено сообщение, начинаю обработку (5 сек)...")
        time.sleep(3)

        msg = json.loads(body)
        op = msg.get('operation')
        a = msg.get('a')
        b = msg.get('b')

        if op == 'add':
            result = a + b
        elif op == 'multiply':
            result = a * b
        elif op == 'divide':
            if b == 0:
                raise ValueError("Division by zero")
            result = a / b
        else:
            raise ValueError(f"Unknown operation: {op}")

        logging.info(f"Processed: {msg} → Result: {result}")
        ch.basic_ack(delivery_tag=method.delivery_tag)

    except Exception as e:
        logging.error(f"Failed to process message {body}: {e}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

def main():
    connection = pika.BlockingConnection(pika.ConnectionParameters(RABBITMQ_HOST))
    channel = connection.channel()

    # Настройка DLX и DLQ
    channel.exchange_declare(exchange='dlx', exchange_type='direct')
    channel.queue_declare(queue='dlq', durable=True)
    channel.queue_bind(exchange='dlx', queue='dlq', routing_key='dlq.route')

    # Основная очередь с DLX
    channel.queue_declare(
        queue='calc_queue',
        durable=True,
        arguments={
            'x-dead-letter-exchange': 'dlx',
            'x-dead-letter-routing-key': 'dlq.route'
        }
    )
    channel.queue_bind(exchange='calc_exchange', queue='calc_queue', routing_key='calc.task')

    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='calc_queue', on_message_callback=callback)

    logging.info("Consumer started. Waiting for messages...")
    channel.start_consuming()

if __name__ == "__main__":
    main()
