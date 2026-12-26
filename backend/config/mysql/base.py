"""Backend MySQL Django dengan dukungan MariaDB 10.4 (bawaan XAMPP).

Django 5.2 resminya meminta MariaDB 10.5 ke atas. Bedanya yang terpakai di
aplikasi ini hanya INSERT ... RETURNING, yang belum ada di MariaDB 10.4,
sehingga di sini fitur itu dimatikan untuk versi lama.
"""
from django.db.backends.mysql.base import DatabaseWrapper as MySQLWrapper
from django.db.backends.mysql.features import DatabaseFeatures as MySQLFeatures
from django.utils.functional import cached_property


class DatabaseFeatures(MySQLFeatures):
    @cached_property
    def minimum_database_version(self):
        return (10, 4) if self.connection.mysql_is_mariadb else (8, 0, 11)

    @cached_property
    def can_return_columns_from_insert(self):
        return self.connection.mysql_is_mariadb and self.connection.mysql_version >= (10, 5)

    @cached_property
    def can_return_rows_from_bulk_insert(self):
        return self.can_return_columns_from_insert


class DatabaseWrapper(MySQLWrapper):
    features_class = DatabaseFeatures
