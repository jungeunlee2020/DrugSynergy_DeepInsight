# DrugSynergy DeepInsight

### Systematic Optimisation of DeepInsight Image Construction for Interpretable Anti-Cancer Drug Synergy Prediction

A computational research framework for investigating the impact of feature-to-image transformation strategies on the predictive performance, computational efficiency, and biological interpretability of anti-cancer drug synergy prediction.

Researcher: Jung-Eun Lee

Language: Python

Execution Environment: Google Colab / PyTorch


---

## 1. Overview

Drug combination therapy represents an important strategy in cancer treatment. However, accurately predicting synergistic interactions between anti-cancer drugs remains a challenging computational problem.

This project investigates how the construction of DeepInsight images from heterogeneous molecular and cellular features influences convolutional neural network performance in drug synergy prediction.

The framework systematically evaluates dimensionality reduction methods, image resolutions, feature collisions, computational efficiency, and biological interpretability within a unified experimental pipeline.

## 2. Research Objectives

- Investigate the effects of different feature-to-image mapping methods.
- Evaluate the influence of image resolution on predictive performance.
- Quantify the relationship between pixel collisions and prediction accuracy.
- Compare DeepInsight-CNN models against conventional machine learning and neural network baselines.
- Assess computational efficiency and GPU memory requirements.
- Identify biologically relevant features using Integrated Gradients.
- Investigate feature-group contributions through ablation experiments.
- Evaluate performance differences using paired statistical analyses.

## 3. Methodology

### 3.1. Data Sources

The research framework integrates publicly available molecular, pharmacological, and transcriptomic datasets.

| Data source | Description |
|---|---|
| NCI-ALMANAC | Anti-cancer drug combination screening and ComboScore measurements |
| NCI Chemical Data | Molecular structures and SMILES representations |
| CellMiner | NCI-60 cancer cell-line gene expression profiles |
| MSigDB Hallmark | Biological pathway gene sets |

### 3.2. Feature Engineering

Three major categories of molecular and cellular features are integrated.

| Feature category | Representation | Initial dimensions |
|---|---|---:|
| Drug A | Morgan fingerprint | 2,048 |
| Drug B | Morgan fingerprint | 2,048 |
| Gene expression | Variance-selected genes | 2,000 |
| Pathway activity | Hallmark ssGSEA scores | 50 |
| Total | Integrated feature vector | 6,146 |

The final feature dimensionality may vary following training-based feature filtering and preprocessing.

### 3.3. DeepInsight Image Construction

Three dimensionality reduction methods are investigated:

- Principal Component Analysis (PCA)
- t-distributed Stochastic Neighbor Embedding (t-SNE)
- Uniform Manifold Approximation and Projection (UMAP)

Each method is evaluated at four image resolutions:

- 32 × 32
- 64 × 64
- 128 × 128
- 224 × 224

Feature-to-pixel mappings are constructed exclusively from training data. When multiple features are assigned to the same pixel, their values are aggregated using the arithmetic mean.

### 3.4. Experimental Design

The factorial experiment consists of:

- 3 dimensionality reduction methods
- 4 image resolutions
- 2 evaluation protocols
- 5 independent training seeds

**Total: 120 DeepInsight-CNN training runs.**

The two evaluation protocols are:

1. Random train-validation-test split
2. Cell-line-disjoint train-validation-test split

The cell-line-disjoint protocol evaluates generalisation to previously unseen cancer cell lines.

### 3.5. Predictive Models

The following models are included in the comparative analysis:

- Random Forest
- XGBoost
- Fully Connected Neural Network (FCNN)
- Reference DeepInsight-CNN
- Validation-selected DeepInsight-CNN

Predictive performance is evaluated using:

- Root Mean Squared Error (RMSE)
- Mean Absolute Error (MAE)
- Pearson Correlation Coefficient (PCC)
- Coefficient of Determination (R²)

### 3.6. Computational Efficiency

Computational benchmarking evaluates:

- Training time per epoch
- Inference time per observation
- Peak GPU memory allocation
- Computational trade-offs across image resolutions

### 3.7. Biological Interpretability

Model interpretability is investigated using:

- Integrated Gradients
- Feature-level attribution scores
- Consensus gene importance rankings
- Attribution stability across training seeds
- Jaccard similarity
- Hallmark pathway enrichment analysis
- Feature-group ablation

### 3.8. Statistical Analysis

Statistical analyses include:

- Paired Wilcoxon signed-rank tests
- Holm multiple testing correction
- Rank-biserial correlation
- Spearman rank correlation
- LOESS smoothing

Statistical results are interpreted alongside effect sizes and the consistency of performance differences across training seeds.

## 4. Repository Structure

```text
DrugSynergy_DeepInsight/
├── README.md
├── requirements.txt
├── .gitignore
│
├── notebooks/
│   ├── 01_Data_Preparation.ipynb
│   ├── 02_Feature_Engineering.ipynb
│   ├── 03_DeepInsight_Transformation.ipynb
│   ├── 04_CNN_Training.ipynb
│   ├── 05_Factorial_Experiment.ipynb
│   ├── 06_Baseline_Comparison.ipynb
│   ├── 07_Computational_Benchmark.ipynb
│   ├── 08_Feature_Attribution.ipynb
│   ├── 09_Ablation_Study.ipynb
│   └── 10_Statistical_Analysis.ipynb
│
├── src/
│   ├── __init__.py
│   └── config.py
│
├── data/
│   └── README.md
│
└── results/
    ├── tables/
    └── figures/
```

Additional preprocessing files, reusable training modules, feature mappings, model checkpoints, and experimental outputs are generated during notebook execution.

## 5. Research Pipeline

| Notebook | Description |
|---|---|
| 01 — Data Preparation | Dataset loading, cleaning, identifier harmonisation, and integration |
| 02 — Feature Engineering | Molecular fingerprints, gene selection, pathway activity, and data splitting |
| 03 — DeepInsight Transformation | Feature embeddings, pixel mappings, and collision analysis |
| 04 — CNN Training | CNN architecture, training functions, and checkpoint management |
| 05 — Factorial Experiment | Systematic evaluation of 120 DeepInsight-CNN training runs |
| 06 — Baseline Comparison | Comparative evaluation against conventional predictive models |
| 07 — Computational Benchmark | Training time, inference latency, and GPU memory analysis |
| 08 — Feature Attribution | Integrated Gradients, attribution stability, and pathway enrichment |
| 09 — Ablation Study | Evaluation of molecular and cellular feature-group contributions |
| 10 — Statistical Analysis | Statistical comparisons, correlation analysis, and final research summaries |

## 6. Installation

### Requirements

- Python 3
- Google Colab
- Google Drive
- CUDA-compatible GPU recommended for model training

### Python Dependencies

The primary dependencies include:

- NumPy
- Pandas
- SciPy
- Scikit-learn
- PyTorch
- RDKit
- UMAP-learn
- XGBoost
- Captum
- GSEApy
- Statsmodels
- Matplotlib
- PyArrow
- Joblib

Install dependencies using:

```bash
pip install -r requirements.txt
```

The individual notebooks also include dependency installation cells for Google Colab execution.

## 7. Running the Experiments

The research pipeline is designed for sequential execution in Google Colab.

1. Download or clone this repository.
2. Open the notebooks in Google Colab.
3. Mount Google Drive.
4. Create the research workspace at:

```text
/content/drive/MyDrive/DrugSynergy_DeepInsight/
```

5. Download the required datasets and place them in the raw data directory.
6. Verify dataset filenames, column names, and input formats in Notebook 01.
7. Execute the notebooks sequentially from 01 to 10.
8. Enable a GPU runtime for computationally intensive training and attribution experiments.
9. Retrieve generated tables, figures, model checkpoints, and statistical summaries from the persistent workspace.

Completed training experiments are saved to Google Drive to support resumption following runtime interruptions.

## 8. Data Availability

The datasets used by this research framework are available through the following resources:

- [NCI-ALMANAC and CellMiner](https://discover.nci.nih.gov/cellminer/)
- [NCI Developmental Therapeutics Program](https://dtp.cancer.gov/)
- [Molecular Signatures Database (MSigDB)](https://www.gsea-msigdb.org/gsea/msigdb/)

Raw datasets are not redistributed within this repository. Users should obtain the original datasets directly from their respective providers and comply with applicable data usage and licensing requirements.

## 9. Reproducibility

The framework incorporates the following reproducibility measures:

- Fixed random seeds
- Training-only preprocessing and feature selection
- Training-only feature-to-pixel mapping
- Independent validation and test partitions
- Cell-line-disjoint evaluation
- Validation-based checkpoint selection
- Persistent model checkpoints
- Seed-level experimental results
- Dataset and research artifact checksums
- Automated generation of research tables and figures

The five model-training seeds are:

```text
11, 22, 33, 44, 55
```

Numerical results are generated directly from experimental outputs rather than hard-coded manuscript values.

## 10. Research Outputs

Upon successful execution, the pipeline is designed to generate:

- Predictive performance tables
- Pixel collision statistics
- Computational efficiency benchmarks
- Model training histories
- Model checkpoints
- Feature attribution rankings
- Hallmark pathway enrichment results
- Feature ablation results
- Statistical comparison tables
- Publication-quality figures
- Machine-readable research summaries
- Research artifact manifests

## 11. Associated Manuscript

Systematic Optimisation of DeepInsight Image Construction for Interpretable Anti-Cancer Drug Synergy Prediction

Jung-Eun Lee


---

DrugSynergy DeepInsight

Computational Drug Synergy Prediction · Deep Learning · Explainable AI · Cancer Bioinformatics