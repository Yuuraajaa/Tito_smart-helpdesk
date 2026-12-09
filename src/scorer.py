import os
import re
from abc import ABC, abstractmethod


class UrgencyScorerAdapter(ABC):
    @abstractmethod
    def hitung_urgensi(self, teks_aman: str) -> tuple[int, str]:
        """Mengembalikan tuple (skor_1_sampai_100, nama_metode)."""
        pass


class LocalKeywordScorer(UrgencyScorerAdapter):
    """Fallback lokal jika API gagal, offline, atau kuota habis."""

    BOBOT_KATA = {
        "server down": 95,
        "mati total": 95,
        "kebocoran data": 90,
        "gagal bayar": 85,
        "transaksi gagal": 85,
        "error": 75,
        "crash": 75,
        "bug": 60,
        "lemot": 50,
        "lupa password": 40,
    }

    def hitung_urgensi(self, teks_aman: str) -> tuple[int, str]:
        teks_lower = teks_aman.lower()
        skor_tertinggi = 25

        for kata, skor in self.BOBOT_KATA.items():
            if kata in teks_lower and skor > skor_tertinggi:
                skor_tertinggi = skor

        return skor_tertinggi, "Fallback Lokal"


class GeminiScorerAdapter(UrgencyScorerAdapter):
    """Adapter utama ke Gemini API dengan ketahanan try/except."""

    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        self.fallback = LocalKeywordScorer()

    def hitung_urgensi(self, teks_aman: str) -> tuple[int, str]:
        try:
            if not self.api_key:
                raise ValueError("GEMINI_API_KEY tidak tersedia.")

            from google import genai

            client = genai.Client(api_key=self.api_key)
            prompt = (
                "Nilai tingkat urgensi tiket helpdesk IT berikut dari skala 1 sampai 100 "
                "(100 = sangat kritis/sistem lumpuh, 1 = pertanyaan ringan). "
                "Balas HANYA dengan satu angka bulat saja tanpa teks tambahan.\n\n"
                f"Keluhan: {teks_aman}"
            )

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )

            angka_match = re.search(r"\b(100|[1-9][0-9]|[1-9])\b", response.text.strip())
            if not angka_match:
                raise ValueError(f"Format respons AI tidak valid: {response.text}")

            return int(angka_match.group(1)), "Gemini AI"

        except Exception:
            return self.fallback.hitung_urgensi(teks_aman)
