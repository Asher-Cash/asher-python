"""Newer API fields are read, and older responses without them still work."""

from typing import Any, Dict

from asher import Transaction

BASE: Dict[str, Any] = {
    "id": 1,
    "status": "COMPLETED",
    "amount": 0.72,
    "fee_amount": 0.01,
    "fee_currency": "USDT",
    "local_currency": "NGN",
    "created_at": "2026-12-25T10:00:00Z",
}


def test_transaction_with_fees() -> None:
    tx = Transaction.from_dict(
        {
            **BASE,
            "received_amount": 0.75,
            "conversion_rate": 1400.0,
            "conversion_ngn": 1050.0,
            "fees": {
                "fee_bearer": "merchant",
                "base_amount": 1000,
                "platform_fee": 15,
                "vat_amount": 1.13,
                "vat_percent": 7.5,
                "processing_fee": 0,
                "total_charged": 1000,
                "merchant_settlement": 983.87,
            },
        }
    )
    assert tx.received_amount == 0.75
    assert tx.conversion_ngn == 1050.0
    assert tx.fees is not None
    assert tx.fees.merchant_settlement == 983.87


def test_older_transaction_without_fees() -> None:
    assert Transaction.from_dict(BASE).fees is None
    assert Transaction.from_dict({**BASE, "fees": None}).fees is None
