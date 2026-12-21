from django.db import models

class Users(models.Model):
    name = models.CharField(max_length=15)
    uname = models.CharField(max_length=10, primary_key=True)
    password = models.CharField(max_length=20)
    class Meta:
        db_table = 'Users'