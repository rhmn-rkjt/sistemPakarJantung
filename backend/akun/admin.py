from django.contrib import admin

from .models import Masukan, Profil

admin.site.site_header = 'Pengelolaan Sistem Pakar Jantung'
admin.site.site_title = 'Sistem Pakar Jantung'
admin.site.index_title = 'Data sistem'


@admin.register(Profil)
class ProfilAdmin(admin.ModelAdmin):
    list_display = ('nama', 'peran', 'kota', 'disetujui')
    list_filter = ('peran', 'disetujui')


admin.site.register(Masukan)
