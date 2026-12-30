from django.db import models

class Department(models.Model):
    deptno = models.IntegerField()
    deptname = models.CharField(max_length=50)
    loction = models.CharField(max_length=100)
    class Meta:
        db_table = 'Department'

    def __str__(self):
        return self.deptname

class Employees(models.Model):
    empno = models.IntegerField()
    empname = models.CharField(max_length=100)
    job = models.CharField(max_length=100)
    salary = models.FloatField()
    deptno = models.IntegerField()
    department = models.ForeignKey (
        Department,
        on_delete = models.CASCADE
    )

    class Meta:
        db_table = 'Employees'

    def __str__(self):
        return self.empname
