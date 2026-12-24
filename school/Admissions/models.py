from django.db import models



# Create your models here.
class Admissions(models.Model):
    stu_name = models.CharField(max_length=50)
    stu_fname = models.CharField(max_length=60)
    stu_age = models.IntegerField()
    stu_fees = models.DecimalField(max_digits=10,decimal_places=2)
    stu_dob = models.DateField()
    stu_email = models.EmailField()
    def __str__(self):
        return Admissions
    class Meta():
        verbose_name = "Admission"
        verbose_name_plural = "Admissions"
        
