from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.db import transaction
from rest_framework import serializers

from .izin import peran_akun
from .models import Masukan, Profil

User = get_user_model()
DATA_USER = ('nama_depan', 'nama_belakang', 'email')


def data_saya(user):
    """Data akun yang sedang masuk, dipakai frontend untuk menentukan menu."""
    peran = peran_akun(user)
    if peran is None:
        return None
    data = {'username': user.username, 'nama': user.get_full_name() or user.username, 'peran': peran}
    if peran != 'admin':
        data['profil'] = ProfilSerializer(user.profil).data
    return data


class ProfilSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username', read_only=True)
    nama = serializers.CharField(read_only=True)
    nama_depan = serializers.CharField(source='user.first_name', max_length=150)
    nama_belakang = serializers.CharField(source='user.last_name', max_length=150, allow_blank=True, required=False)
    email = serializers.EmailField(source='user.email')

    class Meta:
        model = Profil
        fields = ('id', 'username', 'nama', *DATA_USER, 'kontak', 'kota', 'tanggal_lahir', 'spesialisasi', 'disetujui')
        read_only_fields = ('disetujui',)

    def validate_kota(self, kota):
        return ' '.join(kota.split())

    @transaction.atomic
    def update(self, profil, data):
        for kolom, nilai in data.pop('user', {}).items():
            setattr(profil.user, kolom, nilai)
        profil.user.save()
        return super().update(profil, data)


class ProfilSayaSerializer(ProfilSerializer):
    def validate(self, data):
        # Kota menentukan pasien yang dapat dilihat dokter, jadi hanya admin yang boleh mengubahnya.
        if self.instance.peran == Profil.DOKTER:
            data.pop('kota', None)
        return data


class AkunBaruSerializer(ProfilSerializer):
    username = serializers.CharField(max_length=150, validators=[User.username_validator])
    password = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta(ProfilSerializer.Meta):
        fields = (*ProfilSerializer.Meta.fields, 'password')

    def validate_username(self, username):
        if User.objects.filter(username__iexact=username).exists():
            raise serializers.ValidationError('Nama pengguna sudah dipakai.')
        return username

    def validate_password(self, password):
        validate_password(password)
        return password

    @transaction.atomic
    def create(self, data):
        user = User.objects.create_user(data.pop('username'), password=data.pop('password'), **data.pop('user'))
        return Profil.objects.create(user=user, **data)

    def to_representation(self, profil):
        return ProfilSerializer(profil).data


class DaftarSerializer(AkunBaruSerializer):
    """Pendaftaran mandiri. Akun dokter menunggu persetujuan admin."""
    class Meta(AkunBaruSerializer.Meta):
        fields = (*AkunBaruSerializer.Meta.fields, 'peran')


class DokterBaruSerializer(AkunBaruSerializer):
    def create(self, data):
        return super().create({**data, 'peran': Profil.DOKTER, 'disetujui': True})


class DokterSerializer(ProfilSerializer):
    class Meta(ProfilSerializer.Meta):
        read_only_fields = ()


class MasukSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(trim_whitespace=False)


class KataSandiSerializer(serializers.Serializer):
    lama = serializers.CharField(trim_whitespace=False)
    baru = serializers.CharField(trim_whitespace=False)

    def validate_lama(self, lama):
        if not self.context['request'].user.check_password(lama):
            raise serializers.ValidationError('Kata sandi lama salah.')
        return lama

    def validate_baru(self, baru):
        validate_password(baru, self.context['request'].user)
        return baru


class MasukanSerializer(serializers.ModelSerializer):
    pengirim = serializers.SerializerMethodField()

    class Meta:
        model = Masukan
        fields = ('id', 'pengirim', 'pesan', 'dibuat')

    def get_pengirim(self, masukan):
        return masukan.user.get_full_name() or masukan.user.username
