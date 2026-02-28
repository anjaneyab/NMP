from django.contrib import admin

# Register your models here.
from agriApp import models

admin.site.register(models.Category)
admin.site.register(models.Crops)
admin.site.register(models.Veg_Horti)
admin.site.register(models.Animal)
admin.site.register(models.Nursery)
admin.site.register(models.Gobbar)
admin.site.register(models.Demands)
admin.site.register(models.Demands_category)
admin.site.register(models.Demands_post)
admin.site.register(models.Crop_apmc_rate)

