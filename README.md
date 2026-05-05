# CareerFit

CareerFit is a small full-stack project I built to review how well a CV matches a job description.

The idea is simple: upload a CV in PDF format, paste a job description, then the app gives a match score, matched skills, missing skills, a masked CV preview, and a downloadable review report.

I wanted this project to stay lightweight and privacy-friendly, so it does not store uploaded CV files permanently.

## Features

- Upload CV in PDF format
- Paste job description
- Mask common personal information from the CV preview
- Show CV match score
- Show matched skills and missing skills
- Give simple learning recommendations
- Download review result

## Tech Stack

- React
- Vite
- FastAPI
- PyMuPDF
- scikit-learn

## How to Run

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open the app:

```bash
http://localhost:5173
```

---

# CareerFit

CareerFit adalah project full-stack sederhana yang saya buat untuk mengecek kecocokan CV dengan deskripsi pekerjaan.

Alurnya cukup langsung: user upload CV dalam format PDF, lalu paste deskripsi pekerjaan. Setelah itu aplikasi akan menampilkan skor kecocokan, skill yang cocok, skill yang masih kurang, preview CV yang sudah disamarkan, dan hasil review yang bisa diunduh.

Saya buat project ini tetap ringan dan lebih aman untuk data pribadi, jadi file CV tidak disimpan secara permanen.

## Fitur

- Upload CV PDF
- Input deskripsi pekerjaan
- Menyamarkan informasi pribadi umum dari preview CV
- Menampilkan skor kecocokan CV
- Menampilkan skill yang cocok dan skill gap
- Memberikan rekomendasi belajar sederhana
- Download hasil review

## Teknologi

- React
- Vite
- FastAPI
- PyMuPDF
- scikit-learn

## Cara Menjalankan

Backend:

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Buka aplikasi:

```bash
http://localhost:5173
```

## Author

Muhammad Dani Nasution

LinkedIn: muhammad-dani-nasution  
Instagram: @danasty29

