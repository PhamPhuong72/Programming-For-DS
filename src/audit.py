"""Các hàm hỗ trợ kiểm toán chất lượng dữ liệu và báo cáo thay đổi số dòng (Tiêu chí D1 & Mục 3.4)."""
from __future__ import annotations

from typing import Sequence
import pandas as pd


def _row_len(obj: pd.DataFrame | int) -> int:
    return obj if isinstance(obj, int) else len(obj)


def report_row_change(
    step: str,
    before: pd.DataFrame | int,
    after: pd.DataFrame | int,
    reason: str,
) -> dict:
    """Báo cáo thay đổi số lượng dòng trước và sau mỗi bước lọc/làm sạch; bắt buộc nêu rõ lý do."""
    if not reason.strip():
        raise ValueError("Cần giải thích rõ lý do vì sao số lượng dòng thay đổi.")
    n_before = _row_len(before)
    n_after = _row_len(after)
    delta = n_after - n_before
    pct = (delta / n_before * 100.0) if n_before > 0 else 0.0
    print(
        f"[KIỂM TOÁN] {step}: {n_before:,} -> {n_after:,} dòng "
        f"({delta:+,} | {pct:+.2f}%) | Lý do: {reason}"
    )
    return {
        "step": step,
        "before_rows": n_before,
        "after_rows": n_after,
        "delta_rows": delta,
        "delta_pct": round(pct, 4),
        "reason": reason,
    }


def verify_merge(
    step: str,
    left: pd.DataFrame,
    right: pd.DataFrame,
    merged: pd.DataFrame,
    on: str | Sequence[str],
    how: str,
    reason: str,
) -> dict:
    """Kiểm chứng phép gộp bảng: đối chiếu số dòng trước/sau và số khóa không khớp hai phía (Tiêu chí D1)."""
    if not reason.strip():
        raise ValueError("Cần nêu rõ lý do thực hiện phép gộp bảng.")
    keys = [on] if isinstance(on, str) else list(on)
    left_keys = set(left[keys[0]].dropna()) if len(keys) == 1 else set(map(tuple, left[keys].dropna().to_numpy()))
    right_keys = set(right[keys[0]].dropna()) if len(keys) == 1 else set(map(tuple, right[keys].dropna().to_numpy()))
    unmatched_left = len(left_keys - right_keys)
    unmatched_right = len(right_keys - left_keys)
    delta = len(merged) - len(left)
    print(
        f"[GỘP BẢNG D1] {step} (kiểu '{how}' trên khóa {keys}): "
        f"bảng trái={len(left):,}, bảng phải={len(right):,} -> sau gộp={len(merged):,} ({delta:+,}) | "
        f"khóa trái chưa khớp={unmatched_left:,}, khóa phải chưa khớp={unmatched_right:,} | "
        f"Lý do: {reason}"
    )
    return {
        "step": step,
        "how": how,
        "keys": ",".join(keys),
        "left_rows": len(left),
        "right_rows": len(right),
        "merged_rows": len(merged),
        "unmatched_left_keys": unmatched_left,
        "unmatched_right_keys": unmatched_right,
        "reason": reason,
    }


def missing_overview(df: pd.DataFrame) -> pd.DataFrame:
    """Tổng hợp số lượng và tỷ lệ phần trăm giá trị khuyết thiếu của từng cột."""
    return (
        pd.DataFrame(
            {
                "missing_count": df.isna().sum(),
                "missing_pct": (df.isna().mean() * 100).round(2),
                "dtype": df.dtypes.astype(str),
            }
        )
        .sort_values(["missing_pct", "missing_count"], ascending=False)
    )
