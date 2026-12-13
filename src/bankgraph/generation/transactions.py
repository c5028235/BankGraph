import random
from datetime import datetime, timedelta
from decimal import Decimal


def generate_transactions(
    count: int,
    accounts: list[dict],
    rng: random.Random,
    currency: str = "GBP"
) -> list[dict]:

    transactions = []

    active_accounts = [
        account
        for account in accounts
        if account["account_status"] == "ACTIVE"
    ]

    if len(active_accounts) < 2:
        raise ValueError(
            "At least two active accounts are required"
        )

    end_date = datetime(2026, 12, 1, 23, 59, 59)
    start_date = datetime(2025, 1, 1)

    for i in range(1, count + 1):

        source, destination = rng.sample(
            active_accounts,
            2
        )

        earliest_date = max(
            start_date,
            datetime.fromisoformat(source["opened_date"]),
            datetime.fromisoformat(destination["opened_date"])
        )

        total_seconds = int(
            (end_date - earliest_date).total_seconds()
        )

        timestamp = earliest_date + timedelta(
            seconds=rng.randint(0, total_seconds)
        )

        amount_band = rng.choices(
            ["LOW", "MEDIUM", "HIGH"],
            weights=[75, 23, 2],
            k=1
        )[0]

        if amount_band == "LOW":
            pennies = rng.randint(100, 50_000)

        elif amount_band == "MEDIUM":
            pennies = rng.randint(50_001, 500_000)

        else:
            pennies = rng.randint(500_001, 2_500_000)

        amount = Decimal(pennies) / Decimal("100")

        transactions.append({
            "transaction_id": f"TXN{i:08d}",

            "source_account_id": source["account_id"],

            "destination_account_id": (
                destination["account_id"]
            ),

            "amount": f"{amount:.2f}",
            "currency": currency,

            "transaction_type": "TRANSFER",

            "transaction_timestamp": timestamp.isoformat(),

            "transaction_status": rng.choices(
                ["COMPLETED", "FAILED", "PENDING"],
                weights=[95, 3, 2],
                k=1
            )[0],

            "channel": rng.choices(
                ["MOBILE", "ONLINE", "BRANCH"],
                weights=[55, 35, 10],
                k=1
            )[0]
        })

    return transactions
