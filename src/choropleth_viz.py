"""Peta klaster kemiskinan dan proyeksi PCA untuk publikasi."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from pca_reduction import pca_2d

ROOT = Path(__file__).resolve().parents[1]


def build_map(out=ROOT / "outputs/klaster_kemiskinan.png", csv_out=ROOT / "outputs/hasil_klaster.csv"):
    r = pca_2d()
    df = r["data"]
    out.parent.mkdir(exist_ok=True)
    df.to_csv(csv_out, index=False)
    colors = {"Klaster Rentan": "#c62828", "Klaster Berkembang": "#ef6c00", "Klaster Maju": "#66bb6a", "Klaster Sangat Maju": "#1565c0"}
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))
    for label, sub in df.groupby("cluster_label"):
        axes[0].scatter(sub["lon"], sub["lat"], s=sub["poverty_rate"] * 28, color=colors.get(label, "gray"),
                        alpha=0.75, edgecolor="black", linewidth=0.4, label=label)
    for _, row in df.iterrows():
        axes[0].annotate(row["province"], (row["lon"], row["lat"]), fontsize=6, textcoords="offset points", xytext=(4, 3))
    axes[0].set_title("Peta Klaster Kemiskinan (ukuran = poverty rate)"); axes[0].set_xlabel("Longitude"); axes[0].set_ylabel("Latitude")
    axes[0].legend(fontsize=7, loc="lower right"); axes[0].grid(alpha=0.3)
    for label, sub in df.groupby("cluster_label"):
        axes[1].scatter(sub["pc1"], sub["pc2"], s=60, color=colors.get(label, "gray"), alpha=0.8, edgecolor="black", linewidth=0.4, label=label)
    evr = r["explained_variance_ratio"]
    axes[1].set_xlabel(f"PC1 ({evr[0]*100:.1f}%)"); axes[1].set_ylabel(f"PC2 ({evr[1]*100:.1f}%)")
    axes[1].set_title("Proyeksi PCA 2D Klaster Wilayah"); axes[1].legend(fontsize=7); axes[1].grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out, csv_out, r


if __name__ == "__main__":
    out, csv_out, r = build_map()
    print("klaster:", r["data"]["cluster_label"].value_counts().to_dict())
    print("peta:", out); print("tabel:", csv_out)
