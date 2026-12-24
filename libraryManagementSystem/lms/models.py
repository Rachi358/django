from django.db import models



class Book(models.Model):
    bname = models.CharField(max_length=50)
    aname = models.CharField(max_length=50)
    price = models.IntegerField()
    copies = models.IntegerField()

    class Meta:
        db_table = 'book'
    

    def __str__(self):
        return self.bname
    