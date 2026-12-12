import numpy as np

def match_beats(r_times_s, ppg_times_s, min_delay_s, max_delay_s):
    pairs = []
    for r in r_times_s:
        candidates = ppg_times_s[(ppg_times_s >= r + min_delay_s) &
                                 (ppg_times_s <= r + max_delay_s)]
        if len(candidates) > 0:
            pairs.append((r, candidates[0]))
    best = {}
    for r, p in pairs:
        best[p] = r                     # R times are sorted, so the latest R overwrites
    pairs = [(r, p) for p, r in best.items()]

    pct_matched = 100 * len(pairs) / len(r_times_s) if len(r_times_s) > 0 else 0.0
    return np.array(pairs, dtype=float).reshape(-1, 2), pct_matched


def pulse_arrival_time(pairs):
    return (pairs[:, 1] - pairs[:, 0]) * 1000