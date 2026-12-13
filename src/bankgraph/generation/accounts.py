import random
from datetime import date
from decimal import Decimal

from faker import Faker


def generate_accounts(
    count: int,
    customers: list[dict],
    branches: list[dict],
    fake: Faker,
    rng: random.Random,
    currency: str = "GBP"
) -> list[dict]:

    accounts = []

    for i in range(1, count + 1):

        customer = (
            customers[i - 1]
            if i <= len(customers)
            else rng.choice(customers)
        )

        branch = rng.choice(branches)

        balance = Decimal(
            rng.randint(0, 5_000_000)
        ) / Decimal("100")

        opened_date = fake.date_between(
            start_date=date.fromisoformat(
                customer["registration_date"]
            ),
            end_date=date(2026, 12, 1)
        )

        accounts.append({
            "account_id": f"ACC{i:08d}",
            "customer_id": customer["customer_id"],
            "branch_id": branch["branch_id"],
            "account_number": f"{i:08d}",

            "account_type": rng.choices(
                ["CURRENT", "SAVINGS", "BUSINESS"],
                weights=[60, 30, 10],
                k=1
            )[0],

            "balance": f"{balance:.2f}",
            "currency": currency,
            "opened_date": opened_date.isoformat(),

            "account_status": rng.choices(
                ["ACTIVE", "DORMANT", "CLOSED"],
                weights=[90, 7, 3],
                k=1
            )[0]
        })

    return accounts
