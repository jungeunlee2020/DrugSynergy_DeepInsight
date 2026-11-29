
from pathlib import Path

# ============================================================
# Project paths
# ============================================================

PROJECT_ROOT = Path(__file__).resolve().parents[1]

DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
FEATURE_DIR = DATA_DIR / "features"

RESULTS_DIR = PROJECT_ROOT / "results"
TABLE_DIR = RESULTS_DIR / "tables"
FIGURE_DIR = RESULTS_DIR / "figures"
METRICS_DIR = RESULTS_DIR / "metrics"
PREDICTION_DIR = RESULTS_DIR / "predictions"
ATTRIBUTION_DIR = RESULTS_DIR / "attribution"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"


# ============================================================
# Dataset configuration
# ============================================================

TARGET_COLUMN = "ComboScore"

FINGERPRINT_RADIUS = 2
FINGERPRINT_BITS = 2048

N_GENES = 2000
N_PATHWAYS = 50

N_INPUT_FEATURES = (
    2 * FINGERPRINT_BITS
    + N_GENES
    + N_PATHWAYS
)


# ============================================================
# Evaluation protocols
# ============================================================

TRAIN_RATIO = 0.70
VAL_RATIO = 0.15
TEST_RATIO = 0.15

RANDOM_SPLIT_SEED = 37
CELL_LINE_SPLIT_SEED = 23

EVALUATION_PROTOCOLS = [
    "random",
    "cell_line_disjoint",
]

TRAINING_SEEDS = [11, 22, 33, 44, 55]


# ============================================================
# DeepInsight configuration
# ============================================================

IMAGE_RESOLUTIONS = [32, 64, 128, 224]

MAPPING_METHODS = [
    "pca",
    "tsne",
    "umap",
]

MAPPING_SEED = 42
PRELIMINARY_PCA_COMPONENTS = 50

PCA_PARAMS = {
    "n_components": 2,
    "svd_solver": "full",
    "whiten": False,
}

TSNE_PARAMS = {
    "n_components": 2,
    "perplexity": 30,
    "learning_rate": 200,
    "init": "pca",
    "max_iter": 1000,
    "random_state": MAPPING_SEED,
}

UMAP_PARAMS = {
    "n_components": 2,
    "n_neighbors": 15,
    "min_dist": 0.1,
    "metric": "euclidean",
    "random_state": MAPPING_SEED,
}

COLLISION_AGGREGATION = "mean"


# ============================================================
# CNN architecture
# ============================================================

INPUT_CHANNELS = 1
CONV_CHANNELS = [32, 64, 128]
KERNEL_SIZE = 3
POOL_SIZE = 2
DENSE_UNITS = 128
DROPOUT_RATE = 0.30


# ============================================================
# Training configuration
# ============================================================

LEARNING_RATE = 1e-3
BATCH_SIZE = 64
WEIGHT_DECAY = 1e-5

MAX_EPOCHS = 100
EARLY_STOPPING_PATIENCE = 10

LOSS_FUNCTION = "mse"
OPTIMIZER = "adam"

SELECTION_METRIC = "validation_rmse"


# ============================================================
# Baseline models
# ============================================================

REFERENCE_DEEPINSIGHT = {
    "resolution": 64,
    "mapping": "pca",
}

RF_PARAM_GRID = {
    "n_estimators": [300, 500],
    "max_features": ["sqrt", "log2"],
}

XGB_PARAM_GRID = {
    "max_depth": [4, 6],
    "learning_rate": [0.05, 0.10],
    "n_estimators": [300, 500],
}

XGB_FIXED_PARAMS = {
    "subsample": 0.8,
    "colsample_bytree": 0.8,
    "objective": "reg:squarederror",
}


# ============================================================
# Feature attribution
# ============================================================

IG_STEPS = 50
TOP_K_GENES = 100

STABILITY_CONFIGURATIONS = [
    (32, "pca"),
    (64, "tsne"),
    (64, "umap"),
    (128, "umap"),
    (224, "umap"),
]


# ============================================================
# Ablation study
# ============================================================

ABLATION_SETTINGS = {
    "full": ["drug", "gene", "pathway"],
    "without_drug": ["gene", "pathway"],
    "without_gene": ["drug", "pathway"],
    "without_pathway": ["drug", "gene"],
}


# ============================================================
# Statistical analysis
# ============================================================

SIGNIFICANCE_LEVEL = 0.05
FDR_THRESHOLD = 0.05

MULTIPLE_TEST_CORRECTION = "holm"
ENRICHMENT_CORRECTION = "fdr_bh"


# ============================================================
# Directory initialization
# ============================================================

def initialize_directories():
    directories = [
        RAW_DATA_DIR,
        PROCESSED_DATA_DIR,
        FEATURE_DIR,
        RESULTS_DIR,
        TABLE_DIR,
        FIGURE_DIR,
        METRICS_DIR,
        PREDICTION_DIR,
        ATTRIBUTION_DIR,
        CHECKPOINT_DIR,
    ]

    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
