# dataplot  v0.2.0

A flexible data analysis & plotting framework for CSV, Excel, and Apple Numbers files.  
Works in the terminal, Jupyter notebooks, and as a Python library.

---

## Installation

```bash
# from local file
pip install dataplot_framework.tar.gz

# from GitHub
pip install "git+https://github.com/YOU/dataplot.git"

# with Plotly support
pip install "git+https://github.com/YOU/dataplot.git#egg=dataplot[plotly]"

# editable (for development)
git clone https://github.com/YOU/dataplot.git
cd dataplot
pip install -e ".[plotly]"
```

---

## Quick start

```python
from dataplot import plot

# interactive wizard – asks what to plot, saves a config at the end
plot("data.csv")

# replay a saved config
plot("data.csv", config="my_config.yaml")

# interactive Plotly version
from dataplot import interactive_plot
interactive_plot("data.csv", config="my_config.yaml")
```

From the terminal:
```bash
dataplot data.csv                          # wizard
dataplot data.csv -c config.yaml -s out.png
dataplot --info                            # full documentation
```

---

## Full documentation in the terminal

```python
import dataplot
dataplot.info()              # everything
dataplot.info("quickstart")
dataplot.info("transforms")
dataplot.info("anomaly")
dataplot.info("analysis")
dataplot.info("styles")
dataplot.info("cli")
dataplot.info("config")
```

Or from the CLI:
```bash
dataplot --info
dataplot --info anomaly
```

---

## Plot types

| Type | Description |
|---|---|
| `line` | Connected line (default) |
| `scatter` | Individual data points |
| `bar` | Vertical bars |
| `area` | Filled area under line |
| `step` | Staircase / digital signal |
| `histogram` | Distribution + normal curve overlay |
| `boxplot` | Median, quartiles, outliers |
| `violin` | Boxplot + kernel density shape |
| `heatmap` | Correlation matrix heatmap |
| `polar` | Radial / angle-based plot |
| `fft` | Frequency spectrum (FFT) |
| `subplot` | Each series in its own panel |

---

## Anomaly detection

```python
from dataplot.anomaly import detect

# single column – z-score
r = detect("sensors.csv", columns=["pressure"], method="zscore", threshold=3.0)

# multi-dimensional – ML-based
r = detect("sensors.csv", columns=["pressure", "temp", "flow"],
           method="isolation_forest", contamination=0.05)

r.summary()              # Rich table in terminal
r.plot()                 # visualise anomalies
r.plot(save="out.png")   # save plot
r.to_csv("flagged.csv")  # export flagged rows
r.report("report.pdf")   # full PDF report
```

**Available methods:**

| Method | Description | Multi-dim |
|---|---|---|
| `zscore` | N × standard deviations | ✓ |
| `iqr` | 1.5 × interquartile range | ✓ |
| `threshold` | Fixed high/low limits | ✓ |
| `rolling_std` | Local spike detection | ✓ |
| `isolation_forest` | ML-based, feature space | ✓ multi |
| `lof` | Local Outlier Factor | ✓ multi |
| `dbscan` | Cluster-based | ✓ multi |

---

## Analysis functions

```python
from dataplot.analysis import statistics, trend, peaks, fft, correlate, compare, batch

statistics("data.csv")                                  # summary table
trend("data.csv", "time", "speed", mode="linear")       # regression + R²
peaks("data.csv", "time", "pressure", prominence=0.1)   # peak detection
fft("data.csv", "vibration", sample_rate=1000.0)        # frequency spectrum
correlate("data.csv")                                   # correlation heatmap
compare(["run1.csv","run2.csv"], x="time", y="speed")   # overlay multiple files
batch("data/*.csv", config="cfg.yaml", save_dir="plots/") # batch plotting
```

---

## Transforms

| Name | Description |
|---|---|
| `normalize` | (x − min) / (max − min) → [0, 1] |
| `standardize` | z-score (mean=0, std=1) |
| `log` / `log10` | logarithm |
| `relative` | x / max(x) → peak-relative |
| `percent_change` | % change from first value |
| `cumulative` | cumulative sum |
| `moving_average` | rolling mean (window=5) |
| `seconds_to_min` | seconds → minutes |
| `min_to_seconds` | minutes → seconds |
| `invert` | negate x → −x |
| `abs` | absolute value |
| `diff` | first-order difference |

Add custom transforms:
```python
from dataplot.transform.transforms import register
import pandas as pd

@register("my_transform")
def my_transform(s: pd.Series, factor: float = 2.0) -> pd.Series:
    return s * factor
```

---

## Styles

| Style | Description |
|---|---|
| `clean` | White bg, thin grid (default) |
| `dark` | Dark bg, bright lines |
| `science` | Minimal, publication-ready, serif |
| `pastel` | Soft muted palette |
| `high_contrast` | Bold, colorblind-safe |
| `minimal` | No grid, no box |

---

## CLI reference

```
dataplot <source> [options]

positional:
  source              CSV / Excel / Numbers file

options:
  -c, --config FILE   YAML or JSON config
  -b, --backend       matplotlib (default) | plotly
  -s, --save FILE     output: .png  .pdf  .html

  --stats             print statistics
  --anomaly METHOD    run anomaly detection
  --columns COL ...   columns to use
  --threshold N       z-score threshold (default 3.0)
  --fft               frequency spectrum
  --correlate         correlation heatmap
  --report            generate PDF report
  --info [SECTION]    show documentation
```

---

## Project structure

```
dataplot/
├── dataplot/
│   ├── __init__.py         public API
│   ├── core.py             plot() / interactive_plot()
│   ├── config.py           PlotConfig + SeriesConfig
│   ├── cli.py              command-line interface
│   ├── io/loader.py        CSV / Excel / Numbers
│   ├── transform/          13 transforms + @register
│   ├── dialog/wizard.py    interactive wizard
│   ├── plot/               styles, dispatcher, mpl, plotly
│   ├── anomaly/            7 detection methods
│   ├── analysis/           stats, trend, peaks, FFT, compare, batch
│   ├── report/             PDF report generator
│   └── info/               Rich terminal documentation
├── tests/
├── examples/
├── pyproject.toml
└── README.md
```

---

## License

MIT
