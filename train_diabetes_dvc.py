# Experiment 5 - DVC Versioning

This folder is ready to open directly in VS Code.

## Project Structure
```text
mlops_exp5_dvc/
├── data/
├── models/
├── src/
│   └── train_diabetes_dvc.py
├── .gitignore
├── requirements.txt
├── repo_commands.md
├── run_exp5.bat
└── run_exp5.sh
```

## What this project does
- Creates a `data/diabetes.csv` dataset automatically
- Trains a Random Forest model
- Saves the model as `models/diabetes_model.pkl`
- Prepares both files to be tracked with DVC

## Run in VS Code

### Windows
Open the folder in VS Code and run:

```bash
pip install -r requirements.txt
python src/train_diabetes_dvc.py
```

Or double-click / run:

```bash
run_exp5.bat
```

### Mac / Linux
```bash
pip install -r requirements.txt
python src/train_diabetes_dvc.py
```

Or run:

```bash
bash run_exp5.sh
```

## After the script runs
Track dataset and model with DVC:

```bash
dvc init
dvc add data/diabetes.csv
dvc add models/diabetes_model.pkl
git add .dvc .dvcignore data/diabetes.csv.dvc models/diabetes_model.pkl.dvc .gitignore src/train_diabetes_dvc.py requirements.txt
git commit -m "Experiment 5: Add DVC tracking for diabetes dataset and model"
git push origin main
```

More detailed repository commands are in `repo_commands.md`.
