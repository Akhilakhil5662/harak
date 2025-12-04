from django.db import models

# Create your models here.
class Sign(models.Model):
    firstname=models.CharField(max_length=100)
    lastname=models.CharField(max_length=100)
    username=models.CharField(max_length=100)
    gender=models.CharField(max_length=100)
    email=models.EmailField()
    phone=models.IntegerField()
    address=models.TextField()
    password=models.CharField(max_length=50)




