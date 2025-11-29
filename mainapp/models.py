from django.db import models

# Create your models here.



    
class Register(models.Model):
    name = models.CharField(max_length=100)  # For storing name
    email = models.CharField(max_length=100)   # For storing email, unique to avoid duplicates
    number = models.CharField(max_length=15) # For storing phone number
    age = models.IntegerField()              # For storing age
    password = models.CharField(max_length=255) 
    def __str__(self):
        return self.name
