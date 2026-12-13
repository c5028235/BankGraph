from decimal import Decimal


def test_risk_scenario_count(datasets, config):

    expected = config["data_generation"][
        "risk_scenario_count"
    ]

    assert len(
        datasets["risk_scenarios"]
    ) == expected


def test_risk_scenarios_are_valid(datasets):

    invalid_ids = {
        row["transaction_id"]
        for row in datasets["transaction_anomalies"]
    }

    risk_ids = {
        row["transaction_id"]
        for row in datasets["risk_scenarios"]
    }

    assert len(risk_ids) == len(
        datasets["risk_scenarios"]
    )

    assert risk_ids.isdisjoint(invalid_ids)


def test_high_value_transactions(datasets):

    transactions = {
        row["transaction_id"]: row
        for row in datasets["transactions"]
    }

    expected_risk_ids = {
        row["transaction_id"]
        for row in datasets["risk_scenarios"]
    }

    detected_risk_ids = {
        transaction_id
        for transaction_id, transaction
        in transactions.items()

        if transaction["amount"]
        and Decimal(transaction["amount"])
        >= Decimal("30000.00")
    }

    assert detected_risk_ids == expected_risk_ids

    for transaction_id in expected_risk_ids:

        transaction = transactions[transaction_id]

        amount = Decimal(transaction["amount"])

        assert (
            Decimal("30000.00")
            <= amount
            <= Decimal("100000.00")
        )

        assert (
            transaction["transaction_status"]
            == "COMPLETED"
        )
