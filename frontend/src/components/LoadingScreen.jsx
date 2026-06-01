import { useEffect, useState } from "react";

const MESSAGES = [
  "Membaca teks CV…",
  "Menyamarkan data pribadi…",
  "Mengekstrak skill…",
  "Menghitung skor kecocokan…",
  "Menyusun rute…",
];

export default function LoadingScreen() {
  const [i, setI] = useState(0);

  useEffect(() => {
    const id = setInterval(() => setI((v) => (v + 1) % MESSAGES.length), 850);
    return () => clearInterval(id);
  }, []);

  return (
    <div className="loading-screen" role="status" aria-live="polite">
      <div className="loading-kicker">Career Line · Menghitung Rute</div>

      <div className="loading-track" aria-hidden="true">
        <span className="loading-node origin" />
        <span className="loading-train">
          <span className="loading-train-ring" />
          <span className="loading-train-bar" />
        </span>
        <span className="loading-node dest" />
      </div>

      <div className="loading-status">{MESSAGES[i]}</div>
    </div>
  );
}
