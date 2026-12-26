from django.urls import include, path
from rest_framework.routers import SimpleRouter

from . import views

router = SimpleRouter()
router.register('konsultasi', views.KonsultasiViewSet, 'konsultasi')
router.register('fakta', views.FaktaViewSet)
router.register('penyakit', views.PenyakitViewSet)
router.register('aturan', views.AturanViewSet)

urlpatterns = [
    path('gejala/', views.GejalaView.as_view()),
    path('ringkasan/', views.RingkasanView.as_view()),
    path('', include(router.urls)),
]
