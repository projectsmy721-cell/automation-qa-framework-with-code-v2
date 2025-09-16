
from typing import Any, Dict, List
try:
    from kafka import KafkaProducer, KafkaConsumer
except Exception:
    KafkaProducer = None
    KafkaConsumer = None

class KafkaClient:
    def __init__(self, bootstrap_servers: List[str] = None):
        self.bootstrap_servers = bootstrap_servers or ["localhost:9092"]

    def send_message(self, topic: str, message: Dict[str, Any]):
        if KafkaProducer is None:
            # fallback placeholder
            print(f"[KafkaClient] (placeholder) send to {topic}: {message}")
            return
        producer = KafkaProducer(bootstrap_servers=self.bootstrap_servers)
        producer.send(topic, value=str(message).encode("utf-8"))
        producer.flush()
        producer.close()

    def consume_messages(self, topic: str, timeout: int = 1):
        if KafkaConsumer is None:
            print(f"[KafkaClient] (placeholder) consume from {topic}")
            return []
        consumer = KafkaConsumer(topic, bootstrap_servers=self.bootstrap_servers, auto_offset_reset='earliest', consumer_timeout_ms=timeout*1000)
        msgs = []
        for m in consumer:
            msgs.append(m.value)
        consumer.close()
        return msgs
