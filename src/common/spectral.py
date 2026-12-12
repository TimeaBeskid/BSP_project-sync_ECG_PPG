import numpy as np
from scipy.interpolate import CubicSpline
from scipy.signal import detrend, welch, freqz
from scipy.linalg import solve_toeplitz
from scipy.integrate import trapezoid

FS_RESAMPLE = 4.0              # Hz, even grid for the interval series
LF_BAND = (0.04, 0.15)         # Hz, Task Force (1996)
HF_BAND = (0.15, 0.40)         # Hz, Task Force (1996)
AR_ORDER = 16


def resample_tachogram(peak_times, ibi_ms, keep, fs_r=FS_RESAMPLE):
    t = peak_times[1:][keep]
    x = ibi_ms[keep]
    t_even = np.arange(t[0], t[-1], 1 / fs_r)
    return t_even, CubicSpline(t, x)(t_even)


def welch_psd(x, fs_r=FS_RESAMPLE):
    x = detrend(x, type="linear")
    return welch(x, fs=fs_r, nperseg=int(64 * fs_r))


def ar_psd(x, order=AR_ORDER, fs_r=FS_RESAMPLE, n_freq=512):
    x = detrend(x, type="linear")
    r = np.correlate(x, x, mode="full")[len(x) - 1:] / len(x)
    a = solve_toeplitz(r[:order], r[1:order + 1])
    sigma2 = r[0] - np.dot(a, r[1:order + 1])
    f = np.linspace(0, fs_r / 2, n_freq)
    _, h = freqz([1.0], np.r_[1.0, -a], worN=f, fs=fs_r)
    return f, 2 * sigma2 / fs_r * np.abs(h) ** 2


def band_power(f, p, band):
    in_band = (f >= band[0]) & (f < band[1])
    return trapezoid(p[in_band], f[in_band])


def frequency_metrics(peak_times, ibi_ms, keep):
    _, x_even = resample_tachogram(peak_times, ibi_ms, keep)
    f_w, p_w = welch_psd(x_even)
    f_a, p_a = ar_psd(x_even)
    lf_w, hf_w = band_power(f_w, p_w, LF_BAND), band_power(f_w, p_w, HF_BAND)
    lf_a, hf_a = band_power(f_a, p_a, LF_BAND), band_power(f_a, p_a, HF_BAND)
    return {"LF": lf_w, "HF": hf_w, "LF_HF": lf_w / hf_w,
            "LF_AR": lf_a, "HF_AR": hf_a, "LF_HF_AR": lf_a / hf_a}