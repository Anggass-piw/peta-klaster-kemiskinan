"""Penentuan jumlah klaster optimal (elbow + silhouette) dan KMeans klaster kemiskinan."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["pdrb_per_capita_juta", "poverty_rate", "unemployment_rate", "education_index", "health_index"]


def load_data(path=ROOT / "data/pdrb_kemiskinan.csv"):
    return pd.read_csv(path)


def find_optimal_k(df=None, k_range=range(2, 8), seed=42):
    if df is None:
        df = load_data()
    X = StandardScaler().fit_transform(df[FEATURES])
    scores = []
    for k in k_range:
        model = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
        scores.append({"k": k, "inertia": round(float(model.inertia_), 2),
                       "silhouette": round(float(silhouette_score(X, model.labels_)), 4)})
    table = pd.DataFrame(scores)
    best_k = int(table.sort_values("silhouette", ascending=False)["k"].iloc[0])
    return table, best_k


def fit_kmeans(k=3, df=None, seed=42):
    if df is None:
        df = load_data()
    scaler = StandardScaler().fit(df[FEATURES])
    X = scaler.transform(df[FEATURES])
    model = KMeans(n_clusters=k, n_init=10, random_state=seed).fit(X)
    out = df.copy(); out["cluster"] = model.labels_
    profile = out.groupby("cluster")[FEATURES + ["poverty_rate"]].mean().round(2)
    profile = profile.sort_values("pdrb_per_capita_juta")
    labels = {}
    for rank, (cid, row) in enumerate(profile.iterrows()):
        labels[cid] = ["Klaster Rentan", "Klaster Berkembang", "Klaster Maju", "Klaster Sangat Maju"][min(rank, 3)]
    out["cluster_label"] = out["cluster"].map(labels)
    return out, model, scaler, profile.reset_index()


if __name__ == "__main__":
    table, best_k = find_optimal_k()
    print(table.to_string(index=False))
    print("k terbaik (silhouette):", best_k)
