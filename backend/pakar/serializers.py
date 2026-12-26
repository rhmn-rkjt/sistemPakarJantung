from rest_framework import serializers

from .models import Aturan, Fakta, Konsultasi, Penyakit


class FaktaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Fakta
        fields = '__all__'


class PenyakitSerializer(serializers.ModelSerializer):
    class Meta:
        model = Penyakit
        fields = '__all__'


class AturanSerializer(serializers.ModelSerializer):
    premis = serializers.SlugRelatedField(
        slug_field='kode', queryset=Fakta.objects.all(), many=True, allow_empty=False)
    ke_fakta = serializers.SlugRelatedField(
        slug_field='kode', queryset=Fakta.objects.filter(jenis=Fakta.ANTARA), allow_null=True, required=False)
    ke_penyakit = serializers.SlugRelatedField(
        slug_field='kode', queryset=Penyakit.objects.all(), allow_null=True, required=False)

    class Meta:
        model = Aturan
        fields = ('id', 'kode', 'premis', 'ke_fakta', 'ke_penyakit', 'sumber', 'divalidasi')
        validators = []

    def validate(self, data):
        def nilai(kolom):
            return data[kolom] if kolom in data else getattr(self.instance, kolom, None)
        if bool(nilai('ke_fakta')) == bool(nilai('ke_penyakit')):
            raise serializers.ValidationError('Pilih tepat satu kesimpulan: fakta antara atau penyakit.')
        if nilai('divalidasi') and not (nilai('sumber') or '').strip():
            raise serializers.ValidationError({'sumber': 'Isi nama pakar atau pedoman sebelum menandai tervalidasi.'})
        return data


class KonsultasiSerializer(serializers.ModelSerializer):
    nama_pasien = serializers.CharField(source='pasien.nama', read_only=True)
    nama_verifikator = serializers.CharField(source='verifikator.nama', read_only=True, default=None)
    status_teks = serializers.CharField(source='get_status_display', read_only=True)
    darurat = serializers.SerializerMethodField()
    belum_divalidasi = serializers.SerializerMethodField()

    class Meta:
        model = Konsultasi
        exclude = ('pasien', 'verifikator', 'versi_persetujuan', 'waktu_persetujuan')

    def get_darurat(self, k):
        return bool(k.tanda_bahaya) or any(h['darurat'] for h in k.hasil)

    def get_belum_divalidasi(self, k):
        valid = self.context.get('aturan_valid')
        if valid is None:
            valid = self.context['aturan_valid'] = set(
                Aturan.objects.filter(divalidasi=True).values_list('kode', flat=True))
        return any(langkah['aturan'] not in valid for langkah in k.jejak)


class KonsultasiBaruSerializer(serializers.Serializer):
    gejala = serializers.SlugRelatedField(
        slug_field='kode', queryset=Fakta.objects.filter(jenis=Fakta.GEJALA), many=True, allow_empty=False,
        error_messages={'empty': 'Pilih minimal satu gejala.'})
    persetujuan = serializers.BooleanField()

    def validate_persetujuan(self, setuju):
        if not setuju:
            raise serializers.ValidationError('Persetujuan diperlukan sebelum data kesehatan diproses.')
        return setuju


class VerifikasiSerializer(serializers.ModelSerializer):
    class Meta:
        model = Konsultasi
        fields = ('diagnosis_dokter', 'icd10_dokter', 'catatan')
        extra_kwargs = {
            'diagnosis_dokter': {'required': True, 'allow_blank': False},
            'icd10_dokter': {'required': True, 'allow_blank': False},
        }
