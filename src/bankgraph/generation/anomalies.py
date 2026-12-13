from decimal import Decimal
import random


def generate_duplicate_customers(
    customers: list[dict],
    duplicate_count: int,
    rng: random.Random
):
    duplicates = []
    ground_truth = []

    for customer in customers:
        ground_truth.append({
            "customer_id": customer["customer_id"],
            "true_entity_id": customer["customer_id"]
        })

    selected_customers = rng.sample(
        customers,
        duplicate_count
    )

    for index, original in enumerate(
        selected_customers,
        start=len(customers) + 1
    ):
        duplicate = original.copy()

        duplicate["customer_id"] = f"CUST{index:06d}"

        anomaly = rng.choice([
            "uppercase_name",
            "lowercase_name",
            "extra_whitespace",
            "missing_email",
            "phone_format",
            "name_typo"
        ])

        if anomaly == "uppercase_name":
            duplicate["first_name"] = (
                duplicate["first_name"].upper()
            )

        elif anomaly == "lowercase_name":
            duplicate["last_name"] = (
                duplicate["last_name"].lower()
            )

        elif anomaly == "extra_whitespace":
            duplicate["first_name"] = (
                f" {duplicate['first_name']} "
            )

        elif anomaly == "missing_email":
            duplicate["email"] = None

        elif anomaly == "phone_format":
            duplicate["phone"] = (
                duplicate["phone"]
                .replace(" ", "")
                .replace("-", "")
            )

        elif anomaly == "name_typo":
            name = duplicate["first_name"]

            if len(name) > 2:
                duplicate["first_name"] = (
                    name[1] + name[0] + name[2:]
                )

        duplicates.append(duplicate)

        ground_truth.append({
            "customer_id": duplicate["customer_id"],
            "true_entity_id": original["customer_id"]
        })

    return customers + duplicates, ground_truth


def inject_transaction_anomalies(
    transactions: list[dict],
    anomaly_rate: float,
    rng: random.Random
):

    anomaly_count = int(
        len(transactions) * anomaly_rate
    )

    selected_indices = rng.sample(
        range(len(transactions)),
        anomaly_count
    )

    ground_truth = []

    for index in selected_indices:

        transaction = transactions[index]

        anomaly = rng.choice([
            "negative_amount",
            "missing_amount",
            "invalid_source_account",
            "invalid_destination_account",
            "self_transfer",
            "invalid_timestamp",
            "invalid_currency"
        ])

        if anomaly == "negative_amount":
            transaction["amount"] = "-100.00"

        elif anomaly == "missing_amount":
            transaction["amount"] = None

        elif anomaly == "invalid_source_account":
            transaction["source_account_id"] = (
                "INVALID_ACCOUNT"
            )

        elif anomaly == "invalid_destination_account":
            transaction["destination_account_id"] = (
                "INVALID_ACCOUNT"
            )

        elif anomaly == "self_transfer":
            transaction["destination_account_id"] = (
                transaction["source_account_id"]
            )

        elif anomaly == "invalid_timestamp":
            transaction["transaction_timestamp"] = (
                "INVALID_DATE"
            )

        elif anomaly == "invalid_currency":
            transaction["currency"] = "INVALID"

        ground_truth.append({
            "transaction_id": transaction["transaction_id"],
            "anomaly_type": anomaly
        })

    return transactions, ground_truth


def generate_risk_scenarios(
    transactions: list[dict],
    rng: random.Random,
    count: int = 200
):

    selected = rng.sample(transactions, count)

    ground_truth = []

    for transaction in selected:

        pennies = rng.randint(
            3_000_000,
            10_000_000
        )

        amount = Decimal(pennies) / Decimal("100")

        transaction["amount"] = f"{amount:.2f}"
        transaction["transaction_status"] = "COMPLETED"

        ground_truth.append({
            "transaction_id": transaction["transaction_id"],
            "scenario": "HIGH_VALUE_TRANSFER"
        })

    return transactions, ground_truth
