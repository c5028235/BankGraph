import csv

import pytest

from bankgraph.utils.config import (
    load_config,
    get_project_root
)


def read_csv(path):
    with open(
        path,
        "r",
        encoding="utf-8",
        newline=""
    ) as file:
        return list(csv.DictReader(file))


@pytest.fixture(scope="session")
def config():
    return load_config()


@pytest.fixture(scope="session")
def datasets(config):

    root = get_project_root()

    bronze = root / config["paths"]["bronze"]
    truth = root / config["paths"]["ground_truth"]

    return {
        "addresses": read_csv(
            bronze / "addresses.csv"
        ),
        "branches": read_csv(
            bronze / "branches.csv"
        ),
        "customers": read_csv(
            bronze / "customers.csv"
        ),
        "accounts": read_csv(
            bronze / "accounts.csv"
        ),
        "transactions": read_csv(
            bronze / "transactions.csv"
        ),
        "customer_entities": read_csv(
            truth / "customer_entities.csv"
        ),
        "transaction_anomalies": read_csv(
            truth / "transaction_anomalies.csv"
        ),
        "risk_scenarios": read_csv(
            truth / "risk_scenarios.csv"
        )
    }
