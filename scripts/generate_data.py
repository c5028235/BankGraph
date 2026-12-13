import csv
import random

from faker import Faker

from bankgraph.utils.config import (
    load_config,
    get_project_root
)
from bankgraph.utils.logger import get_logger

from bankgraph.generation.addresses import (
    generate_addresses
)
from bankgraph.generation.branches import (
    generate_branches
)
from bankgraph.generation.customers import (
    generate_customers
)
from bankgraph.generation.anomalies import (
    generate_duplicate_customers
)
from bankgraph.generation.accounts import (
    generate_accounts
)

from bankgraph.generation.transactions import (
    generate_transactions
)

from bankgraph.generation.anomalies import (
    inject_transaction_anomalies,
    generate_risk_scenarios
)


logger = get_logger("data_generator")


def write_csv(records, path):

    if not records:
        raise ValueError("No records to write")

    path.parent.mkdir(parents=True, exist_ok=True)

    with open(
        path,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.DictWriter(
            file,
            fieldnames=list(records[0].keys())
        )

        writer.writeheader()
        writer.writerows(records)

    logger.info(
        "Saved %s records to %s",
        len(records),
        path.name
    )


def main():

    config = load_config()
    settings = config["data_generation"]

    root = get_project_root()

    bronze = root / config["paths"]["bronze"]
    truth = root / config["paths"]["ground_truth"]

    fake = Faker(settings["locale"])
    fake.seed_instance(settings["seed"])

    rng = random.Random(settings["seed"])

    logger.info("Starting BankGraph data generation")

    addresses = generate_addresses(
        settings["addresses"],
        fake
    )

    branches = generate_branches(
        settings["branches"],
        fake
    )

    unique_count = (
        settings["customers"]
        - settings["duplicate_customers"]
    )

    customers = generate_customers(
        unique_count,
        addresses,
        fake,
        rng
    )

    customers, ground_truth = (
        generate_duplicate_customers(
            customers,
            settings["duplicate_customers"],
            rng
        )
    )

    logger.info("Generating bank accounts")

    accounts = generate_accounts(
        settings["accounts"],
        customers,
        branches,
        fake,
        rng,
        settings["currency"]
    )

    logger.info("Generating financial transactions")

    transactions = generate_transactions(
        settings["transactions"],
        accounts,
        rng,
        settings["currency"]
    )

    logger.info("Injecting transaction anomalies")

    transactions, transaction_truth = (
        inject_transaction_anomalies(
            transactions,
            settings["invalid_transaction_rate"],
            rng
        )
    )

    invalid_ids = {
        record["transaction_id"]
        for record in transaction_truth
    }

    valid_transactions = [
        transaction
        for transaction in transactions
        if transaction["transaction_id"] not in invalid_ids
    ]

    logger.info("Generating financial risk scenarios")

    _, risk_truth = generate_risk_scenarios(
        valid_transactions,
        rng,
        settings["risk_scenario_count"]
    )

    write_csv(
        addresses,
        bronze / "addresses.csv"
    )

    write_csv(
        branches,
        bronze / "branches.csv"
    )

    write_csv(
        customers,
        bronze / "customers.csv"
    )

    write_csv(
        ground_truth,
        truth / "customer_entities.csv"
    )

    logger.info(
        "Unique customer identities: %s",
        unique_count
    )

    logger.info(
        "Duplicate customer records: %s",
        settings["duplicate_customers"]
    )

    write_csv(
        accounts,
        bronze / "accounts.csv"
    )

    write_csv(
        transactions,
        bronze / "transactions.csv"
    )

    write_csv(
        transaction_truth,
        truth / "transaction_anomalies.csv"
    )

    write_csv(
        risk_truth,
        truth / "risk_scenarios.csv"
    )

    logger.info(
        "Generated %s accounts",
        len(accounts)
    )

    logger.info(
        "Generated %s transactions",
        len(transactions)
    )

    logger.info(
        "Injected %s transaction anomalies",
        len(transaction_truth)
    )

    logger.info(
        "Generated %s financial risk scenarios",
        len(risk_truth)
    )

    logger.info("Data generation completed")


if __name__ == "__main__":
    main()
