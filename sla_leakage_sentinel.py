from __future__ import annotations

import datetime as dt
import math
from typing import Any, Dict, List, Optional

try:
    import pandas as pd
except ImportError:
    pd = None

try:
    import streamlit as st
except ImportError:
    st = None


def _parse_date(val: Any) -> Optional[dt.date]:
    if val is None or (isinstance(val, float) and math.isnan(val)):
        return None
    if isinstance(val, dt.datetime):
        return val.date()
    if isinstance(val, dt.date):
        return val
    text = str(val).strip()
    if not text or text.lower() in ("none", "null", "nan", "nat"):
        return None
    for fmt in ("%Y-%m-%d", "%d-%m-%Y", "%d/%m/%Y", "%Y/%m/%d"):
        try:
            return dt.datetime.strptime(text, fmt).date()
        except ValueError:
            continue
    return None


def _parse_float(val: Any) -> Optional[float]:
    if val is None or isinstance(val, bool):
        return None
    if isinstance(val, float) and math.isnan(val):
        return None
    try:
        num = float(val)
    except (TypeError, ValueError):
        return None
    return num if math.isfinite(num) else None


def _parse_int(val: Any, default: int = 3) -> int:
    num = _parse_float(val)
    if num is None:
        return default
    return int(round(num))


def _default_sample_rows() -> List[Dict[str, Any]]:
    return [
        {"order_id": "ORD-101", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-01", "delivered_day": "2026-12-03", "sla_target_days": 3, "order_amount": 2500.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-102", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-02", "delivered_day": "2026-12-04", "sla_target_days": 3, "order_amount": 3200.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-103", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-03", "delivered_day": "2026-12-05", "sla_target_days": 3, "order_amount": 1800.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-104", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-04", "delivered_day": "2026-12-09", "sla_target_days": 3, "order_amount": 4000.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-105", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-05", "delivered_day": "2026-12-07", "sla_target_days": 3, "order_amount": 2900.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-106", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-06", "delivered_day": "2026-12-08", "sla_target_days": 3, "order_amount": 3100.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-107", "merchant_name": "Metro Tech Hub", "city": "Mumbai", "order_day": "2026-12-07", "delivered_day": "2026-12-09", "sla_target_days": 3, "order_amount": 3500.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-108", "merchant_name": "Spice Route Mart", "city": "Pune", "order_day": "2026-12-01", "delivered_day": "2026-12-03", "sla_target_days": 2, "order_amount": 1500.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-109", "merchant_name": "Spice Route Mart", "city": "Pune", "order_day": "2026-12-02", "delivered_day": "2026-12-04", "sla_target_days": 2, "order_amount": 2200.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-110", "merchant_name": "Spice Route Mart", "city": "Pune", "order_day": "2026-12-03", "delivered_day": "2026-12-05", "sla_target_days": 2, "order_amount": 1900.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-111", "merchant_name": "Spice Route Mart", "city": "Pune", "order_day": "2026-12-04", "delivered_day": "2026-12-06", "sla_target_days": 2, "order_amount": 2100.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-112", "merchant_name": "Urban Book Depot", "city": "Delhi", "order_day": "2026-12-02", "delivered_day": "2026-12-04", "sla_target_days": 3, "order_amount": 0.0, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-113", "merchant_name": "Urban Book Depot", "city": "Delhi", "order_day": "2026-12-03", "delivered_day": "2026-12-05", "sla_target_days": 3, "order_amount": None, "order_status": "DELIVERED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-114", "merchant_name": "Urban Book Depot", "city": "Delhi", "order_day": "2026-12-04", "delivered_day": "2026-12-06", "sla_target_days": 3, "order_amount": 1400.0, "order_status": "CANCELLED", "payment_status": "SUCCESS"},
        {"order_id": "ORD-115", "merchant_name": "Urban Book Depot", "city": "Delhi", "order_day": "2026-12-05", "delivered_day": "2026-12-08", "sla_target_days": 3, "order_amount": 1700.0, "order_status": "DELIVERED", "payment_status": "FAILED"},
    ]


def run_sla_sentinel_pipeline(
    rows: Optional[List[Dict[str, Any]]] = None,
    selected_city: str = "ALL",
    selected_merchant: str = "ALL",
) -> Dict[str, Any]:
    raw_rows = rows if rows is not None else _default_sample_rows()

    verified_records: List[Dict[str, Any]] = []
    quarantined_records: List[Dict[str, Any]] = []

    for idx, item in enumerate(raw_rows):
        record = dict(item)
        order_id = str(record.get("order_id") or f"ROW-{idx + 1}")
        merchant_name = str(record.get("merchant_name") or "Unknown Merchant").strip() or "Unknown Merchant"
        city = str(record.get("city") or "Unknown City").strip() or "Unknown City"
        order_status = str(record.get("order_status") or "").strip().upper()
        payment_status = str(record.get("payment_status") or "").strip().upper()
        order_amount = _parse_float(record.get("order_amount"))
        order_day = _parse_date(record.get("order_day"))
        delivered_day = _parse_date(record.get("delivered_day"))
        sla_target_days = _parse_int(record.get("sla_target_days"), default=3)

        quarantine_reasons: List[str] = []
        if order_amount is None or order_amount <= 0:
            quarantine_reasons.append("invalid_or_zero_amount")
        if payment_status != "SUCCESS":
            quarantine_reasons.append("payment_not_success")
        if order_status == "CANCELLED":
            quarantine_reasons.append("order_cancelled")
        if order_day is None or delivered_day is None:
            quarantine_reasons.append("missing_or_invalid_date")
        elif delivered_day < order_day:
            quarantine_reasons.append("delivered_before_order")

        base_row = {
            "order_id": order_id,
            "merchant_name": merchant_name,
            "city": city,
            "order_day": order_day.isoformat() if order_day else None,
            "delivered_day": delivered_day.isoformat() if delivered_day else None,
            "sla_target_days": sla_target_days,
            "order_amount": order_amount,
            "order_status": order_status,
            "payment_status": payment_status,
        }

        if quarantine_reasons:
            quarantined_records.append({
                **base_row,
                "quarantine_reason": ", ".join(quarantine_reasons),
            })
            continue

        assert order_day is not None and delivered_day is not None and order_amount is not None
        delivery_days = (delivered_day - order_day).days
        breach_days = max(0, delivery_days - sla_target_days)
        sla_breach = delivery_days > sla_target_days
        leakage_risk_score = round(
            (breach_days * 15.0) + (order_amount * 0.01 * breach_days),
            2,
        ) if sla_breach else 0.0

        verified_records.append({
            **base_row,
            "_order_date_obj": order_day,
            "delivery_days": delivery_days,
            "breach_days": breach_days,
            "sla_breach": sla_breach,
            "leakage_risk_score": leakage_risk_score,
        })

    if selected_city and selected_city != "ALL":
        filtered_verified = [r for r in verified_records if r["city"] == selected_city]
        filtered_quarantined = [r for r in quarantined_records if r["city"] == selected_city]
    else:
        filtered_verified = list(verified_records)
        filtered_quarantined = list(quarantined_records)

    if selected_merchant and selected_merchant != "ALL":
        filtered_verified = [r for r in filtered_verified if r["merchant_name"] == selected_merchant]
        filtered_quarantined = [r for r in filtered_quarantined if r["merchant_name"] == selected_merchant]

    breach_only = [r for r in filtered_verified if r["sla_breach"]]
    total_breach_delay_days = sum(r["breach_days"] for r in breach_only)
    total_affected_amount = round(sum(r["order_amount"] for r in breach_only if r["order_amount"] is
