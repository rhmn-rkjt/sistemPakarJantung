from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import views

router = SimpleRouter()
router.register('masukan', views.MasukanViewSet)
router.register('dokter', views.DokterViewSet, 'dokter')
router.register('pasien', views.PasienViewSet, 'pasien')

urlpatterns = [
    path('saya/', views.SayaView.as_view()),
    path('masuk/', views.MasukView.as_view()),
    path('daftar/', views.DaftarView.as_view()),
    path('keluar/', views.KeluarView.as_view()),
    path('kata-sandi/', views.KataSandiView.as_view()),
    path('', include(router.urls)),
]
