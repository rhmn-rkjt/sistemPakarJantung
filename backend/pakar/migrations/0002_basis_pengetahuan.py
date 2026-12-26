"""Basis pengetahuan awal.

PENTING: aturan ini rancangan untuk pengembangan dan BELUM divalidasi pakar.
Validasikan dengan dokter spesialis jantung, lalu isi kolom sumber lewat menu Basis Pengetahuan.
"""
from django.db import migrations

# kode, nama, jenis, tanda_bahaya
FAKTA = [
    ('G01', 'Nyeri, rasa tertekan, atau rasa berat di dada', 'gejala', False),
    ('G02', 'Nyeri dada muncul saat aktivitas fisik atau emosi', 'gejala', False),
    ('G03', 'Nyeri dada mereda dalam beberapa menit setelah istirahat', 'gejala', False),
    ('G04', 'Nyeri dada muncul saat sedang istirahat', 'gejala', True),
    ('G05', 'Nyeri dada makin sering, makin berat, atau makin lama', 'gejala', True),
    ('G06', 'Nyeri dada berlangsung lebih dari 20 menit', 'gejala', True),
    ('G07', 'Nyeri menjalar ke lengan, bahu, leher, rahang, atau punggung', 'gejala', False),
    ('G08', 'Keringat dingin', 'gejala', False),
    ('G09', 'Mual atau muntah', 'gejala', False),
    ('G10', 'Sesak napas saat beraktivitas', 'gejala', False),
    ('G11', 'Sesak napas saat berbaring atau terbangun malam karena sesak', 'gejala', False),
    ('G12', 'Bengkak pada kaki atau pergelangan kaki', 'gejala', False),
    ('G13', 'Mudah lelah atau lemas', 'gejala', False),
    ('G14', 'Jantung berdebar', 'gejala', False),
    ('G15', 'Denyut terasa tidak teratur, terlalu cepat, atau terlalu lambat', 'gejala', False),
    ('G16', 'Pingsan atau hampir pingsan', 'gejala', True),
    ('G17', 'Nyeri dada tajam yang memberat saat menarik napas atau berbaring', 'gejala', False),
    ('G18', 'Nyeri dada berkurang saat duduk condong ke depan', 'gejala', False),
    ('G19', 'Sesak napas berat yang muncul tiba-tiba atau saat istirahat', 'gejala', True),
    ('F01', 'Nyeri dada khas iskemia', 'antara', False),
    ('F02', 'Gejala penyerta (keringat dingin atau mual)', 'antara', False),
    ('F03', 'Tanda penumpukan cairan', 'antara', False),
    ('F04', 'Gangguan irama jantung', 'antara', False),
    ('F05', 'Nyeri dada khas perikardium', 'antara', False),
    ('F06', 'Nyeri dada disertai keringat dingin atau mual', 'antara', True),
]

# kode, nama, icd10, istilah icd10, keterangan, saran, darurat
PENYAKIT = [
    ('P01', 'Angina pektoris stabil', 'I20.8', 'Other forms of angina pectoris',
     'Nyeri dada akibat kurangnya aliran darah ke otot jantung, biasanya saat aktivitas dan mereda dengan istirahat.',
     'Periksakan diri ke dokter dalam waktu dekat. Jika nyeri muncul saat istirahat atau tidak mereda, segera ke IGD.', False),
    ('P02', 'Angina pektoris tidak stabil', 'I20.0', 'Unstable angina',
     'Nyeri dada yang muncul saat istirahat atau makin berat, dan dapat mendahului serangan jantung.',
     'Segera ke IGD atau hubungi 119.', True),
    ('P03', 'Infark miokard akut (serangan jantung)', 'I21.9', 'Acute myocardial infarction, unspecified',
     'Kerusakan otot jantung karena aliran darah tersumbat.',
     'Segera hubungi 119 atau ke IGD. Jangan mengemudi sendiri.', True),
    ('P04', 'Gagal jantung', 'I50.9', 'Heart failure, unspecified',
     'Jantung tidak mampu memompa darah sesuai kebutuhan tubuh.',
     'Periksakan diri ke dokter secepatnya. Jika sesak memberat, segera ke IGD.', False),
    ('P05', 'Aritmia (gangguan irama jantung)', 'I49.9', 'Cardiac arrhythmia, unspecified',
     'Irama jantung tidak teratur, terlalu cepat, atau terlalu lambat.',
     'Periksakan diri ke dokter untuk rekam jantung (EKG). Jika disertai pingsan, segera ke IGD.', False),
    ('P06', 'Perikarditis akut', 'I30.9', 'Acute pericarditis, unspecified',
     'Peradangan pada selaput pembungkus jantung.',
     'Periksakan diri ke dokter hari ini, karena nyeri dada perlu dipastikan penyebabnya.', False),
]

# kode, premis, kesimpulan
ATURAN = [
    ('R01', ['G01', 'G02'], 'F01'),
    ('R02', ['G01', 'G07'], 'F01'),
    ('R03', ['G08'], 'F02'),
    ('R04', ['G09'], 'F02'),
    ('R05', ['G10', 'G11'], 'F03'),
    ('R06', ['G10', 'G12'], 'F03'),
    ('R07', ['G14', 'G15'], 'F04'),
    ('R08', ['G01', 'G17', 'G18'], 'F05'),
    ('R09', ['G01', 'F02'], 'F06'),
    ('R10', ['F01', 'G03'], 'P01'),
    ('R11', ['G01', 'G04'], 'P02'),
    ('R12', ['F01', 'G05'], 'P02'),
    ('R13', ['F01', 'G06'], 'P03'),
    ('R14', ['G06', 'F06'], 'P03'),
    ('R15', ['F03', 'G13'], 'P04'),
    ('R16', ['F03', 'G11', 'G12'], 'P04'),
    ('R17', ['F04'], 'P05'),
    ('R18', ['G14', 'G16'], 'P05'),
    ('R19', ['F05'], 'P06'),
]


def isi(apps, schema_editor):
    Fakta = apps.get_model('pakar', 'Fakta')
    Penyakit = apps.get_model('pakar', 'Penyakit')
    Aturan = apps.get_model('pakar', 'Aturan')
    f = {k: Fakta.objects.create(kode=k, nama=n, jenis=j, tanda_bahaya=b) for k, n, j, b in FAKTA}
    p = {k: Penyakit.objects.create(kode=k, nama=n, icd10=i, nama_icd10=ni, keterangan=ket, saran=s, darurat=d)
         for k, n, i, ni, ket, s, d in PENYAKIT}
    for kode, premis, hasil in ATURAN:
        a = Aturan.objects.create(kode=kode, ke_fakta=f.get(hasil), ke_penyakit=p.get(hasil))
        a.premis.set([f[k] for k in premis])


def kosongkan(apps, schema_editor):
    for nama in ('Aturan', 'Penyakit', 'Fakta'):
        apps.get_model('pakar', nama).objects.all().delete()


class Migration(migrations.Migration):
    dependencies = [('pakar', '0001_initial')]
    operations = [migrations.RunPython(isi, kosongkan)]
