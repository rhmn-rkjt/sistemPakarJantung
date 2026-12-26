from django.db.models import ProtectedError
from django.utils import timezone
from rest_framework import mixins, status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import ValidationError
from rest_framework.response import Response
from rest_framework.views import APIView

from akun.izin import HanyaAdmin, HanyaDokter, HanyaPasien, PasienAtauDokter, peran_akun
from akun.models import Masukan, Profil

from .layanan import diagnosis
from .models import Aturan, Fakta, Konsultasi, Penyakit
from .serializers import (
    AturanSerializer, FaktaSerializer, KonsultasiBaruSerializer, KonsultasiSerializer, PenyakitSerializer,
    VerifikasiSerializer)

VERSI_PERSETUJUAN = '2026-12'


class GejalaView(APIView):
    permission_classes = [HanyaPasien]

    def get(self, request):
        return Response(Fakta.objects.filter(jenis=Fakta.GEJALA).values('kode', 'nama'))


class KonsultasiViewSet(mixins.ListModelMixin, mixins.RetrieveModelMixin, mixins.DestroyModelMixin,
                        viewsets.GenericViewSet):
    serializer_class = KonsultasiSerializer

    def get_permissions(self):
        izin = {'create': HanyaPasien, 'destroy': HanyaPasien, 'verifikasi': HanyaDokter}
        return [izin.get(self.action, PasienAtauDokter)()]

    def get_queryset(self):
        """Pasien melihat miliknya sendiri; dokter melihat pasien di kotanya."""
        semua = Konsultasi.objects.select_related('pasien__user', 'verifikator__user')
        profil = self.request.user.profil
        if peran_akun(self.request.user) == Profil.PASIEN:
            return semua.filter(pasien=profil)
        return semua.filter(pasien__kota__iexact=profil.kota) if profil.kota else semua.none()

    def create(self, request):
        s = KonsultasiBaruSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        k = Konsultasi.objects.create(
            pasien=request.user.profil, waktu_persetujuan=timezone.now(), versi_persetujuan=VERSI_PERSETUJUAN,
            **diagnosis({g.kode for g in s.validated_data['gejala']}))
        return Response(self.get_serializer(k).data, status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'])
    def verifikasi(self, request, pk=None):
        k = self.get_object()
        s = VerifikasiSerializer(k, data=request.data)
        s.is_valid(raise_exception=True)
        s.save(status=Konsultasi.DIVERIFIKASI, verifikator=request.user.profil, waktu_verifikasi=timezone.now())
        return Response(self.get_serializer(k).data)


class PengetahuanViewSet(viewsets.ModelViewSet):
    permission_classes = [HanyaAdmin]

    def perform_destroy(self, obj):
        # Premis yang hilang akan melonggarkan aturan, jadi data yang masih dipakai tidak boleh dihapus.
        if isinstance(obj, Fakta) and obj.aturan.exists():
            raise ValidationError({'detail': 'Masih dipakai sebagai premis aturan. Ubah aturannya dulu.'})
        try:
            obj.delete()
        except ProtectedError:
            raise ValidationError({'detail': 'Masih dipakai sebagai kesimpulan aturan. Ubah aturannya dulu.'})


class FaktaViewSet(PengetahuanViewSet):
    queryset = Fakta.objects.all()
    serializer_class = FaktaSerializer


class PenyakitViewSet(PengetahuanViewSet):
    queryset = Penyakit.objects.all()
    serializer_class = PenyakitSerializer


class AturanViewSet(PengetahuanViewSet):
    queryset = Aturan.objects.select_related('ke_fakta', 'ke_penyakit').prefetch_related('premis')
    serializer_class = AturanSerializer


class RingkasanView(APIView):
    permission_classes = [HanyaAdmin]

    def get(self, request):
        dokter = Profil.objects.filter(peran=Profil.DOKTER)
        return Response({
            'dokter': dokter.count(), 'dokter_menunggu': dokter.filter(disetujui=False).count(),
            'pasien': Profil.objects.filter(peran=Profil.PASIEN).count(),
            'konsultasi': Konsultasi.objects.count(), 'masukan': Masukan.objects.count(),
            'aturan': Aturan.objects.count(), 'aturan_valid': Aturan.objects.filter(divalidasi=True).count()})
