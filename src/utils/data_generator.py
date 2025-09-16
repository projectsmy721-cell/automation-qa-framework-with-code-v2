
from faker import Faker
from typing import List, Dict, Any
faker = Faker()

def generate_user_data() -> Dict[str, Any]:
    return {
        "id": faker.uuid4(),
        "name": faker.name(),
        "email": faker.email(),
        "created_at": str(faker.date_time())
    }

def generate_api_payload(fields: List[str]) -> Dict[str, Any]:
    payload = {}
    for f in fields:
        if f.lower() == "name":
            payload[f] = faker.name()
        elif f.lower() == "email":
            payload[f] = faker.email()
        else:
            payload[f] = faker.word()
    return payload
