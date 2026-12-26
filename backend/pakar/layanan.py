"""Penghubung antara basis pengetahuan di database dan mesin inferensi."""
from .mesin import Aturan as AturanMesin
from .mesin import forward_chaining
from .models import Aturan, Fakta, Penyakit


def diagnosis(kode_gejala):
    """Jalankan forward chaining dan kembalikan data siap simpan (JSON)."""
    aturan = Aturan.objects.prefetch_related('premis').select_related('ke_fakta', 'ke_penyakit')
    rules = [
        AturanMesin(a.kode, frozenset(f.kode for f in a.premis.all()), a.kesimpulan.kode)
        for a in aturan if a.kesimpulan
    ]
    memori, jejak = forward_chaining(kode_gejala, rules)

    fakta = {f.kode: f for f in Fakta.objects.all()}
    penyakit = {p.kode: p for p in Penyakit.objects.all()}
    nama = {k: v.nama for k, v in {**fakta, **penyakit}.items()}

    hasil = [
        {
            'kode': p.kode, 'nama': p.nama, 'icd10': p.icd10, 'nama_icd10': p.nama_icd10,
            'keterangan': p.keterangan, 'saran': p.saran, 'darurat': p.darurat,
            'aturan': [l.aturan for l in jejak if l.kesimpulan == p.kode],
        }
        for p in penyakit.values() if p.kode in memori
    ]
    hasil.sort(key=lambda h: (not h['darurat'], h['kode']))   # yang darurat selalu paling atas
    return {
        'gejala': [{'kode': k, 'nama': nama[k]} for k in sorted(kode_gejala)],
        'jejak': [
            {
                'iterasi': l.iterasi, 'aturan': l.aturan,
                'premis': [{'kode': k, 'nama': nama[k]} for k in l.premis],
                'kesimpulan': {'kode': l.kesimpulan, 'nama': nama[l.kesimpulan]},
            } for l in jejak
        ],
        'hasil': hasil,
        'tanda_bahaya': [fakta[k].nama for k in sorted(memori) if k in fakta and fakta[k].tanda_bahaya],
    }
