from django.db import models
from django.utils.html import mark_safe

# Create your models here.

class Person(models.Model):
    name = models.CharField(max_length=50)
    photo = models.ImageField(upload_to='images/', verbose_name="Image-Manipulation")
    age = models.IntegerField(blank=True, default = 18)
    address = models.CharField(max_length=200)


    def image_tag(self):
        if self.photo:
            return mark_safe('<img src="{}" width="50" height="40" />' .format(self.photo.url))
    image_tag.short_description = "Image"
    

    def __str__(self):
        return self.name
    
