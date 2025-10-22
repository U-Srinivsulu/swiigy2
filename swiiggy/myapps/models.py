from django.db import models

# Create your models here.

class signup(models.Model):
    username = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    password1 = models.IntegerField()
    password2 = models.IntegerField()

    def __str__(self):
        return self.username

class login_view (models.Model):
    username = models.CharField(max_length=50)
    password = models.IntegerField()


    def __str__(self):
        return self.username


class FoodItem(models.Model):
    name = models.CharField(max_length=100)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.ImageField(upload_to="food_images/")  # saves in media/food_images/
    
    def __str__(self):
        return self.name
