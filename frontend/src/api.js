const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

export async function analyzeCv(file, jobDescription) {
  const formData = new FormData();
  formData.append("cv_file", file);
  formData.append("job_description", jobDescription);

  const response = await fetch(`${API_BASE_URL}/analyze`, {
    method: "POST",
    body: formData,
  });

  const payload = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(payload.detail || "Analisis gagal. Coba cek file dan job description.");
  }

  return payload;
}

