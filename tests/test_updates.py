"""Updates replace the record: fields left out go as null, which the API reads as not given."""

import json
from typing import Any, Dict, List

import pytest
import requests

import asher


@pytest.fixture
def sent(monkeypatch: pytest.MonkeyPatch) -> List[requests.PreparedRequest]:
    calls: List[requests.PreparedRequest] = []
    body: Dict[str, Any] = {
        "status": True,
        "customer": {
            "id": 7,
            "email": "ada@example.com",
            "total_spent": 0,
            "transaction_count": 0,
            "created_at": "2026-01-01T00:00:00Z",
        },
        "payment_link": {
            "id": 9,
            "slug": "hoodie",
            "title": "Hoodie",
            "currency": "NGN",
            "is_active": True,
            "payment_count": 0,
            "is_fixed_amount": True,
            "is_single_use": False,
            "is_recurring": False,
            "source": "dashboard",
            "total_collected": 0,
            "created_at": "2026-01-01T00:00:00Z",
        },
    }

    def send(self: Any, request: requests.PreparedRequest, **kwargs: Any) -> requests.Response:
        calls.append(request)
        response = requests.Response()
        response.status_code = 200
        response._content = json.dumps(body).encode()
        return response

    monkeypatch.setattr(requests.Session, "send", send)
    return calls


def test_customer_update(sent: List[requests.PreparedRequest]) -> None:
    customer = asher.Client(api_key="sk_test_x").customers.update(
        7, email="ada@example.com", phone="+2348012345678"
    )

    assert customer.id == 7
    assert sent[0].method == "PUT"
    assert sent[0].path_url == "/v1/customers/7"
    assert "Idempotency-Key" not in sent[0].headers
    assert json.loads(sent[0].body or "") == {
        "email": "ada@example.com",
        "name": None,
        "phone": "+2348012345678",
        "notes": None,
    }


def test_payment_link_update(sent: List[requests.PreparedRequest]) -> None:
    link = asher.Client(api_key="sk_test_x").payment_links.update(9, title="Hoodie", product_id=0)

    assert link.id == 9
    assert sent[0].method == "PUT"
    assert sent[0].path_url == "/v1/payment-links/9"
    assert "Idempotency-Key" not in sent[0].headers
    assert json.loads(sent[0].body or "") == {
        "title": "Hoodie",
        "expires_at": None,
        "min_amount": None,
        "max_amount": None,
        "description": None,
        "redirect_url": None,
        "product_id": 0,
    }
