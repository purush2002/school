from django.contrib import admin
from .models import Admissions


# Register your models here.
class AdmissionsAdmin(admin.ModelAdmin):
    list_display = ('id','stu_name','stu_fname','stu_age','stu_fees','stu_dob','stu_email')
admin.site.register(Admissions,AdmissionsAdmin)
    
