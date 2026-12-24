from django.db import models

# Create your models here.
class Profiles(models.Model):
    stu_name = models.CharField(max_length=50)
    stu_code = models.IntegerField()
    
class Meta():
    verbose_name = "Profile"
    verbose_name_plural = "Profiles"
        


# Create your models here.
