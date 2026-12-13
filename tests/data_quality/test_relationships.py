def test_customer_address_relationship(datasets):

    address_ids = {
        row["address_id"]
        for row in datasets["addresses"]
    }

    for customer in datasets["customers"]:

        assert customer["address_id"] in address_ids


def test_account_customer_relationship(datasets):

    customer_ids = {
        row["customer_id"]
        for row in datasets["customers"]
    }

    for account in datasets["accounts"]:

        assert account["customer_id"] in customer_ids


def test_account_branch_relationship(datasets):

    branch_ids = {
        row["branch_id"]
        for row in datasets["branches"]
    }

    for account in datasets["accounts"]:

        assert account["branch_id"] in branch_ids


def test_every_customer_has_account(datasets):

    customer_ids = {
        row["customer_id"]
        for row in datasets["customers"]
    }

    account_customer_ids = {
        row["customer_id"]
        for row in datasets["accounts"]
    }

    assert customer_ids.issubset(
        account_customer_ids
    )
