# Summary: Non-destructive detection of pits in cherries using shortwave infrared hyperspectral transmission imaging

**Authors:** Naseeb Singh, Yuzhen Lu (Michigan State University)

## 1. Plain English Explanation

This paper solves a common problem in the food industry: figuring out if a cherry still has a pit (seed) inside after it has gone through a pitting machine. If a pit is left inside cherries used for jams or canned goods, it can be a choking or dental hazard for consumers and lowers the product's quality.

To fix this without destroying the cherry, the researchers built a special camera system. This system shines **Shortwave Infrared (SWIR) light** through the cherries. SWIR light is invisible to the human eye, but it easily passes through cherry flesh. 

- **If the pit is still inside:** The hard, dense pit blocks and scatters the light, making the cherry look darker to the infrared camera.
- **If the pit is gone:** More light passes straight through the hole left by the pit.

By feeding these different "light signatures" to an Artificial Intelligence (AI) program, the computer was able to correctly guess whether a cherry had a pit or not with **100% accuracy**. Best of all, it works instantly without needing to cut or touch the cherries.

---

## 2. Technical Summary

- **Technology & Equipment:** The researchers utilized Shortwave Infrared (SWIR) hyperspectral transmission imaging covering the extended near-infrared region (900–1700 nm). The physical setup involved directing collimated light upwards through the cherry (placed in 0° and 90° orientations relative to its stem-calyx axis) and capturing the transmitted light using a line-scanning hyperspectral camera.
- **Spectral Findings:** The greatest spectral gap between pitted and intact cherries was observed in the **1000–1100 nm** range. In this range, pitted cherries exhibited significantly higher transmittance because the dense, lignin-rich pit wasn't present to scatter the light. Above 1300 nm, strong water absorption washed out the signal differences between the two classes.
- **Data Optimization & Wavelength Selection:** To make the system viable and computationally efficient for high-speed industrial sorting lines, the researchers aimed to reduce the full 900–1700 nm spectrum down to a few key wavelengths. They applied multiple feature-selection algorithms:
  - **biPLS** (Backward Interval Partial Least Squares) to identify the most informative wavelength intervals.
  - **CARS** (Competitive Adaptive Reweighted Sampling) and **SPA** (Successive Projection Algorithm), followed by a **Genetic Algorithm (GA)**, to isolate the most critical individual wavelengths.
- **Machine Learning Results:** Using **Random Forest (RF)** and **Support Vector Machine (SVM)** classifiers, the models achieved a perfect **100% accuracy, precision, recall, and F1-score**. This flawless performance was achieved using:
  - Full-spectrum latent variables (via PLS-DA).
  - Specific wavelength intervals (e.g., 1007–1057 nm).
  - Isolated individual key wavelengths (1007, 1014, 1032, and 1236 nm).
- **Robustness:** The models were proven to be orientation-invariant, meaning they effectively classified the cherries regardless of horizontal orientation during imaging.

---

## 3. Reference Files in this Directory
- **`1-s2.0-S221242922502379X-main.pdf`**: The original research paper.
- **`extracted_text.txt`**: The raw text extracted from the PDF using the Python script.
- **`convert_pdf_to_text.py`**: The Python script used to extract the text.
- **`f1.jpg` to `f12.jpg`**: Figures from the paper:
  - `f1.jpg`: Shows cherry morphological dimensions and sphericity box plots for Attika and Regina cultivars.
  - `f2.jpg`: Illustrates the physical hyperspectral scanning apparatus (camera, lens, sample stage, and collimated light).
