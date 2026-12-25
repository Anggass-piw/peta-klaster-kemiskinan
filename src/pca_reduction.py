"""Reduksi dimensi PCA untuk visualisasi klaster kemiskinan."""
import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from kmeans_elbow import load_data, FEATURES, find_optimal_k, fit_kmeans


def pca_2d(df=None, k=None):
    if df is None:
        df = load_data()
    k = k or find_optimal_k(df)[1]
    clustered, model, scaler, profile = fit_kmeans(k, df)
    X = StandardScaler().fit_transform(df[FEATURES])
    pca = PCA(n_components=2, random_state=42)
    coords = pca.fit_transform(X)
    out = clustered.copy()
    out["pc1"] = coords[:, 0].round(3); out["pc2"] = coords[:, 1].round(3)
    loadings = pd.DataFrame(pca.components_.T, index=FEATURES, columns=["PC1", "PC2"]).round(3)
    return {"data": out, "explained_variance_ratio": [round(float(v), 3) for v in pca.explained_variance_ratio_],
            "loadings": loadings, "k": k, "profile": profile}


if __name__ == "__main__":
    r = pca_2d()
    print("variansi dijelaskan PC1+PC2:", sum(r["explained_variance_ratio"]))
    print(r["loadings"].to_string())
