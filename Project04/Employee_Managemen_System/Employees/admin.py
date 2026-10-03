from django.contrib import admin
from .models import *
# Register your models here.

class EmployeeAdmin(admin.ModelAdmin):
    list_display=["Name","City","Salary"]
    list_filter=["Emp_Id"]
    search_fields=["Name"]
    
admin.site.register(Employee,EmployeeAdmin)