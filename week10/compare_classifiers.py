import pandas as pd
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, make_scorer

# 1. Import all required classifiers
from sklearn.dummy import DummyClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import GaussianNB

# 2. Define the baseline model suite
# Distance/linear models are safely isolated in pipelines with scaling
models = {
    "Dummy": DummyClassifier(strategy="most_frequent"),
    "Decision Tree": DecisionTreeClassifier(random_state=RANDOM_STATE),
    "Gaussian NB": GaussianNB(),
    "KNN": make_pipeline(StandardScaler(), KNeighborsClassifier()),
    "Logistic Regression": make_pipeline(StandardScaler(), LogisticRegression(random_state=RANDOM_STATE))
}

# 3. Create identical, reproducible cross-validation folds
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)
folds = list(cv.split(X_dev, y_dev)) 

# 4. Set up the scoring metrics (with division-by-zero protection)
scoring = {
    "accuracy": "accuracy",
    "precision": make_scorer(precision_score, zero_division=0),
    "recall": make_scorer(recall_score, zero_division=0),
    "f1": make_scorer(f1_score, zero_division=0),
}

# 5. Execute evaluation loop
results = []
for name, candidate in models.items():
    scores = cross_validate(
        candidate, X_dev, y_dev, cv=folds, scoring=scoring, n_jobs=-1
    )
    
    row = {"model": name}
    for metric in scoring:
        values = scores[f"test_{metric}"]
        row[metric] = values.mean()
        row[f"{metric}_std"] = values.std(ddof=1)
    results.append(row)

# 6. Build, sort, and display the comparison table
comparison = pd.DataFrame(results).sort_values(
    ["f1", "model"], ascending=[False, True]
).reset_index(drop=True)

print(comparison.round(3).to_string(index=False))
