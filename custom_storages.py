from django.conf import settings
from storages.backends.s3 import S3Storage

class staticfilestorage(S3Storage):
    location= settings.STATICFILES_FOLDER

class mediafilestorage(S3Storage):
    location= settings.MEDIAFILES_FOLDER