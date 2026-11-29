"""T30: shared explorer data and annual concentration metrics (BACI HS2002)."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
import re
# Exact C05/house_style eligibility rule; no chart-only dependencies.
WORLD_CODES = frozenset({"WLD", "WORLD", "ALL", "TOT", "TOTAL", "XXX"})
TRADE_FLOW_ORDER = ("Export", "Import")

def is_partner_code(code):
    return bool(re.fullmatch(r"[A-Z]{3}", code)) and code not in WORLD_CODES

YEARS = range(2005, 2025)
KEYS = ["year", "trade_flow"]
PRODUCT_PATH = "data/baci/data_clean/partner_product_year.csv"
REFERENCE_PATH = "data/clean/partner_year.csv"

def _read(path):
    return pd.read_csv(path, dtype={"hs2": "string", "partner_code": "string",
                                   "partner_iso3": "string"}, encoding="utf-8-sig")

def _check_values(data):
    if not np.isfinite(data.trade_usd).all() or not data.trade_usd.ge(0).all():
        raise ValueError("Missing, non-finite or negative trade_usd; do not impute zero.")

def _valid(data):
    return (data.partner_iso3.fillna("").map(is_partner_code)
            & data.partner_code.notna()
            & ~data.partner_code.str.lstrip("0").isin(["", "999"])
            & data.year.between(2005, 2024)
            & data.trade_flow.isin(TRADE_FLOW_ORDER))

def load_explorer_data(root=ROOT):
    """Load, inspect schema, enrich by BACI code and apply C05 eligibility."""
    root = Path(root)
    raw = _read(root / PRODUCT_PATH)
    required = {"year", "trade_flow", "partner_code", "hs2", "trade_usd"}
    if not required.issubset(raw.columns):
        raise ValueError(f"Missing columns: {required - set(raw.columns)}")
    if not raw.hs2.str.fullmatch(r"[0-9]{1,2}").fillna(False).all():
        raise ValueError("Invalid HS chapter code.")
    raw["hs2"] = raw.hs2.str.zfill(2)
    if raw.duplicated(KEYS + ["partner_code", "hs2"]).any():
        raise ValueError("Duplicate partner/product/year keys.")
    ref = _read(root / REFERENCE_PATH)
    lookup = ref[["partner_code", "partner_iso3", "partner_name"]].drop_duplicates()
    if lookup.partner_code.duplicated().any():
        raise ValueError("Conflicting partner metadata.")
    raw = raw.drop(columns=["partner_iso3", "partner_name"], errors="ignore").merge(
        lookup, on="partner_code", how="left", validate="many_to_one", indicator=True)
    if raw["_merge"].ne("both").any():
        raise ValueError("Unmapped BACI partner codes.")
    valid = raw.loc[_valid(raw)].drop(columns="_merge").copy()
    _check_values(valid)
    return valid

def calculate_explorer(data, hs2=None, start_year=2005, end_year=2024, trade_flow="Export"):
    """Return (partner rows, annual metrics). Shares are percentages (0–100).
    None or 'all' selects all HS chapters. Missing years remain NaN, not zero.
    """
    if trade_flow not in TRADE_FLOW_ORDER:
        raise ValueError("trade_flow must be Export or Import.")
    if not (isinstance(start_year, (int, np.integer)) and isinstance(end_year, (int, np.integer))
            and 2005 <= start_year <= end_year <= 2024):
        raise ValueError("Invalid year range (2005–2024).")
    selected = data.loc[data.year.between(start_year, end_year)
                        & data.trade_flow.eq(trade_flow)].copy()
    if hs2 is not None and str(hs2).lower() != "all":
        chapter = str(hs2).zfill(2)
        if chapter not in set(data.hs2):
            raise ValueError(f"Unknown HS chapter: {hs2}")
        selected = selected.loc[selected.hs2.eq(chapter)]
    _check_values(selected)
    partners = selected.groupby(KEYS + ["partner_code", "partner_iso3", "partner_name"],
                                as_index=False, dropna=False).trade_usd.sum(min_count=1)
    totals = partners.groupby(KEYS).trade_usd.transform("sum")
    partners["share_pct"] = partners.trade_usd.div(totals.where(totals.gt(0))) * 100
    partners = partners.sort_values(["year", "trade_usd", "partner_code"],
                                    ascending=[True, False, True]).reset_index(drop=True)
    annual = partners.groupby("year").agg(
        trade_usd=("trade_usd", "sum"),
        share_sum_pct=("share_pct", lambda s: s.sum(min_count=1)),
        HHI=("share_pct", lambda s: s.pow(2).sum(min_count=1)),
        CR5=("share_pct", lambda s: s.nlargest(5).sum(min_count=1)),
        partner_count=("partner_code", "size"),
    ).reindex(range(start_year, end_year+1)).rename_axis("year").reset_index()
    annual.insert(1, "trade_flow", trade_flow)
    annual["status"] = np.select([annual.trade_usd.isna(), annual.trade_usd.eq(0)],
                                 ["missing", "zero_total"], default="ok")
    return partners, annual

def c05_reference(root=ROOT):
    """Independent reproduction of C05 notebook, with CR5 converted to percent."""
    raw = _read(Path(root) / REFERENCE_PATH)
    data = raw.loc[_valid(raw)].copy()
    _check_values(data)
    data = data.groupby(KEYS + ["partner_code"], as_index=False).trade_usd.sum()
    totals = data.groupby(KEYS).trade_usd.transform("sum")
    if not totals.gt(0).all():
        raise ValueError("C05 denominator is nonpositive.")
    data["share"] = data.trade_usd / totals
    return data.groupby(KEYS, as_index=False).agg(
        c05_trade_usd=("trade_usd", "sum"),
        c05_HHI=("share", lambda s: 10000*s.pow(2).sum()),
        c05_CR5=("share", lambda s: 100*s.nlargest(5).sum()))

def validate_against_c05(data, root=ROOT):
    actual = pd.concat([calculate_explorer(data, trade_flow=f)[1]
                        for f in TRADE_FLOW_ORDER], ignore_index=True)
    result = actual.merge(c05_reference(root), on=KEYS, how="outer", validate="one_to_one")
    for metric in ["trade_usd", "HHI", "CR5"]:
        result[f"delta_{metric}"] = result[metric] - result[f"c05_{metric}"]
    result["share_ok"] = np.isclose(result.share_sum_pct, 100, atol=1e-8, rtol=0)
    result["range_ok"] = result.HHI.between(0, 10000+1e-8) & result.CR5.between(0, 100+1e-8)
    result["c05_ok"] = (np.isclose(result.trade_usd, result.c05_trade_usd, atol=.01, rtol=1e-10)
                        & np.isclose(result.HHI, result.c05_HHI, atol=1e-8, rtol=0)
                        & np.isclose(result.CR5, result.c05_CR5, atol=1e-8, rtol=0))
    result["passed"] = result.share_ok & result.range_ok & result.c05_ok & result.status.eq("ok")
    return result.sort_values(KEYS).reset_index(drop=True)
