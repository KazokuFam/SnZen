import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cifra_to_dzen import CAT_COUPON, CAT_REDEEM, classify_bond_income  # noqa: E402


def test_draw_note_wins():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    cat = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=84.67,
        qty=1354.72,
        note='ООО "СФО Сплит Финанс", Тип КД: DRAW Частичное досрочное погашение основного долга',
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert cat == CAT_REDEEM


def test_intr_note_is_coupon():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    cat = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=10.74,
        qty=171.84,
        note="Тип КД: INTR Выплата купонного дохода",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert cat == CAT_COUPON


def test_same_day_dual_without_notes():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    amort = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=84.67,
        qty=1354.72,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    coupon = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=10.74,
        qty=171.84,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert amort == CAT_REDEEM
    assert coupon == CAT_COUPON


def test_csv_amort_key():
    csv_idx = {
        "amort_keys": {("2023-02-22", "RU000A1006B5", 28.5)},
        "repay_keys": set(),
        "notes": {},
    }
    cat = classify_bond_income(
        date="2023-02-22",
        ticker="RU000A1006B5",
        price=28.5,
        qty=142.5,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[4.14, 28.5],
    )
    assert cat == CAT_REDEEM


if __name__ == "__main__":
    test_draw_note_wins()
    test_intr_note_is_coupon()
    test_same_day_dual_without_notes()
    test_csv_amort_key()
    print("ok")
