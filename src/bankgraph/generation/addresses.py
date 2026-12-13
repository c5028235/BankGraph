from faker import Faker


def generate_addresses(count: int, fake: Faker) -> list[dict]:
    addresses = []

    for i in range(1, count + 1):
        addresses.append({
            "address_id": f"ADR{i:06d}",
            "street": fake.street_address(),
            "city": fake.city(),
            "postcode": fake.postcode(),
            "country": "United Kingdom"
        })

    return addresses