from faker import Faker


def generate_branches(count: int, fake: Faker) -> list[dict]:
    branches = []

    for i in range(1, count + 1):
        city = fake.city()

        branches.append({
            "branch_id": f"BR{i:04d}",
            "branch_name": f"BankGraph {city} Branch",
            "city": city,
            "sort_code": f"00-{i // 100:02d}-{i % 100:02d}",
            "country": "United Kingdom"
        })

    return branches
