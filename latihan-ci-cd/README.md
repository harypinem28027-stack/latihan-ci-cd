# Latihan CI/CD

Repository latihan automasi CI/CD oleh **Harry Emerson Pinem (E41250009)**.
Menggunakan Python 3.11, Ruff, Black, pytest, pytest-cov, pre-commit, dan GitHub Actions.

## Menjalankan Secara Lokal

```bash
python -m venv .venv
# Git Bash (Windows): source .venv/Scripts/activate
# PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install -r requirements.txt
pre-commit install
```

Jalankan pemeriksaan:

```bash
ruff check .
black --check .
pytest --cov=main --cov-report=term-missing --cov-fail-under=80
```

## CI di GitHub Actions

Workflow `.github/workflows/ci.yml` berjalan pada push ke `main` dan setiap pull
request ke `main`. Job `quality` menjalankan Ruff, Black, dan pytest dengan
coverage minimum 80%. Jika salah satu gagal, job menjadi gagal dan PR tidak
boleh digabung.

## Bukti Pengerjaan

Lihat [docs/SUBMISSION.md](docs/SUBMISSION.md).
