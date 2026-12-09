from datetime import datetime


class TiketLayanan:
    def __init__(self, id_tiket: str, pelapor: str, keluhan_aman: str, skor_urgensi: int, metode_skor: str):
        self.id_tiket = id_tiket
        self.pelapor = pelapor
        self.keluhan_aman = keluhan_aman  # Teks yang sudah di-masking PII-nya
        self.skor_urgensi = skor_urgensi  # Skala 1 - 100
        self.metode_skor = metode_skor    # "Gemini AI" atau "Fallback Lokal"
        self.status = "OPEN"
        self.waktu_buat = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def selesaikan(self):
        self.status = "RESOLVED"

    def __repr__(self):
        return (
            f"[{self.id_tiket}] Skor: {self.skor_urgensi}/100 ({self.metode_skor}) | "
            f"Status: {self.status} | Pelapor: {self.pelapor} | Keluhan: {self.keluhan_aman}"
        )
