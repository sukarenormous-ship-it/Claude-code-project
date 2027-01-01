"""Every indicator against a plain loop written from its definition, and none may look at tomorrow."""
import numpy as np
import pytest

from codecraft import signals as S


@pytest.fixture(scope="module")
def m():
    rng = np.random.default_rng(5)
    close = 100 * np.exp(np.cumsum(rng.normal(0.0002, 0.012, 600)))
    return S.Market(np.arange(600) * 86400, close, close * (1 + rng.uniform(0, 0.01, 600)), close * (1 - rng.uniform(0, 0.01, 600)),
                    rng.lognormal(10, 0.6, 600))


def slow_ema(x, n):
    start = next(i for i, v in enumerate(x) if v == v)
    out = [np.nan] * len(x)
    out[start + n - 1] = sum(x[start:start + n]) / n                    # starts from the plain average, as charting sites do
    for i in range(start + n, len(x)):
        out[i] = out[i - 1] + (x[i] - out[i - 1]) * 2 / (n + 1)
    return np.array(out)


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=1e-9, equal_nan=True)


def test_ema(m):
    same(S.ema(m.close, 20), slow_ema(m.close, 20))
    assert np.isnan(S.ema(m.close, 20)[:19]).all() and S.ema(m.close, 20)[19] == pytest.approx(m.close[:20].mean())


def test_macd(m):
    line, signal = S.macd(m.close)
    want = slow_ema(m.close, 12) - slow_ema(m.close, 26)
    same(line, want)
    same(signal, slow_ema(want, 9))
    assert np.isnan(line[:25]).all() and np.isfinite(line[25]) and np.isnan(signal[:33]).all() and np.isfinite(signal[33])


def test_bollinger(m):
    middle, upper, lower = S.bollinger(m.close)
    for i in (19, 20, 300, 599):
        w = m.close[i - 19:i + 1]
        dev = (sum((v - w.mean()) ** 2 for v in w) / 20) ** 0.5
        assert (middle[i], upper[i], lower[i]) == pytest.approx((w.mean(), w.mean() + 2 * dev, w.mean() - 2 * dev))
    assert np.isnan(upper[:19]).all()


def test_stochastic(m):
    k, d = S.stochastic(m.high, m.low, m.close)
    raw = [np.nan] * 13 + [100 * (m.close[i] - min(m.low[i - 13:i + 1])) / (max(m.high[i - 13:i + 1]) - min(m.low[i - 13:i + 1]))
                           for i in range(13, 600)]
    want = np.array([np.nan] * 15 + [sum(raw[i - 2:i + 1]) / 3 for i in range(15, 600)])
    same(k, want)
    same(d, np.array([np.nan] * 17 + [sum(want[i - 2:i + 1]) / 3 for i in range(17, 600)]))
    flat = np.full(30, 5.0)
    assert S.stochastic(flat, flat, flat)[0][-1] == 50                  # nothing moved: in the middle, like RSI


def test_a_new_high_is_the_first_close_above_the_days_before():
    p = np.array([5, 4, 3, 5.5, 6, 5, 5, 6.5, 6.4, 6.6, 6.5])
    assert list(np.flatnonzero(S.new_high(p, 3))) == [3, 7, 9]          # day 4 is higher still, but the break was on day 3
    assert list(np.flatnonzero(S.new_low(-p, 3))) == [3, 7, 9]
    assert not S.new_high(np.full(10, 2.0), 3).any()


def test_unusual_volume_compares_with_the_days_before_it():
    v = np.array([10, 10, 10, 21, 10, 10, 30, 0, 0, 0, 5.0])
    assert list(np.flatnonzero(S.unusual_volume(v, 3, 2))) == [3, 6]    # after three days with no volume at all there is no usual


@pytest.mark.parametrize("name,value", [
    ("ema", lambda m: S.ema(m.close, 20)), ("macd", lambda m: np.array(S.macd(m.close))), ("bollinger", lambda m: np.array(S.bollinger(m.close))),
    ("stochastic", lambda m: np.array(S.stochastic(m.high, m.low, m.close))), ("new_high", lambda m: S.new_high(m.close, 50)),
    ("new_low", lambda m: S.new_low(m.close, 50)), ("unusual_volume", lambda m: S.unusual_volume(m.volume)),
    ("sma", lambda m: S.sma(m.close, 50)), ("rsi", lambda m: S.rsi(m.close))])
def test_tomorrow_never_changes_today(m, name, value):
    day = 400
    later = m._replace(**{k: np.r_[getattr(m, k)[:day + 1], getattr(m, k)[day + 1:] * 3] for k in ("close", "high", "low", "volume")})
    same(value(m)[..., :day + 1].astype(float), value(later)[..., :day + 1].astype(float))
