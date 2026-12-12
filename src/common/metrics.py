import numpy as np

def intervals_from_peaks(peak_times_s):
    return np.diff(peak_times_s) * 1000

def artifact_mask(intervals_ms, low=300, high=2000, max_dev=0.25):
    in_range = (intervals_ms > low) & (intervals_ms < high)
    median = np.median(intervals_ms[in_range])
    close_to_median = np.abs(intervals_ms - median) < max_dev * median
    return in_range & close_to_median

def time_domain_metrics(intervals_ms, keep):
    good = intervals_ms[keep]
    successive = np.diff(intervals_ms)[keep[:-1] & keep[1:]]
    return {
        "meanNN": np.mean(good),
        "HR": 60000 / np.mean(good),
        "SDNN": np.std(good, ddof=1),
        "RMSSD": np.sqrt(np.mean(successive ** 2)),
        "pNN50": 100 * np.mean(np.abs(successive) > 50),
        "n_beats": len(good),
        "pct_rejected": 100 * (1 - np.mean(keep)),
    }