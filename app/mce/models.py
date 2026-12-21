from django.db import models

# Create your models here.
class cad_info(models.Model):
    name=models.CharField(max_length=500)
    age=models.IntegerField()
    email=models.EmailField()
    phonenumber=models.CharField(max_length=11)
    address=models.TextField()
    