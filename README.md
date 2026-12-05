# KaggleLab

Use the `research` Conda environment to download competition data, validate a baseline locally, and generate a submission CSV.

```bash
conda activate research
kaggle --version
```

If your shell can't find `conda` on this machine, run `source ~/miniconda3/etc/profile.d/conda.sh` first.

The environment in this workspace is ready. To install the tested project dependencies into another copy of `research`, run `python -m pip install -r requirements.txt` after activating it.

## Titanic

1. Join [Titanic on Kaggle](https://www.kaggle.com/competitions/titanic) and accept its rules.
2. Sign in with the [Kaggle CLI](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md#authentication) by running `kaggle auth login`.
3. Download the data and open the notebook from the repository root.

```bash
kaggle competitions download titanic -p titanic/data --unzip
jupyter lab titanic/baseline.ipynb
```

You can also download `train.csv` and `test.csv` from the [competition Data tab](https://www.kaggle.com/competitions/titanic/data) and place both in `titanic/data/`.

In JupyterLab, run all cells using the Python kernel from `research`. If you open the notebook in your IDE, select the `research` kernel there. The notebook reports accuracy on a stratified 20% validation split, then refits on all labeled data and writes `titanic/submissions/baseline.csv`. Upload that file with **Submit Predictions** on the competition page when you're ready. Running the final cell again replaces the generated CSV at that path.

Run [the XGBoost notebook](titanic/xgboost.ipynb) with the same kernel to compare validation accuracy on the same split. It writes `titanic/submissions/xgboost.csv`.

## Squares in Squares

[Squares in Squares](https://www.kaggle.com/competitions/squares-in-squares/overview) asks for compact, non-overlapping packings of unit squares. Open `squares-in-squares/baseline.ipynb` in the `research` kernel to generate and score an axis-aligned grid packing for all 1,000 puzzles. The notebook writes `squares-in-squares/submissions/grid.csv` and runs without a data download.

## Competition folders

Give each challenge its own folder at the project root, using the slug from its Kaggle URL. Keep code and notes in that folder, put downloads in `data/`, and write predictions to `submissions/`. Git ignores both subfolders.

```text
titanic/
├── baseline.ipynb
├── xgboost.ipynb
├── data/
└── submissions/
```
