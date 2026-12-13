#!/usr/bin/env python3
"""Synthesize our own SFX library with ffmpeg + numpy (0 credits, no licensing questions).

Writes production/edit/sfx/*.wav (48 kHz stereo, peak about -3 dBFS). Everything here is generated
from oscillators and noise, so we own it outright. Re-run to regenerate; the output is deterministic.

    python3 production/edit/make_sfx.py
"""
from __future__ import annotations

import wave
from pathlib import Path

import numpy as np

SR = 48000
OUT = Path(__file__).resolve().parent / "sfx"
rng = np.random.default_rng(42)


def t(sec: float) -> np.ndarray:
    return np.arange(int(sec * SR)) / SR


def env(n: int, a: float, r: float) -> np.ndarray:
    """Attack/release envelope in seconds over n samples."""
    e = np.ones(n)
    na, nr = int(a * SR), int(r * SR)
    if na:
        e[:na] = np.linspace(0, 1, na)
    if nr:
        e[-nr:] *= np.linspace(1, 0, nr) ** 2
    return e


def lowpass(x: np.ndarray, cutoff: float | np.ndarray) -> np.ndarray:
    """One-pole lowpass; cutoff may vary per sample."""
    c = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    a = np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x)
    acc = 0.0
    for i in range(len(x)):
        acc = (1 - a[i]) * x[i] + a[i] * acc
        y[i] = acc
    return y


def highpass(x, cutoff):
    return x - lowpass(x, cutoff)


def save(name: str, left: np.ndarray, right: np.ndarray | None = None, peak_db: float = -3.0) -> None:
    right = left if right is None else right
    st = np.stack([left, right], 1)
    st = st / (np.abs(st).max() + 1e-9) * 10 ** (peak_db / 20)
    OUT.mkdir(exist_ok=True)
    with wave.open(str(OUT / f"{name}.wav"), "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((st * 32767).astype("<i2").tobytes())
    print(f"  sfx/{name}.wav  {len(left) / SR:.2f}s")


def alarm():
    """Spaceship red-alert klaxon: two-tone square wave, 4 cycles (loopable bed for the chase)."""
    x = t(4.0)
    f = np.where((x % 1.0) < 0.5, 660, 520)
    ph = 2 * np.pi * np.cumsum(f) / SR
    sq = np.sign(np.sin(ph)) * 0.6 + np.sin(ph * 2) * 0.2
    sq = lowpass(sq, 3500)
    gate = np.clip(np.sin(np.pi * (x % 0.5) / 0.5) * 3, 0, 1)
    save("alarm", sq * gate)


def whoosh():
    """Fast whoosh with a stereo pass-by: band-limited noise with a rising-then-falling cutoff."""
    x = t(0.9)
    n = rng.standard_normal(len(x))
    cut = 300 + 5000 * np.sin(np.pi * x / x[-1]) ** 2
    y = lowpass(highpass(n, 150), cut) * np.sin(np.pi * x / x[-1]) ** 1.5
    pan = np.linspace(0, 1, len(x))
    save("whoosh", y * (1 - pan * 0.7), y * (0.3 + pan * 0.7))


def boom():
    """Cinematic low hit: a pitched sine dropping 90 to 35 Hz, plus a noise transient and a long tail."""
    x = t(3.0)
    f = 35 + 55 * np.exp(-x * 6)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x * 1.6)
    click = lowpass(rng.standard_normal(len(x)), 1200) * np.exp(-x * 40) * 0.8
    save("boom", np.tanh((body + click) * 2.2))


def hatch():
    """Airlock hatch: a heavy clunk, then a pressurised hiss that decays."""
    x = t(2.5)
    clunk = np.sin(2 * np.pi * 70 * x) * np.exp(-x * 18) + lowpass(rng.standard_normal(len(x)), 600) * np.exp(-x * 25)
    hiss = highpass(rng.standard_normal(len(x)), 2500) * 0.35
    hiss *= np.clip((x - 0.15) * 20, 0, 1) * np.exp(-np.clip(x - 0.15, 0, None) * 1.3)
    save("hatch", clunk + hiss)


def rumble():
    """Rocket launch rumble: brown noise, low-passed, swelling up with a slow wobble."""
    x = t(8.0)
    brown = np.cumsum(rng.standard_normal(len(x)))
    brown = highpass(brown - brown.mean(), 20)
    y = lowpass(brown, 180 + 220 * (x / x[-1]))
    y *= (x / x[-1]) ** 0.7 * (1 + 0.15 * np.sin(2 * np.pi * 3.3 * x)) * env(len(x), 0.5, 1.0)
    crackle = highpass(rng.standard_normal(len(x)), 1500) * (rng.random(len(x)) > 0.995) * 0.5 * (x / x[-1])
    save("rumble", y + crackle, y * 0.95 + np.roll(crackle, 37))


def shutter():
    """Phone camera shutter: two quick filtered clicks."""
    x = t(0.35)
    y = np.zeros(len(x))
    for at, g in ((0.0, 1.0), (0.09, 0.7)):
        i = int(at * SR)
        n = int(0.03 * SR)
        burst = highpass(rng.standard_normal(n), 1800) * np.exp(-np.arange(n) / SR * 160) * g
        y[i:i + n] += burst
    save("shutter", y)


def beep():
    """Countdown beep (one per number in the 3-2-1 ad timer); a higher 'go' beep for the last."""
    for name, f, d in (("beep", 880, 0.12), ("beep_go", 1320, 0.25)):
        x = t(d + 0.05)
        save(name, np.sin(2 * np.pi * f * x) * env(len(x), 0.005, 0.06), peak_db=-6)


def keys_jingle():
    """Swarm of brass keys: many short inharmonic metallic pings at random times and pans."""
    x = t(2.5)
    L = np.zeros(len(x))
    R = np.zeros(len(x))
    for _ in range(160):
        at = rng.uniform(0, 2.2)
        i = int(at * SR)
        n = int(0.25 * SR)
        tt = np.arange(n) / SR
        f0 = rng.uniform(2500, 6500)
        ping = sum(np.sin(2 * np.pi * f0 * r * tt) * a for r, a in ((1, 1), (2.76, 0.5), (5.4, 0.25)))
        ping *= np.exp(-tt * rng.uniform(18, 40)) * rng.uniform(0.2, 1)
        p = rng.uniform(0, 1)
        m = min(n, len(x) - i)
        L[i:i + m] += ping[:m] * (1 - p)
        R[i:i + m] += ping[:m] * p
    shape = np.clip(x / 0.3, 0, 1) * np.clip((2.5 - x) / 0.4, 0, 1)
    save("keys_jingle", L * shape, R * shape)


def riser():
    """Tension riser into a cut: noise and a sine sweep climbing over 2 s."""
    x = t(2.0)
    f = 200 * (8 ** (x / x[-1]))
    tone = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.4
    noise = lowpass(rng.standard_normal(len(x)), 500 + 7000 * (x / x[-1]) ** 2) * 0.6
    save("riser", (tone + noise) * (x / x[-1]) ** 2 * env(len(x), 0.0, 0.03))


if __name__ == "__main__":
    print(f"writing to {OUT}")
    for fn in (alarm, whoosh, boom, hatch, rumble, shutter, beep, keys_jingle, riser):
        fn()
