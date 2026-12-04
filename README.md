# KaggleLab

Use the `research` Conda environment to download competition data, validate a baseline locally, and generate a submission CSV.

```bash
conda activate research
kaggle --version
```

If your shell can't find `conda` on this machine, run `source ~/miniconda3/etc/profile.d/conda.sh` first.

The environment in this workspace is ready. To install the tested project dependencies into another copy of `research`, run `python -m pip install -r requirements.txt` after activating it.

## First competition

1. Join [Titanic on Kaggle](https://www.kaggle.com/competitions/titanic) and accept its rules.
2. Sign in with the [Kaggle CLI](https://github.com/Kaggle/kaggle-cli/blob/main/docs/README.md#authentication) by running `kaggle auth login`.
3. Run these commands from the repository root.

```bash
kaggle competitions download titanic -p data/titanic --unzip
python competitions/titanic/baseline.py
```

You can also download `train.csv` and `test.csv` from the [competition Data tab](https://www.kaggle.com/competitions/titanic/data) and place both in `data/titanic/`.

The script reports accuracy on a stratified 20% validation split, then refits on all labeled data and writes `submissions/titanic/baseline.csv`. Upload that file with **Submit Predictions** on the competition page when you're ready. Rerunning the script replaces the generated CSV at that path.

For another competition, put its code in `competitions/<slug>/`, its downloaded data in `data/<slug>/`, and its generated submissions in `submissions/<slug>/`. Git ignores the data and submission directories.
