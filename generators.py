import random
from faker import Faker

faker = Faker()

def generate_user_data():
    rand = random.randint(100000, 999999)
    return {
        "email": f"{faker.user_name()}{rand}@example.com",
        "name": faker.first_name(),
        "password": faker.password(length=10)
    }
