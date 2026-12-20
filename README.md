# Proyek Rekayasa Perangkat Lunak - SI-Budaya Malang

Sistem Informasi Dokumentasi dan Pelestarian Kebudayaan Malang.
![CI Pipeline Status](https://github.com/nollaeleujaan-lgtm/si-budaya-malang/actions/workflows/ci.yml/badge.svg)

## Deskripsi

Proyek ini dibuat untuk memenuhi Tugas 4
Mata Kuliah INF208 Rekayasa Perangkat Lunak.

## Identitas Kelompok

**Anggota Kelompok:**

1. Nola Novita Eleujaan (250403010032)
2. Maria Ina Gregoria Atarodang (250403010044)

## Teknologi

- Python
- SQLite
- Pytest
- Pytest-Cov
- Flake8
- GitHub Actions

## Cara Menjalankan Pengujian

Instal dependensi:

```bash
pip install -r requirements.txt
```

Jalankan unit test dan integration test:

```bash
pytest -v
```

Jalankan pengujian coverage:

```bash
pytest --cov=src --cov-branch --cov-fail-under=90
```

Jalankan pemeriksaan PEP-8:

```bash
flake8 src/ tests/ --max-line-length=88
```
