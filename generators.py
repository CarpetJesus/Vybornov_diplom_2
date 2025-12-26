from faker import Faker

faker = Faker()

def generate_user_data():
    return {
        "email": faker.unique.email(),
        "name": faker.first_name(),
        "password": faker.password(length=10)
    }

