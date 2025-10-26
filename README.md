# RabbitMQ Producer-Consumer App

Простое приложение с использованием RabbitMQ:
- **Producer** отправляет задачи на вычисление.
- **Consumer** обрабатывает их и при ошибках отправляет в DLQ.

## Требования

- Docker 
- Docker Compose

## Запуск

### Запуск приложения
docker-compose up --build

### Открытие веб-интерфейса RabbitMQ
http://localhost:15672 (login:guest, password:guest)

### Переход в раздел Queues and Streams
Здесь должны находиться очередь calc_queue и dlq, который принимает специально ошибочные сообщения

### Для проверки
Нажмите dlq, перейдите в get messages и нажмите кнопку, можно будет просмотреть ошибочное сообщение
