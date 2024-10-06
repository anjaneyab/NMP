from django.contrib import admin

# Register your models here.
from agriApp import models

admin.site.register(models.Category)
admin.site.register(models.Crops)
admin.site.register(models.Vegetables)
admin.site.register(models.Horticulture)
admin.site.register(models.Animal)
admin.site.register(models.Nursery)
admin.site.register(models.Audit)
