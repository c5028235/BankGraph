from datetime import datetime
from decimal import Decimal, InvalidOperation

import pytest


def get_validation_errors(
    transaction,
    accounts,
    currency
):

    errors = set()

    source = transaction["source_account_id"]
    destination = transaction["destination_account_id"]

    # Validate monetary amount
    raw_amount = transaction["amount"]

    if not raw_amount:
        errors.add("missing_amount")

    else:
        try:
            amount = Decimal(raw_amount)

            if not amount.is_finite():
                errors.add("invalid_amount")

            elif amount < 0:
                errors.add("negative_amount")

            elif amount == 0:
                errors.add("zero_amount")

            elif amount.as_tuple().exponent != -2:
                errors.add("invalid_precision")

        except InvalidOperation:
            errors.add("invalid_amount")

    # Validate account references
    if source not in accounts:
        errors.add("invalid_source_account")

    if destination not in accounts:
        errors.add("invalid_destination_account")

    if source == destination:
        errors.add("self_transfer")

    # Validate currency
    if transaction["currency"] != currency:
        errors.add("invalid_currency")

    # Validate transaction timestamp
    try:
        timestamp = datetime.fromisoformat(
            transaction["transaction_timestamp"]
        )

        for account_id in (source, destination):

            if account_id in accounts:

                account = accounts[account_id]

                opened_date = datetime.fromisoformat(
                    account["opened_date"]
                )

                if timestamp < opened_date:
                    errors.add(
                        "transaction_before_account_opening"
                    )

                if account["account_status"] != "ACTIVE":
                    errors.add("inactive_account")

    except ValueError:
        errors.add("invalid_timestamp")

    return errors


@pytest.fixture(scope="session")
def detected_anomalies(datasets, config):

    accounts = {
        row["account_id"]: row
        for row in datasets["accounts"]
    }

    currency = config["data_generation"]["currency"]

    anomalies = {}

    for transaction in datasets["transactions"]:

        errors = get_validation_errors(
            transaction,
            accounts,
            currency
        )

        if errors:
            anomalies[
                transaction["transaction_id"]
            ] = errors

    return anomalies


def test_anomaly_count(
    detected_anomalies,
    config
):

    settings = config["data_generation"]

    expected = int(
        settings["transactions"]
        * settings["invalid_transaction_rate"]
    )

    assert len(detected_anomalies) == expected


def test_anomaly_detection_accuracy(
    datasets,
    detected_anomalies
):

    expected = {
        row["transaction_id"]: {
            row["anomaly_type"]
        }
        for row in datasets["transaction_anomalies"]
    }

    assert detected_anomalies == expected


def test_valid_transaction_count(
    datasets,
    detected_anomalies,
    config
):

    settings = config["data_generation"]

    expected_invalid = int(
        settings["transactions"]
        * settings["invalid_transaction_rate"]
    )

    expected_valid = (
        settings["transactions"]
        - expected_invalid
    )

    actual_valid = (
        len(datasets["transactions"])
        - len(detected_anomalies)
    )

    assert actual_valid == expected_valid