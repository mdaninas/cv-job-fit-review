# CareerFit

Aplikasi sederhana untuk mengecek kecocokan CV dengan deskripsi pekerjaan.

User upload CV dalam bentuk PDF, lalu paste deskripsi pekerjaan. Aplikasi akan menampilkan skor kecocokan, skill yang sudah sesuai, skill yang masih kurang, preview CV yang sudah disamarkan, dan laporan yang bisa diunduh.

## Fitur

- Upload CV PDF
- Input deskripsi pekerjaan
- Preview CV dengan data kontak disamarkan
- Skor kecocokan CV
- Daftar skill cocok dan skill gap
- Rekomendasi belajar
- Download hasil review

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

Buka aplikasi di:

```bash
http://localhost:5173
```

## Catatan

Aplikasi ini tidak menyimpan CV secara permanen. File hanya diproses saat user melakukan review.

