from django.contrib import admin
from .models import Profiles


# Register your models here.
class ProfilesAdmin(admin.ModelAdmin):
    list_display = ('id','stu_name','stu_code')
admin.site.register(Profiles,ProfilesAdmin)
    
