# from django.contrib.auth.models import User
from django.db import models

# Create your models here.
from namma_app.models import CustomUser


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Crops(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category,on_delete=models.CASCADE,default="")
    image_path = models.ImageField(upload_to='crop_images')
    status = models.CharField(max_length=2,choices=(("1",'Active'),("2",'Inactive')),default=1)

    def __str__(self):
        return self.name

class Vegetables(models.Model):
    # name = models.CharField(max_length=100)
    name = models.ForeignKey(Crops,on_delete=models.CASCADE)
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    acre = models.FloatField()
    cultivated_date = models.CharField(max_length=255)
    harvest_date = models.CharField(max_length=255)
    brand = models.CharField(max_length=255)
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return str(self.name)

class Horticulture(models.Model):
    name = models.ForeignKey(Crops,on_delete=models.CASCADE,default='')
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    acre = models.FloatField()
    cultivated_date = models.CharField(max_length=255)
    brand = models.CharField(max_length=255)
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return self.name

class Animal(models.Model):
    name = models.ForeignKey(Crops,on_delete=models.CASCADE,default='')
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Nursery(models.Model):
    name = models.ForeignKey(Crops,on_delete=models.CASCADE,default='')
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    post_date = models.CharField(max_length=255)

    def __str__(self):
        return self.name, self.fname

class Audit(models.Model):
    investment_amount = models.FloatField()
    invested_amount = models.FloatField()
    profit_amount = models.FloatField()
    post_date = models.CharField(max_length=100)
    user = models.ForeignKey(CustomUser,on_delete=models.CASCADE,default='')
    investing_for = models.CharField(max_length=255)

    def __str__(self):
        return self.user


# Creating the Expense model to store the expense details like project, title, amount, category
class Expense(models.Model):
    # Defining the fields of the Expense model
    project = models.ForeignKey(Vegetables, on_delete=models.CASCADE, related_name='expenses')
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=8, decimal_places=2)
    post_date = models.CharField(max_length=255)

    # Defining the Meta class to order the expenses by amount
    class Meta:
        ordering = ('-amount',)

    def __str__(self):
        return self.title










