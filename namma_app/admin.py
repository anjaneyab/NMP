from django.contrib import admin

# Register your models here.
from namma_app import models

admin.site.register(models.CustomUser)
