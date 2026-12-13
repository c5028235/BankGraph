from collections import Counter


def test_ground_truth_coverage(datasets):

    customer_ids = {
        row["customer_id"]
        for row in datasets["customers"]
    }

    truth_ids = [
        row["customer_id"]
        for row in datasets["customer_entities"]
    ]

    assert len(truth_ids) == len(set(truth_ids))

    assert customer_ids == set(truth_ids)


def test_unique_entity_count(datasets, config):

    settings = config["data_generation"]

    expected = (
        settings["customers"]
        - settings["duplicate_customers"]
    )

    entities = {
        row["true_entity_id"]
        for row in datasets["customer_entities"]
    }

    assert len(entities) == expected


def test_duplicate_customer_count(datasets, config):

    entity_counts = Counter(
        row["true_entity_id"]
        for row in datasets["customer_entities"]
    )

    duplicate_count = sum(
        count - 1
        for count in entity_counts.values()
    )

    expected = config["data_generation"][
        "duplicate_customers"
    ]

    assert duplicate_count == expected


def test_entity_group_sizes(datasets):

    entity_counts = Counter(
        row["true_entity_id"]
        for row in datasets["customer_entities"]
    )

    assert all(
        count in (1, 2)
        for count in entity_counts.values()
    )
