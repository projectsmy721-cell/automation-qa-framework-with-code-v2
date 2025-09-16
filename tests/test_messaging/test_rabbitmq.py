
from src.messaging.rabbitmq_client import RabbitMQClient
def test_rabbitmq_placeholder_send():
    rc = RabbitMQClient()
    rc.send_message('test-queue', {'y':2})
    assert True
