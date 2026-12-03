"""V2 hand calculations, edge censoring, and forbidden future access."""
from pathlib import Path
import sys

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from market_motion_v2.core import (aggregate_minutes, audit_events, daily_counts,
    describe, efficiency, event_metrics, identify, longest_zero_days, release)


def test_hand_calculated_dc_extrema_and_confirmation_are_separate():
    close = np.array([100, 101, 103, 102, 101, 100, 102, 104, 102], dtype=float)
    events = identify(close, .01)
    assert [(e["start"], e["end"], e["confirm"], e["direction"], e["status"]) for e in events] == [
        (0, 2, 4, 1, "left_censored"), (2, 5, 6, -1, "complete"),
        (5, 7, 8, 1, "complete"), (7, 8, None, -1, "right_censored")]
    assert audit_events(close, .01, events) == []


def test_plateau_uses_first_extreme_not_latest_equal_price():
    close = np.array([100, 102, 102, 100, 99, 99, 101, 103, 100], dtype=float)
    events = identify(close, .01)
    assert events[0]["end"] == 1
    assert events[1]["end"] == 4
    assert audit_events(close, .01, events) == []


def test_flat_and_one_sided_series_not_falsely_complete():
    assert identify([100] * 20, .005)[0]["status"] == "both_censored"
    assert identify(np.linspace(100, 110, 20), .005)[0]["status"] == "both_censored"


@pytest.mark.parametrize("close", [[100, float('nan')], [100, 0], [], [[1, 2]]])
def test_invalid_series(close):
    with pytest.raises(ValueError):
        identify(close, .005)


def test_same_monotonic_swing_not_counted_at_every_threshold_increment():
    events = identify([100, 101, 102, 103, 104, 105, 104, 103, 104], .005)
    assert len([e for e in events if e["direction"] == 1 and e["confirm"] is not None]) == 1


def test_confirmed_prefix_never_changes_with_future_prices():
    rng = np.random.default_rng(8)
    x = 100 * np.exp(np.cumsum(rng.normal(0, .004, 500)))
    full = identify(x, .005)
    for n in [60, 120, 300]:
        confirmed = [e for e in identify(x[:n], .005) if e["confirm"] is not None]
        assert confirmed == [e for e in full if e["confirm"] is not None and e["confirm"] < n]
    assert audit_events(x, .005, full) == []


def test_release_ended_at_100_percent_without_reading_next_wave():
    event = dict(start=0, end=3, direction=1)
    a = np.array([100, 102, 101, 104, 1, 1000], dtype=float)
    assert release(a, event, 2) == dict(released=.25, remaining_pct=pytest.approx((104 / 101 - 1) * 100), active=True)
    for h in (3, 4, 10000):
        assert release(a, event, h) == dict(released=1., remaining_pct=0., active=False)
    # Same results with all subsequent data physically absent.
    assert release(a[:4], event, 10000) == release(a, event, 10000)


def test_downward_release_and_remaining_use_percent_of_observation_price():
    a = np.array([100., 98, 99, 96])
    e = dict(start=0, end=3, direction=-1)
    assert release(a, e, 1)["released"] == .5
    assert release(a, e, 1)["remaining_pct"] == pytest.approx((1 - 96 / 98) * 100)


def test_path_metrics_manual_drawdown_efficiency_and_first_hit():
    a = np.array([100., 102, 101, 104, 103])
    e = dict(start=0, end=3, confirm=4, direction=1)
    m = event_metrics(a, e, [1, 2, 5], [.25, .5, .75, .9])
    assert m["amplitude_pct"] == pytest.approx(4)
    assert m["duration_minutes"] == 3
    assert m["confirmation_delay_minutes"] == 1
    assert m["path_efficiency"] == pytest.approx(4 / 6)
    assert m["max_adverse_pct"] == pytest.approx(100 / 102)
    assert m["adverse_runs"] == 1
    assert m["first_50pct_minutes"] == 1  # first reach, not retained reach
    assert m["release_2m"] == .25  # release can fall back
    assert m["release_5m"] == 1


def test_fixed_window_efficiency_not_dependent_on_dc_threshold():
    x = np.array([100., 101, 100, 102])
    np.testing.assert_allclose(efficiency(x, 3), [.5])
    np.testing.assert_array_equal(efficiency(np.ones(10), 3), np.zeros(7))
    np.testing.assert_array_equal(efficiency(np.arange(10.), 3), np.ones(7))


def test_zero_days_and_count_vs_amplitude_weighted_duration():
    def ev(end, duration, amplitude):
        return dict(end=end, duration_minutes=duration, amplitude_pct=amplitude,
                    max_adverse_pct=.2, path_efficiency=.5,
                    first_25pct_minutes=5, first_50pct_minutes=10,
                    first_75pct_minutes=20, first_90pct_minutes=25)
    events = [ev(100, 480, 1), ev(1500, 481, 9)]
    result = describe(events, total_minutes=3 * 1440)
    assert result["under8h_fraction"] == .5
    assert result["amplitude_weighted_under8h"] == .1
    assert result["median_daily"] == 1
    assert result["active_day_fraction"] == pytest.approx(2 / 3)
    np.testing.assert_array_equal(daily_counts(events, 3), [1, 1, 0])
    assert longest_zero_days([0, 0, 1, 0, 0, 0]) == 3


def test_exact_threshold_and_reciprocal_price_direction():
    a = np.array([100., 100.5, 101, 100, 99, 100])
    events = identify(a, .005)
    assert events[0]["confirm"] == 3
    # Multiplying price units must leave all extrema/confirmations unchanged.
    assert events == identify(a * 1000, .005)


def test_requested_three_and_thirty_minute_aggregates_and_gap():
    a = np.array([[i * 60000, 100 + i, 102 + i, 99 + i, 101 + i, 1, 100] for i in range(61)])
    b = aggregate_minutes(a, 3)
    assert b.shape == (20, 7)
    np.testing.assert_array_equal(b[0], [0, 100, 104, 99, 103, 3, 300])
    assert aggregate_minutes(a, 30).shape == (2, 7)
    with pytest.raises(ValueError):
        aggregate_minutes(np.delete(a, 30, axis=0), 3)


def test_cumulative_and_exclusive_groups_share_event_ids_without_losing_boundary():
    from market_motion_v2.run import period_groups
    rows = [dict(event_id=str(i), direction=1, amplitude_pct=amp)
            for i, amp in enumerate([.5, 1., 2., 3., 5.])]
    groups = list(period_groups(rows))
    mutually_exclusive = [items for meta, items in groups
                          if meta["direction"] == "up" and meta["amplitude_type"] == "exclusive"]
    assert sorted(e["event_id"] for group in mutually_exclusive for e in group) == ["0", "1", "2", "3", "4"]
    cumulative = {meta["amplitude_group"]: len(items) for meta, items in groups
                  if meta["direction"] == "up" and meta["amplitude_type"] == "cumulative"}
    assert cumulative == {">=0.5%": 5, ">=1%": 4, ">=2%": 3, ">=3%": 2, ">=5%": 1}


def test_v2_loader_rejects_other_symbols_before_cache_access(tmp_path):
    from market_motion_v2.run import load
    with pytest.raises(ValueError, match="only four"):
        load("DOGEUSDT", tmp_path, True)
    assert not list(tmp_path.iterdir())
