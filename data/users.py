

import uuid 
from dataclasses import dataclass

from faker import Faker

faker = Faker()


@dataclass(frozen=True)
class User:
    name: str
    email: str
    password: str
    first_name: str
    last_name: str
    company: str
    address: str
    city: str
    state: str
    zipcode: str
    numer: str
    country : str
def new_user() -> User:
    first_name = faker.first_name()
    return User (
        name= first_name ,
        email=f"test_{uuid.uuid4().hex[:8]}@example.com",
        password="Test12345",
        first_name=first_name,
        last_name= faker.last_name(),
        company= faker.company(),
        city= faker.city(),
        address= faker.street_address(),
        state= faker.state(),
        zipcode= faker.zipcode(),
        numer= faker.numerify("+998#########"),
        country= "Canada"

    )
          