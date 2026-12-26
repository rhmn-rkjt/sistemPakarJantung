from django.contrib import admin

from .models import Aturan, Fakta, Penyakit


@admin.register(Fakta)
class FaktaAdmin(admin.ModelAdmin):
    list_display = ('kode', 'nama', 'jenis', 'tanda_bahaya')

    def has_delete_permission(self, request, obj=None):
        # Menghapus premis akan melonggarkan aturan, jadi hanya lewat API yang memeriksanya.
        return False


@admin.register(Penyakit)
class PenyakitAdmin(admin.ModelAdmin):
    list_display = ('kode', 'nama', 'icd10', 'darurat')


@admin.register(Aturan)
class AturanAdmin(admin.ModelAdmin):
    list_display = ('kode', 'kesimpulan', 'divalidasi', 'sumber')
    filter_horizontal = ('premis',)
