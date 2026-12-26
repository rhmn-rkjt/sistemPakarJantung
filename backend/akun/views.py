from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_protect, ensure_csrf_cookie
from rest_framework import mixins, status, viewsets
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .izin import HanyaAdmin, PasienAtauDokter, peran_akun
from .models import Masukan, Profil
from .serializers import (
    DaftarSerializer, DokterBaruSerializer, DokterSerializer, KataSandiSerializer, MasukanSerializer,
    MasukSerializer, ProfilSayaSerializer, ProfilSerializer, data_saya)


@method_decorator(ensure_csrf_cookie, name='dispatch')
class SayaView(APIView):
    def get_permissions(self):
        return [AllowAny()] if self.request.method == 'GET' else [PasienAtauDokter()]

    def get(self, request):
        return Response({'akun': data_saya(request.user)})

    def patch(self, request):
        s = ProfilSayaSerializer(request.user.profil, data=request.data, partial=True)
        s.is_valid(raise_exception=True)
        s.save()
        return Response({'akun': data_saya(request.user)})


# Pengunjung belum punya sesi, sehingga DRF tidak memeriksa CSRF. Karena itu dipasang di sini.
@method_decorator(csrf_protect, name='dispatch')
class MasukView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        s = MasukSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        user = authenticate(request, **s.validated_data)
        if user is None:
            return Response({'detail': 'Nama pengguna atau kata sandi salah.'}, status.HTTP_400_BAD_REQUEST)
        if peran_akun(user) is None:
            return Response({'detail': 'Akun dokter Anda menunggu persetujuan admin.'}, status.HTTP_403_FORBIDDEN)
        login(request, user)
        return Response({'akun': data_saya(user)})


@method_decorator(csrf_protect, name='dispatch')
class DaftarView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        s = DaftarSerializer(data=request.data)
        s.is_valid(raise_exception=True)
        profil = s.save()
        return Response({'peran': profil.peran}, status.HTTP_201_CREATED)


class KeluarView(APIView):
    def post(self, request):
        logout(request)
        return Response(status=status.HTTP_204_NO_CONTENT)


class KataSandiView(APIView):
    def post(self, request):
        s = KataSandiSerializer(data=request.data, context={'request': request})
        s.is_valid(raise_exception=True)
        request.user.set_password(s.validated_data['baru'])
        request.user.save()
        update_session_auth_hash(request, request.user)
        return Response(status=status.HTTP_204_NO_CONTENT)


class MasukanViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, mixins.DestroyModelMixin, viewsets.GenericViewSet):
    queryset = Masukan.objects.select_related('user')
    serializer_class = MasukanSerializer

    def get_permissions(self):
        return [PasienAtauDokter()] if self.action == 'create' else [HanyaAdmin()]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class HapusAkunMixin(mixins.DestroyModelMixin):
    def perform_destroy(self, profil):
        profil.user.delete()   # profil dan konsultasinya ikut terhapus


class PasienViewSet(mixins.ListModelMixin, HapusAkunMixin, viewsets.GenericViewSet):
    permission_classes = [HanyaAdmin]
    serializer_class = ProfilSerializer
    queryset = Profil.objects.filter(peran=Profil.PASIEN).select_related('user').order_by('user__first_name')


class DokterViewSet(HapusAkunMixin, viewsets.ModelViewSet):
    permission_classes = [HanyaAdmin]
    queryset = Profil.objects.filter(peran=Profil.DOKTER).select_related('user').order_by('user__first_name')

    def get_serializer_class(self):
        return DokterBaruSerializer if self.action == 'create' else DokterSerializer
