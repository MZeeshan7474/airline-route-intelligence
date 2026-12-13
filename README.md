# Capacity and competition aware machine learning for airline route passenger traffic forecasting and operational decision support

[![Publication](https://img.shields.io/badge/Springer%20Nature-Open%20Access-176b87)](https://doi.org/10.1007/s44163-026-02300-1) [![CC BY 4.0](https://img.shields.io/badge/Article-CC%20BY%204.0-green)](https://creativecommons.org/licenses/by/4.0/) ![XGBoost](https://img.shields.io/badge/XGBoost-Browser%20Inference-087F8C)

## Airline Intelligence & Operations Lab

An interactive research companion for carrier–route–month passenger traffic forecasting, utilization screening, capacity and competition analysis, and predictive uncertainty.

<p align="center">
  <a href="https://mzeeshan7474.github.io/airline-route-intelligence/">
    <img src="assets/simulation-preview.svg" alt="Airline Intelligence and Operations Lab dashboard illustration" width="100%">
  </a>
</p>
<p align="center">
  <a href="https://mzeeshan7474.github.io/airline-route-intelligence/">
    <img src="https://img.shields.io/badge/%E2%96%B6%20Open%20the%20full%20interactive%20HTML%20simulation-087F8C?style=for-the-badge" alt="Open the full interactive HTML simulation">
  </a>
</p>

## Selected published research figures

Seven original figures from the [published article](https://doi.org/10.1007/s44163-026-02300-1), showing the actual BTS research findings rather than synthetic simulation outputs.

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig1_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig1_HTML.png" alt="Figure 1: Monthly passenger traffic" width="85%"></a></p>
<p align="center"><strong>Figure 1.</strong> Monthly passenger traffic.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig3_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig3_HTML.png" alt="Figure 3: Training-only feature importance" width="85%"></a></p>
<p align="center"><strong>Figure 3.</strong> Training-only feature importance.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig4_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig4_HTML.png" alt="Figure 4: Out-of-sample model comparison" width="85%"></a></p>
<p align="center"><strong>Figure 4.</strong> Out-of-sample model comparison.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig5_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig5_HTML.png" alt="Figure 5: Actual and predicted traffic across six directional routes" width="85%"></a></p>
<p align="center"><strong>Figure 5.</strong> Actual and predicted traffic across six directional routes.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig7_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig7_HTML.png" alt="Figure 7: Actual and predicted load factor" width="85%"></a></p>
<p align="center"><strong>Figure 7.</strong> Actual and predicted load factor.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig8_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig8_HTML.png" alt="Figure 8: Utilization-state confusion matrix" width="85%"></a></p>
<p align="center"><strong>Figure 8.</strong> Utilization-state confusion matrix. Legacy axis labels correspond to low, moderate and high utilization.</p>

<p align="center"><a href="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig14_HTML.png"><img src="https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs44163-026-02300-1/MediaObjects/44163_2026_2300_Fig14_HTML.png" alt="Figure 14: Common-sample multi-horizon evaluation" width="85%"></a></p>
<p align="center"><strong>Figure 14.</strong> Common-sample multi-horizon evaluation.</p>

*Source: Younas, M.Z. and Younas, M.R. (2026), Discover Artificial Intelligence, 6, 1660. [DOI: 10.1007/s44163-026-02300-1](https://doi.org/10.1007/s44163-026-02300-1). Original images reproduced without modification under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Images are hosted by Springer Nature; select a figure to view it at full size.*

## Interactive features

- Animated network of 12 directional routes with three synthetic competing carriers.
- Live browser-based inference with 140 independently trained XGBoost trees.
- Current-month passenger, seat, departure and rival-capacity scenario controls.
- Next-month seat scenario and utilization screening, with 90% and 95% synthetic prediction intervals.
- Historical replay, persistence and seasonal benchmark comparisons.
- Co-airport market-share and concentration illustrations.
- Interactive published-results modules.

The standalone HTML uses synthetic monthly route records, a separately trained XGBoost model, and synthetic chronological calibration/test data. It is not the original BTS-trained model. Published results are displayed separately. Next-month scenario seats are used only for arithmetic utilization screening, not as a predictor. The map is schematic.

## Published research results

| Metric | Published result |
|---|---:|
| Modeling observations | 1,388,451 |
| Eligible carrier–route combinations | 22,713 |
| Directional routes | 10,400 |
| Primary one-month test observations | 222,218 |
| XGBoost passenger WMAPE | 11.91% |
| XGBoost passenger RMSE | 1,434.92 passengers |
| XGBoost passenger R² | 0.9742 |
| Relative WMAPE improvement over last-month naive | 16.72% |
| Load-factor WMAPE | 8.37% |
| Load-factor R² | 0.8309 |
| Leading utilization-state accuracy | 73.37% |
| Leading utilization-state macro-F1 | 0.7413 |
| Nominal 90% interval empirical coverage | 89.58% |
| Nominal 95% interval empirical coverage | 94.79% |

The framework forecasts realized passenger traffic conditional on continued route operation, not unconstrained demand. Capacity is the dominant additional predictor family; competition offers smaller task-specific gains. Prediction intervals exhibit segment-specific calibration differences.

## Repository contents

| File | Purpose |
|---|---|
| `index.html` | Complete browser application |
| `template.html` | Editable interface and browser inference code |
| `model-data.json` | Portable trained trees, synthetic records and evaluation results |
| `train_demo.py` | Reproducible synthetic data generation and training |
| `build.py` | Assemble standalone HTML |
| `requirements.txt` | Python dependencies |
| `assets/simulation-preview.svg` | Original dashboard illustration |
| `CITATION.cff` | Citation metadata |

## Rebuild

```bash
python -m pip install -r requirements.txt
python train_demo.py
python build.py
```

The training script generates reproducible synthetic records (seed 42), fits a 140-tree XGBoost model with a chronological split, exports browser-compatible tree nodes and checks numerical agreement against Python inference. The 2023 calibration and 2024–February 2026 test data are synthetic, not the published dataset.

## Cite this article

Younas, M.Z., Younas, M.R. Capacity and competition aware machine learning for airline route passenger traffic forecasting and operational decision support. *Discov Artif Intell* **6**, 1660 (2026).

**Paper link (DOI):** [https://doi.org/10.1007/s44163-026-02300-1](https://doi.org/10.1007/s44163-026-02300-1)

Published October 27, 2026. Article licensed under CC BY 4.0. The seven selected published figures are displayed unchanged in this README; the interactive interface and synthetic model are independent research companion materials.
