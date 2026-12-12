# Synchronized ECG and PPG Signal Analysis for Heart Rate Variability Assessment Under Stress and Resting Conditions

## Dataset

Li, S. *A dataset of simultaneous collected ECG and PPG signals.* Mendeley Data, V1, 2026.
DOI: [10.17632/pz2zzr8vhm.1](https://data.mendeley.com/datasets/pz2zzr8vhm/1). License: CC BY 4.0.

- 148 subjects × 3 states, 250 Hz, single-lead ECG (lead I) + red and infrared PPG
- File naming: `XXX_s.csv` (XXX = subject ID, s = state 1/2/3)
- State 1 = seated rest, state 2 = recovery after light exercise, state 3 = recovery after moderate exercise

The data is **not** stored in this repository (about 1.7 GB). To run the notebooks:

1. Open the dataset page: https://data.mendeley.com/datasets/pz2zzr8vhm/1
2. Click **Download All** and unzip the downloaded file.
3. Copy the contents into the `data/` folder of this repository, so that it looks like this:

```
data/
├── Raw_Data/          001_1.csv, 001_2.csv, ... (444 files)
├── Filtered_Data/     001_1.csv, 001_2.csv, ... (444 files)
├── information.csv
└── README.txt
```

## Repository structure

```
ecg-ppg-hrv/
├── data/                          dataset (not included, see Dataset)
│   ├── Raw_Data/                  raw ECG and PPG recordings (XXX_s.csv)
│   ├── Filtered_Data/             signals filtered by the manufacturer's software
│   ├── information.csv            participant characteristics
│   └── README.txt                 description of the dataset
├── src/
│   └── common/                    shared code, used by all notebooks
│       ├── metrics.py             beat-to-beat intervals, artefact rejection, time-domain HRV metrics
│       ├── spectral.py            resampling of the interval series, Welch and AR spectra, LF/HF band powers
│       └── sync.py                ECG–PPG beat matching and pulse arrival time (PAT)
├── notebooks/
│   ├── ppg_exploration.ipynb      PPG: channel choice, filtering, peak detection, PRV metrics
│   ├── ecg_exploration.ipynb      ECG: filtering, Pan–Tompkins beat detection, HRV metrics
│   └── joint_analysis.ipynb       beat matching, PAT, statistics, agreement of the two signals
├── results/
│   ├── ppg_prv_features.csv       PRV metrics for every recording
│   ├── ppg_peaks.csv              PPG peak times
│   ├── ecg_hrv_features.csv       HRV metrics for every recording
│   ├── ecg_peaks.csv              ECG peak times
│   ├── state_comparison_stats.csv Friedman and Wilcoxon test results
│   └── figures/                   figures used in the report
├── report/                        final report
├── requirements.txt               Python packages
└── README.md
```

## How to run

Install the required packages:

```bash
pip install -r requirements.txt
```

Then run the notebooks in this order, because each one uses the results of the previous ones:

1. `ppg_exploration.ipynb`
2. `ecg_exploration.ipynb`
3. `joint_analysis.ipynb`