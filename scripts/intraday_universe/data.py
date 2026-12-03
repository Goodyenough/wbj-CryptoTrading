"""Named historical archive boundary, checksum verification and strict coverage."""
from __future__ import annotations

import calendar
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import time
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, build_opener
import zipfile

import numpy as np

HERE = Path(__file__).parent
CONFIG = json.loads((HERE / "protocol.json").read_text(encoding="utf-8"))
MINUTE = 60_000
DAY = 1440 * MINUTE
SEALED = 1767225600000
BASE = "https://data.binance.vision/data/futures/um/monthly"


def timestamp(day: str) -> int:
    return int(datetime.strptime(day, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp() * 1000)


def month_bounds(month: str) -> tuple[int, int]:
    if month not in (CONFIG["qualification_month"], *CONFIG["price_months"]):
        raise ValueError("Month outside frozen old-data allowlist")
    y, m = map(int, month.split("-"))
    start = timestamp(month + "-01")
    return start, start + calendar.monthrange(y, m)[1] * DAY


def request_spec(symbol: str, kind: str, month: str, interval: str = "") -> dict:
    # Validate before touching cache, network, or decoding any price.
    if symbol not in CONFIG["symbols"]:
        raise ValueError("Symbol outside frozen seed")
    start, end = month_bounds(month)
    if end > SEALED:
        raise ValueError("Protected data")
    if kind == "klines":
        expected = "1d" if month == CONFIG["qualification_month"] else "1m"
        if interval != expected:
            raise ValueError("Unapproved price interval")
        filename = f"{symbol}-{interval}-{month}.zip"
        url = f"{BASE}/{kind}/{symbol}/{interval}/{filename}"
    elif kind == "fundingRate" and month in CONFIG["price_months"] and not interval:
        filename = f"{symbol}-fundingRate-{month}.zip"
        url = f"{BASE}/{kind}/{symbol}/{filename}"
    else:
        raise ValueError("Unapproved archive kind")
    return dict(symbol=symbol, kind=kind, month=month, interval=interval,
                start=start, end=end, filename=filename, url=url)


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        raise ValueError("Redirect rejected before destination access")


def fetch(spec: dict, cache: Path, download: bool = False) -> tuple[bytes, dict]:
    expected = request_spec(spec["symbol"], spec["kind"], spec["month"], spec["interval"])
    if spec != expected:
        raise ValueError("Forged request")
    path = cache / spec["symbol"] / spec["filename"]
    checksum = path.with_suffix(".zip.CHECKSUM")
    if not path.is_file() or not checksum.is_file():
        if not download:
            raise FileNotFoundError(path)
        opener = build_opener(NoRedirect())
        bodies = []
        for suffix in (".CHECKSUM", ""):
            for attempt in range(3):
                try:
                    with opener.open(spec["url"] + suffix, timeout=30) as response:
                        if response.geturl() != spec["url"] + suffix:
                            raise ValueError("Unexpected response URL")
                        bodies.append(response.read())
                    break
                except HTTPError as exc:
                    if exc.code in (403, 404, 451) or attempt == 2:
                        raise
                    if exc.code != 429 and not 500 <= exc.code < 600:
                        raise
                    time.sleep(0.5 * 2**attempt)
                except (URLError, TimeoutError):
                    if attempt == 2:
                        raise
                    time.sleep(0.5 * 2**attempt)
        verify(bodies[1], bodies[0], spec["filename"])
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(bodies[1])
        checksum.write_bytes(bodies[0])
    payload = path.read_bytes()
    digest = verify(payload, checksum.read_bytes(), spec["filename"])
    return payload, {**spec, "sha256": digest, "bytes": len(payload)}


def verify(payload: bytes, checksum: bytes, filename: str) -> str:
    fields = checksum.decode("ascii").strip().split()
    digest = hashlib.sha256(payload).hexdigest()
    if len(fields) != 2 or fields[1].lstrip("*") != filename or fields[0].lower() != digest:
        raise ValueError("Checksum or filename mismatch")
    return digest


def rows(payload: bytes, spec: dict):
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        name = spec["filename"].removesuffix(".zip") + ".csv"
        if z.namelist() != [name]:
            raise ValueError("Unexpected archive member")
        with z.open(name) as f:
            reader = csv.reader(io.TextIOWrapper(f, encoding="utf-8-sig", newline=""))
            first = next(reader, None)
            if first is None:
                raise ValueError("Empty archive")
            if first[0] in ("open_time", "calc_time"):
                wanted = "calc_time" if spec["kind"] == "fundingRate" else "open_time"
                if first[0] != wanted:
                    raise ValueError("Wrong header")
            else:
                yield first
            yield from reader


def parse_prices(payload: bytes, spec: dict) -> np.ndarray:
    step = DAY if spec["interval"] == "1d" else MINUTE
    result = []
    expected = spec["start"]
    for row in rows(payload, spec):
        if len(row) != 12:
            raise ValueError("Expected 12 kline columns")
        t, close_time = int(row[0]), int(row[6])
        if not spec["start"] <= t < spec["end"] or close_time >= SEALED:
            raise ValueError("Cross-month or protected timestamp before price decode")
        if t != expected or close_time != t + step - 1:
            raise ValueError("Missing, duplicate, unordered, or misaligned candle")
        o, h, low, c, volume = map(float, row[1:6])
        quote, count, buy, buy_quote = map(float, (row[7], row[8], row[9], row[10]))
        vals = [o, h, low, c, volume, quote, count, buy, buy_quote]
        if not np.isfinite(vals).all() or low <= 0 or low > min(o, c) or h < max(o, c):
            raise ValueError("Nonfinite value or invalid OHLC")
        if min(volume, quote, count, buy, buy_quote) < 0 or count != int(count):
            raise ValueError("Invalid volume/count")
        result.append([t, o, h, low, c, volume, quote])
        expected += step
    if expected != spec["end"]:
        raise ValueError("Incomplete monthly coverage")
    return np.array(result, dtype=float)


def parse_funding(payload: bytes, spec: dict) -> np.ndarray:
    result = []
    for row in rows(payload, spec):
        if len(row) != 3:
            raise ValueError("Expected 3 funding columns")
        t = int(row[0])
        if not spec["start"] <= t < spec["end"] or t >= SEALED:
            raise ValueError("Protected funding timestamp before rate decode")
        interval, rate = float(row[1]), float(row[2])
        if not np.isfinite([interval, rate]).all() or interval <= 0:
            raise ValueError("Invalid funding value")
        # Official timestamps can have millisecond offsets; bucket for coverage only.
        scheduled = t // MINUTE * MINUTE
        if result and scheduled - result[-1][3] != round(interval * 3_600_000):
            raise ValueError("Funding interval gap or duplicate")
        result.append([t, interval, rate, scheduled])
    if not result:
        raise ValueError("No funding")
    first, last = result[0], result[-1]
    if first[3] - spec["start"] > first[1] * 3_600_000 or spec["end"] - last[3] > last[1] * 3_600_000:
        raise ValueError("Incomplete funding edges")
    return np.array(result, dtype=float)


def aggregate(prices: np.ndarray, minutes: int) -> np.ndarray:
    if type(minutes) is not int or minutes not in (5, 15, 60, 240):
        raise ValueError("Unapproved timeframe")
    if not len(prices):
        return np.empty((0, 7))
    if np.any(np.diff(prices[:, 0]) != MINUTE) or np.any(prices[:, 0] % MINUTE):
        raise ValueError("Cannot aggregate missing/unordered minutes")
    start = int((-int(prices[0, 0] // MINUTE)) % minutes)
    n = (len(prices) - start) // minutes
    if n <= 0:
        return np.empty((0, 7))
    a = prices[start:start + n * minutes].reshape(n, minutes, 7)
    return np.column_stack((a[:, 0, 0], a[:, 0, 1], a[:, :, 2].max(1),
                            a[:, :, 3].min(1), a[:, -1, 4],
                            a[:, :, 5].sum(1), a[:, :, 6].sum(1)))
