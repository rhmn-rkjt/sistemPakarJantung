from rest_framework.permissions import BasePermission

from .models import Profil


def peran_akun(user):
    """'admin', 'pasien', 'dokter', atau None jika akun belum boleh dipakai."""
    if not user.is_authenticated:
        return None
    if user.is_staff:
        return 'admin'
    profil = getattr(user, 'profil', None)
    if profil is None or (profil.peran == Profil.DOKTER and not profil.disetujui):
        return None
    return profil.peran


class IzinPeran(BasePermission):
    peran = ()

    def has_permission(self, request, view):
        return peran_akun(request.user) in self.peran


class HanyaAdmin(IzinPeran):
    peran = ('admin',)


class HanyaPasien(IzinPeran):
    peran = ('pasien',)


class HanyaDokter(IzinPeran):
    peran = ('dokter',)


class PasienAtauDokter(IzinPeran):
    peran = ('pasien', 'dokter')
