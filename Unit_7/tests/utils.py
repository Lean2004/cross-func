import uuid

from faker import Faker

fake = Faker()


def random_pet_name() -> str:
    return f"pet-{uuid.uuid4()}"


def random_alphabetic_string(length: int = 10) -> str:
    return fake.pystr(min_chars=length, max_chars=length)


def random_long() -> int:
    return fake.random_int(min=0, max=2_147_483_647)
