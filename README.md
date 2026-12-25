# peta-klaster-kemiskinan

Pemetaan klaster kemiskinan provinsi: pemilihan k dengan elbow dan silhouette, KMeans, reduksi PCA 2D, peta gelembung, dan tabel klaster.

## Struktur Proyek

```
peta-klaster-kemiskinan/
├── .gitignore
├── requirements.txt
├── data/
│   ├── pdrb_kemiskinan.csv
├── outputs/
├── src/
│   ├── choropleth_viz.py
│   ├── kmeans_elbow.py
│   ├── pca_reduction.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/kmeans_elbow.py
python src/pca_reduction.py
python src/choropleth_viz.py
```

Peta dan tabel tersimpan di `outputs/`.

## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT
