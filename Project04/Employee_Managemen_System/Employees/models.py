from django.db import models

# Create your models here.
class Employee(models.Model):
    Emp_Id=models.IntegerField(primary_key=True)
    Name=models.CharField(max_length=100)
    City=models.CharField(max_length=100)
    Salary=models.IntegerField()
    def __str__(self):
        return self.Name
    class Meta:
        managed=False
        db_table='employee_details'