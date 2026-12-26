from django.core.validators import RegexValidator
from django.db import models

from akun.models import Profil

validasi_icd10 = RegexValidator(
    r'^[A-Z][0-9]{2}(\.[0-9])?$', 'Format ICD-10: huruf dan dua angka, misalnya I21 atau I21.9.')


class Fakta(models.Model):
    GEJALA, ANTARA = 'gejala', 'antara'
    JENIS = [(GEJALA, 'Gejala'), (ANTARA, 'Fakta antara')]

    kode = models.CharField(max_length=5, unique=True)
    nama = models.CharField(max_length=200)
    jenis = models.CharField(max_length=10, choices=JENIS, default=GEJALA)
    tanda_bahaya = models.BooleanField(default=False, help_text='Jika terbukti, pasien diarahkan ke IGD.')

    class Meta:
        ordering = ['kode']
        verbose_name = verbose_name_plural = 'fakta'

    def __str__(self):
        return f'{self.kode} - {self.nama}'


class Penyakit(models.Model):
    kode = models.CharField(max_length=5, unique=True)
    nama = models.CharField(max_length=150)
    icd10 = models.CharField('kode ICD-10', max_length=5, validators=[validasi_icd10])
    nama_icd10 = models.CharField('istilah ICD-10', max_length=200)
    keterangan = models.TextField()
    saran = models.TextField()
    darurat = models.BooleanField(default=False)

    class Meta:
        ordering = ['kode']
        verbose_name = verbose_name_plural = 'penyakit'

    def __str__(self):
        return f'{self.kode} - {self.nama} ({self.icd10})'


class Aturan(models.Model):
    """JIKA semua premis terpenuhi MAKA satu kesimpulan: fakta antara atau penyakit."""
    kode = models.CharField(max_length=5, unique=True)
    premis = models.ManyToManyField(Fakta, related_name='aturan')
    ke_fakta = models.ForeignKey(Fakta, null=True, blank=True, on_delete=models.PROTECT, related_name='disimpulkan')
    ke_penyakit = models.ForeignKey(Penyakit, null=True, blank=True, on_delete=models.PROTECT, related_name='disimpulkan')
    sumber = models.CharField(max_length=255, blank=True, help_text='Pakar atau pedoman klinis yang mendasari aturan.')
    divalidasi = models.BooleanField(default=False)

    class Meta:
        ordering = ['kode']
        verbose_name = verbose_name_plural = 'aturan'
        constraints = [models.CheckConstraint(
            name='satu_kesimpulan',
            condition=models.Q(ke_fakta__isnull=False, ke_penyakit__isnull=True)
            | models.Q(ke_fakta__isnull=True, ke_penyakit__isnull=False))]

    def __str__(self):
        return self.kode

    @property
    def kesimpulan(self):
        return self.ke_fakta or self.ke_penyakit


class Konsultasi(models.Model):
    MENUNGGU, DIVERIFIKASI = 'menunggu', 'diverifikasi'
    STATUS = [(MENUNGGU, 'Menunggu verifikasi dokter'), (DIVERIFIKASI, 'Sudah diverifikasi dokter')]

    pasien = models.ForeignKey(Profil, on_delete=models.CASCADE, related_name='konsultasi')
    dibuat = models.DateTimeField(auto_now_add=True)
    waktu_persetujuan = models.DateTimeField(help_text='Persetujuan pemrosesan data kesehatan (UU 27/2022).')
    versi_persetujuan = models.CharField(max_length=20)

    # Salinan saat konsultasi, supaya riwayat tidak berubah ketika aturan diedit.
    gejala = models.JSONField()
    jejak = models.JSONField()
    hasil = models.JSONField()
    tanda_bahaya = models.JSONField()

    status = models.CharField(max_length=15, choices=STATUS, default=MENUNGGU)
    diagnosis_dokter = models.CharField(max_length=200, blank=True)
    icd10_dokter = models.CharField('kode ICD-10 final', max_length=5, blank=True, validators=[validasi_icd10])
    catatan = models.TextField(blank=True)
    verifikator = models.ForeignKey(Profil, null=True, blank=True, on_delete=models.SET_NULL, related_name='verifikasi')
    waktu_verifikasi = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-dibuat']
        verbose_name = verbose_name_plural = 'konsultasi'

    def __str__(self):
        return f'Konsultasi #{self.pk}'
