
from typing import Any, Dict
try:
    import pika
except Exception:
    pika = None

class RabbitMQClient:
    def __init__(self, host: str = "localhost", port: int = 5672, username: str = "guest", password: str = "guest"):
        self.host = host
        self.port = port
        self.username = username
        self.password = password

    def send_message(self, queue: str, message: Dict[str, Any]):
        if pika is None:
            print(f"[RabbitMQClient] (placeholder) send to {queue}: {message}")
            return
        credentials = pika.PlainCredentials(self.username, self.password)
        params = pika.ConnectionParameters(host=self.host, port=self.port, credentials=credentials)
        connection = pika.BlockingConnection(params)
        channel = connection.channel()
        channel.queue_declare(queue=queue, durable=True)
        channel.basic_publish(exchange='', routing_key=queue, body=str(message))
        connection.close()

    def consume_messages(self, queue: str, timeout: int = 1):
        if pika is None:
            print(f"[RabbitMQClient] (placeholder) consume from {queue}")
            return []
        # minimal blocking consume implementation omitted for brevity in local skeleton
        return []
