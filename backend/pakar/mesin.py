"""Mesin inferensi forward chaining (runut maju).

Modul ini murni Python, tidak bergantung pada Django, supaya mudah diuji.

Alur: mulai dari fakta awal (gejala yang dipilih pasien), cari aturan yang
semua premisnya sudah terpenuhi, tambahkan kesimpulannya sebagai fakta baru,
dan ulangi sampai tidak ada aturan baru yang dapat dijalankan.
"""
from dataclasses import dataclass


@dataclass(frozen=True)
class Aturan:
    kode: str
    premis: frozenset      # kode fakta yang semuanya harus terpenuhi (AND)
    kesimpulan: str        # kode fakta antara (F..) atau penyakit (P..)


@dataclass(frozen=True)
class Langkah:
    iterasi: int
    aturan: str
    premis: tuple
    kesimpulan: str


def forward_chaining(fakta_awal, daftar_aturan):
    """Kembalikan (working_memory, jejak).

    working_memory: himpunan semua kode fakta yang terbukti.
    jejak: daftar Langkah sesuai urutan aturan dijalankan.
    """
    memori = set(fakta_awal)
    agenda = sorted(daftar_aturan, key=lambda r: r.kode)
    jejak = []
    iterasi = 0
    while True:
        iterasi += 1
        # Tahap pencocokan memakai keadaan memori di awal iterasi.
        cocok = [r for r in agenda if r.premis and r.premis <= memori]
        if not cocok:
            return memori, jejak
        for r in cocok:
            memori.add(r.kesimpulan)
            jejak.append(Langkah(iterasi, r.kode, tuple(sorted(r.premis)), r.kesimpulan))
        # Setiap aturan hanya dijalankan sekali, jadi perulangan pasti berhenti.
        dijalankan = {r.kode for r in cocok}
        agenda = [r for r in agenda if r.kode not in dijalankan]
