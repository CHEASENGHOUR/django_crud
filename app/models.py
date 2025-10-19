from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=255, null=True)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField()
    course = models.CharField(max_length=255, null=True)
    image = models.ImageField(upload_to='upload', blank=True, null=True)
    
    def __str__(self):
        return self.name