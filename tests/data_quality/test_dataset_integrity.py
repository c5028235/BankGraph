import pytest


@pytest.mark.parametrize(
    "dataset_name",
    [
        "addresses",
        "branches",
        "customers",
        "accounts",
        "transactions"
    ]
)
def test_record_counts(
    datasets,
    config,
    dataset_name
):

    expected = config["data_generation"][dataset_name]

    actual = len(datasets[dataset_name])

    assert actual == expected, (
        f"{dataset_name}: expected {expected}, "
        f"received {actual}"
    )


@pytest.mark.parametrize(
    "dataset_name, primary_key",
    [
        ("addresses", "address_id"),
        ("branches", "branch_id"),
        ("customers", "customer_id"),
        ("accounts", "account_id"),
        ("transactions", "transaction_id")
    ]
)
def test_primary_key_uniqueness(
    datasets,
    dataset_name,
    primary_key
):

    ids = [
        row[primary_key]
        for row in datasets[dataset_name]
    ]

    assert all(ids), (
        f"Missing primary key in {dataset_name}"
    )

    assert len(ids) == len(set(ids)), (
        f"Duplicate primary keys in {dataset_name}"
    )
