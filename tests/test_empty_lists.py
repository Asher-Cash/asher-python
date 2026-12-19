"""An account with no records can get ``null`` instead of ``[]`` from the API."""

from typing import Any

import pytest

import asher


@pytest.mark.parametrize("resource", ["customers", "invoices", "payment_links", "transactions"])
@pytest.mark.parametrize("value", [None, []])
def test_empty_list(monkeypatch: pytest.MonkeyPatch, resource: str, value: Any) -> None:
    client = asher.Client(api_key="sk_test_x")
    monkeypatch.setattr(
        client, "request_json", lambda *args, **kwargs: {"status": True, "total": 0, resource: value}
    )

    api = getattr(client, resource)

    assert api.list().data == []
    assert api.list().total == 0
    assert list(api.list_auto_paging()) == []
