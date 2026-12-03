"""Hand-constructed boundary and causal invariants, without network access."""
from pathlib import Path
import hashlib
import io
import sys
import zipfile

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from intraday_universe import data


def archive(spec, content):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        z.writestr(spec["filename"].replace(".zip", ".csv"), content)
    return buf.getvalue()


def candles(n, start=0):
    return np.array([[start + i * data.MINUTE, 100, 102, 99, 101, 2, 200]
                     for i in range(n)], dtype=float)


@pytest.mark.parametrize("symbol,kind,month,interval", [
    ("BTCUSDT", "klines", "2026-01", "1m"),
    ("OTHERUSDT", "klines", "2025-10", "1m"),
    ("BTCUSDT", "klines", "2025-10", "5m"),
    ("BTCUSDT", "fundingRate", "2025-09", ""),
])
def test_request_allowlist(symbol, kind, month, interval):
    with pytest.raises(ValueError):
        data.request_spec(symbol, kind, month, interval)


def test_forged_network_request_rejected_before_cache(tmp_path):
    spec = data.request_spec("BTCUSDT", "klines", "2025-10", "1m")
    spec["url"] = "https://example.com/2026"
    with pytest.raises(ValueError, match="Forged"):
        data.fetch(spec, tmp_path / "not-created", True)
    assert not (tmp_path / "not-created").exists()


def test_protected_row_rejected_before_price_decode():
    spec = data.request_spec("BTCUSDT", "klines", "2025-12", "1m")
    row = f"{data.SEALED},BAD,BAD,BAD,BAD,0,{data.SEALED+59999},0,0,0,0,0\n"
    with pytest.raises(ValueError, match="before price decode"):
        data.parse_prices(archive(spec, row), spec)


def test_missing_or_duplicate_month_cannot_be_silently_accepted():
    spec = data.request_spec("BTCUSDT", "klines", "2025-09", "1d")
    t = spec["start"]
    row = f"{t},100,102,99,101,2,{t+data.DAY-1},200,1,1,100,0\n"
    with pytest.raises(ValueError, match="Incomplete"):
        data.parse_prices(archive(spec, row), spec)
    with pytest.raises(ValueError, match="Missing, duplicate"):
        data.parse_prices(archive(spec, row + row), spec)


def test_complete_month_hand_calculated():
    spec = data.request_spec("BTCUSDT", "klines", "2025-09", "1d")
    lines = []
    for t in range(spec["start"], spec["end"], data.DAY):
        lines.append(f"{t},100,102,99,101,2,{t+data.DAY-1},200,1,1,100,0")
    result = data.parse_prices(archive(spec, "\n".join(lines)), spec)
    assert result.shape == (30, 7)
    assert result[:, 6].sum() == 6000


def test_checksum_wrong_filename_and_payload():
    digest = hashlib.sha256(b"abc").hexdigest()
    assert data.verify(b"abc", f"{digest}  a.zip".encode(), "a.zip") == digest
    with pytest.raises(ValueError):
        data.verify(b"abc", f"{digest}  b.zip".encode(), "a.zip")
    with pytest.raises(ValueError):
        data.verify(b"changed", f"{digest}  a.zip".encode(), "a.zip")


def test_aggregate_alignment_geometry_and_incomplete_edges():
    a = candles(13, start=data.MINUTE)
    a[4, 1] = 105
    a[5, 2] = 110
    a[7, 3] = 90
    a[8, 4] = 103
    result = data.aggregate(a, 5)
    assert result.shape == (1, 7)
    np.testing.assert_array_equal(result[0], [5 * data.MINUTE, 105, 110, 90, 103, 10, 1000])


def test_aggregate_gap_rejected_and_prefix_unchanged():
    a = candles(30)
    with pytest.raises(ValueError):
        data.aggregate(np.delete(a, 7, axis=0), 5)
    np.testing.assert_array_equal(data.aggregate(a[:20], 5), data.aggregate(a, 5)[:4])


def test_funding_missing_interval_rejected():
    spec = data.request_spec("BTCUSDT", "fundingRate", "2025-10")
    t = spec["start"]
    with pytest.raises(ValueError, match="interval gap"):
        data.parse_funding(archive(spec, f"{t+1},8,0.001\n{t+16*3600000+1},8,0.001"), spec)
