from django.contrib.auth.models import User
from django.test import SimpleTestCase, TestCase
from rest_framework.test import APIClient

from akun.models import Masukan, Profil

from .layanan import diagnosis
from .mesin import Aturan as AturanMesin
from .mesin import forward_chaining
from .models import Aturan, Fakta, Konsultasi, Penyakit

SANDI = 'Rahasia-Kuat-77'


class MesinTest(SimpleTestCase):
    def test_berantai(self):
        aturan = [AturanMesin('R2', frozenset({'F1', 'G3'}), 'P1'), AturanMesin('R1', frozenset({'G1', 'G2'}), 'F1')]
        memori, jejak = forward_chaining({'G1', 'G2', 'G3'}, aturan)
        self.assertIn('P1', memori)
        self.assertEqual([(l.iterasi, l.aturan) for l in jejak], [(1, 'R1'), (2, 'R2')])

    def test_premis_kurang(self):
        self.assertEqual(forward_chaining({'G1'}, [AturanMesin('R1', frozenset({'G1', 'G2'}), 'P1')]), ({'G1'}, []))

    def test_aturan_melingkar_berhenti(self):
        aturan = [AturanMesin('R1', frozenset({'A'}), 'B'), AturanMesin('R2', frozenset({'B'}), 'A')]
        self.assertEqual(forward_chaining({'A'}, aturan)[0], {'A', 'B'})


class PengetahuanTest(TestCase):
    def kode(self, *gejala):
        return [h['icd10'] for h in diagnosis(gejala)['hasil']]

    def test_setiap_penyakit_dapat_dicapai(self):
        for gejala, icd in [(('G01', 'G02', 'G03'), 'I20.8'), (('G01', 'G04'), 'I20.0'),
                            (('G01', 'G07', 'G06'), 'I21.9'), (('G01', 'G06', 'G08'), 'I21.9'),
                            (('G10', 'G11', 'G13'), 'I50.9'), (('G14', 'G15'), 'I49.9'),
                            (('G01', 'G17', 'G18'), 'I30.9')]:
            self.assertIn(icd, self.kode(*gejala), gejala)

    def test_darurat_ditampilkan_pertama(self):
        self.assertEqual(self.kode('G01', 'G02', 'G03', 'G05')[0], 'I20.0')

    def test_tanda_bahaya_tanpa_diagnosis(self):
        d = diagnosis(['G19'])
        self.assertEqual(d['hasil'], [])
        self.assertTrue(d['tanda_bahaya'])


class ApiTest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.p1 = self.profil('p1')
        self.p2 = self.profil('p2')
        self.d1 = self.profil('d1', 'dokter', 'madiun', True)
        self.profil('d2', 'dokter', 'Surabaya', True)
        self.profil('d3', 'dokter', 'Madiun', False)
        User.objects.create_superuser('adm', password=SANDI)

    def profil(self, nama, peran='pasien', kota='Madiun', disetujui=False):
        user = User.objects.create_user(nama, email=f'{nama}@contoh.test', password=SANDI)
        return Profil.objects.create(user=user, peran=peran, kota=kota, kontak='1', disetujui=disetujui)

    def masuk(self, nama):
        self.client.logout()
        self.assertTrue(self.client.login(username=nama, password=SANDI))

    def konsultasi(self, **ubah):
        self.masuk('p1')
        return self.client.post('/api/konsultasi/', {'gejala': ['G01', 'G02', 'G03'], 'persetujuan': True, **ubah}, 'json')

    def test_konsultasi_dan_verifikasi(self):
        r = self.konsultasi()
        self.assertEqual((r.status_code, r.data['hasil'][0]['icd10'], r.data['belum_divalidasi']), (201, 'I20.8', True))
        url = f"/api/konsultasi/{r.data['id']}/"
        isi = {'diagnosis_dokter': 'Angina stabil', 'icd10_dokter': 'I20.8'}
        self.assertEqual(self.client.post(url + 'verifikasi/', isi, 'json').status_code, 403)   # pasien
        self.masuk('d1')
        self.assertEqual(self.client.post(url + 'verifikasi/', {**isi, 'icd10_dokter': 'x'}, 'json').status_code, 400)
        r = self.client.post(url + 'verifikasi/', isi, 'json')
        self.assertEqual((r.status_code, r.data['status'], r.data['nama_verifikator']), (200, 'diverifikasi', 'd1'))
        self.assertEqual(self.client.delete(url).status_code, 403)

    def test_masukan_konsultasi_tidak_sah(self):
        self.assertEqual(self.konsultasi(persetujuan=False).status_code, 400)
        self.assertEqual(self.konsultasi(gejala=[]).status_code, 400)
        self.assertEqual(self.konsultasi(gejala=['F01']).status_code, 400)
        self.assertEqual(Konsultasi.objects.count(), 0)

    def test_data_kesehatan_terbatas(self):
        url = f"/api/konsultasi/{self.konsultasi().data['id']}/"
        for nama, kode in (('p2', 404), ('d2', 404), ('d3', 403), ('adm', 403), ('d1', 200)):
            self.masuk(nama)
            self.assertEqual(self.client.get(url).status_code, kode, nama)
        self.client.logout()
        self.assertEqual(self.client.get(url).status_code, 403)
        self.masuk('p1')
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_menu_admin_tertutup(self):
        for nama in ('p1', 'd1'):
            self.masuk(nama)
            for u in ('dokter', 'pasien', 'masukan', 'fakta', 'penyakit', 'aturan', 'ringkasan'):
                self.assertEqual(self.client.get(f'/api/{u}/').status_code, 403, u)
        self.masuk('adm')
        for u in ('dokter', 'pasien', 'masukan', 'fakta', 'penyakit', 'aturan', 'ringkasan'):
            self.assertEqual(self.client.get(f'/api/{u}/').status_code, 200, u)

    def test_masuk_memerlukan_csrf(self):
        c = APIClient(enforce_csrf_checks=True)
        isi = {'username': 'p1', 'password': SANDI}
        self.assertEqual(c.post('/api/masuk/', isi, 'json').status_code, 403)
        self.assertIsNone(c.get('/api/saya/').data['akun'])
        token = {'HTTP_X_CSRFTOKEN': c.cookies['csrftoken'].value}
        self.assertEqual(c.post('/api/masuk/', isi, 'json', **token).data['akun']['peran'], 'pasien')

    def test_masuk_ditolak(self):
        def coba(nama, sandi=SANDI):
            return self.client.post('/api/masuk/', {'username': nama, 'password': sandi}, 'json')
        self.assertEqual(coba('p1', 'salah').status_code, 400)
        self.assertIn('menunggu', coba('d3').data['detail'])
        self.assertIsNone(self.client.get('/api/saya/').data['akun'])

    def test_daftar_dan_profil(self):
        d = {'username': 'baru', 'password': SANDI, 'nama_depan': 'A', 'email': 'a@b.id', 'kontak': '1',
             'kota': ' Madiun  Kota ', 'tanggal_lahir': '2000-01-01', 'peran': 'dokter', 'disetujui': True}
        self.assertEqual(self.client.post('/api/daftar/', {**d, 'password': '123'}, 'json').status_code, 400)
        self.assertEqual(self.client.post('/api/daftar/', d, 'json').status_code, 201)
        baru = Profil.objects.get(user__username='baru')
        self.assertEqual((baru.kota, baru.disetujui), ('Madiun Kota', False))   # tidak bisa menyetujui diri sendiri
        self.assertEqual(self.client.post('/api/daftar/', d, 'json').status_code, 400)
        self.masuk('d1')
        self.client.patch('/api/saya/', {'nama_depan': 'Budi', 'kota': 'Surabaya', 'disetujui': False}, 'json')
        self.d1.refresh_from_db()
        self.assertEqual((self.d1.user.first_name, self.d1.kota, self.d1.disetujui), ('Budi', 'madiun', True))

    def test_kata_sandi_dan_masukan(self):
        self.masuk('p1')
        self.assertEqual(self.client.post('/api/kata-sandi/', {'lama': 'x', 'baru': 'Lain-Kuat-88'}, 'json').status_code, 400)
        self.assertEqual(self.client.post('/api/kata-sandi/', {'lama': SANDI, 'baru': 'Lain-Kuat-88'}, 'json').status_code, 204)
        self.assertEqual(self.client.post('/api/masukan/', {'pesan': 'Bagus'}, 'json').status_code, 201)   # sesi tetap aktif
        self.assertEqual(Masukan.objects.get().user, self.p1.user)

    def test_admin_mengelola_akun(self):
        self.masuk('adm')
        r = self.client.post('/api/dokter/', {
            'username': 'budi', 'password': SANDI, 'nama_depan': 'Budi', 'email': 'b@c.id', 'kontak': '1',
            'kota': 'Ngawi', 'spesialisasi': 'Jantung'}, 'json')
        self.assertEqual(r.status_code, 201, r.data)
        url = f"/api/dokter/{r.data['id']}/"
        self.assertTrue(r.data['disetujui'])
        self.assertFalse(self.client.patch(url, {'disetujui': False}, 'json').data['disetujui'])
        self.assertEqual(self.client.delete(url).status_code, 204)
        self.assertFalse(User.objects.filter(username='budi').exists())
        self.assertEqual(self.client.delete(f'/api/dokter/{self.p1.pk}/').status_code, 404)

    def test_admin_mengelola_pengetahuan(self):
        self.masuk('adm')
        g01, r01 = Fakta.objects.get(kode='G01'), Aturan.objects.get(kode='R01')
        self.assertEqual(self.client.delete(f'/api/fakta/{g01.pk}/').status_code, 400)   # masih dipakai
        self.assertEqual(self.client.delete(f"/api/penyakit/{Penyakit.objects.get(kode='P01').pk}/").status_code, 400)
        url = f'/api/aturan/{r01.pk}/'
        self.assertEqual(self.client.patch(url, {'ke_penyakit': 'P01'}, 'json').status_code, 400)   # dua kesimpulan
        self.assertEqual(self.client.patch(url, {'divalidasi': True}, 'json').status_code, 400)     # tanpa sumber
        self.assertEqual(self.client.patch(url, {'divalidasi': True, 'sumber': 'dr. X'}, 'json').status_code, 200)
        baru = {'kode': 'R99', 'premis': ['G01', 'G13'], 'ke_fakta': None, 'ke_penyakit': 'P04'}
        self.assertEqual(self.client.post('/api/aturan/', baru, 'json').status_code, 201)
        self.assertEqual(self.client.post('/api/aturan/', baru, 'json').status_code, 400)             # kode ganda
        self.assertIn('I50.9', [h['icd10'] for h in diagnosis(['G01', 'G13'])['hasil']])
