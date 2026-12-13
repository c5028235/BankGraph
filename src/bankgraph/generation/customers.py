import random
from datetime import date

from faker import Faker


def generate_customers(
    count: int,
    addresses: list[dict],
    fake: Faker,
    rng: random.Random
) -> list[dict]:

    customers = []

    for i in range(1, count + 1):

        first_name = fake.first_name()
        last_name = fake.last_name()

        address = rng.choice(addresses)

        customers.append({
            "customer_id": f"CUST{i:06d}",
            "first_name": first_name,
            "last_name": last_name,

            "date_of_birth": fake.date_of_birth(
                minimum_age=18,
                maximum_age=85
            ).isoformat(),

            "email": (
                f"{first_name.lower()}."
                f"{last_name.lower()}.{i}"
                "@example.com"
            ),

            "phone": fake.phone_number(),

            "address_id": address["address_id"],

            "registration_date": fake.date_between(
                start_date=date(2015, 1, 1),
                end_date=date(2026, 12, 1)
            ).isoformat(),

            "customer_status": rng.choices(
                ["ACTIVE", "INACTIVE", "SUSPENDED"],
                weights=[90, 8, 2],
                k=1
            )[0]
        })

    return customers
