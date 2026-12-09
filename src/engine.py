import heapq
from src.models import TiketLayanan
from src.privacy import PrivacyGuard
from src.scorer import UrgencyScorerAdapter


class SmartHelpdeskEngine:
    def __init__(self, scorer: UrgencyScorerAdapter):
        self.scorer = scorer
        self._tiket_map: dict[str, TiketLayanan] = {}
        self._priority_heap: list[tuple[int, int, TiketLayanan]] = []
        self._counter = 0

    def buat_tiket(self, id_tiket: str, pelapor: str, keluhan_mentah: str) -> TiketLayanan:
        # 1. Sensor PII sebelum diproses ke luar
        keluhan_aman = PrivacyGuard.mask_pii(keluhan_mentah)

        # 2. Hitung skor urgensi via Adapter
        skor, metode = self.scorer.hitung_urgensi(keluhan_aman)

        # 3. Buat objek OOP TiketLayanan
        tiket = TiketLayanan(id_tiket, pelapor, keluhan_aman, skor, metode)

        # 4. Simpan ke HashMap O(1) & Max-Heap O(log n)
        self._tiket_map[id_tiket] = tiket
        self._counter += 1
        heapq.heappush(self._priority_heap, (-tiket.skor_urgensi, self._counter, tiket))

        return tiket

    def cari_tiket_o1(self, id_tiket: str) -> TiketLayanan | None:
        return self._tiket_map.get(id_tiket)

    def ambil_tiket_terpenting(self) -> TiketLayanan | None:
        while self._priority_heap:
            _, _, tiket = heapq.heappop(self._priority_heap)
            if tiket.status == "OPEN":
                return tiket
        return None
