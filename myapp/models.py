from django.db import models

class UserRegistration(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=100)
    gender = models.CharField(max_length=10)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email
