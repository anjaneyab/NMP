# from django.contrib.auth.models import User
from django.db import models

# Create your models here.
from namma_app.models import CustomUser


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return str(self.name)

class Crops(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,default="")
    image_path = models.ImageField(upload_to='crop_images')
    status = models.CharField(max_length=2,choices=(("1",'Active'),("2",'Inactive')),default=1)

    def __str__(self):
        return str(self.name)
class Crop_apmc_rate(models.Model):
    title = models.CharField(max_length=255)
    crop = models.ForeignKey(Crops,on_delete=models.CASCADE, default="")
    url = models.CharField(max_length=1000, default='')

    def __str__(self):
        return str(self.title)

class Veg_Horti(models.Model):
    # name = models.CharField(max_length=100)
    name = models.ForeignKey(Crops,on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    acre = models.FloatField()
    organic = models.BooleanField(default=False, blank=True,null=True)
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)



class Animal(models.Model):
    name = models.ForeignKey(Crops,on_delete=models.CASCADE,default='')
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)


class Nursery(models.Model):
    name = models.ForeignKey(Crops,on_delete=models.CASCADE,default='')
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)


class Gobbar(models.Model):
    name = models.ForeignKey(Crops, on_delete=models.CASCADE, default='')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, default='')
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)

class Demands_category(models.Model):
    name = models.CharField(max_length=100)
    unit = models.CharField(max_length=10, default='')

    def __str__(self):
        return str(self.name)

class Demands(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Demands_category,on_delete=models.CASCADE,default="")

    def __str__(self):
        return str(self.name)

class Demands_post(models.Model):
    name = models.ForeignKey(Demands, on_delete=models.CASCADE, default='')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, default='')
    qty = models.CharField(max_length=255)
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)











