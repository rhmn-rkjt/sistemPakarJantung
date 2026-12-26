from django.conf import settings
from django.db import models


class Profil(models.Model):
    PASIEN, DOKTER = 'pasien', 'dokter'
    PERAN = [(PASIEN, 'Pasien'), (DOKTER, 'Dokter')]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='akun')
    peran = models.CharField(max_length=10, choices=PERAN, default=PASIEN)
    kontak = models.CharField(max_length=30)
    kota = models.CharField(max_length=100)
    tanggal_lahir = models.DateField(null=True, blank=True)
    spesialisasi = models.CharField(max_length=100, blank=True)
    disetujui = models.BooleanField(default=False, help_text='Khusus dokter: boleh masuk dan memverifikasi.')

    class Meta:
        verbose_name = verbose_name_plural = 'profil'

    def __str__(self):
        return self.nama

    @property
    def nama(self):
        return self.user.get_full_name() or self.user.username


class Masukan(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, verbose_name='pengirim')
    pesan = models.TextField(max_length=2000)
    dibuat = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dibuat']
        verbose_name = verbose_name_plural = 'masukan'

    def __str__(self):
        return self.pesan[:50]
