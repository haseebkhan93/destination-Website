from django.db import models
from autoslug.fields import AutoSlugField
from tinymce.models import HTMLField

class Destination(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    detail = HTMLField()  # Using TinyMCE for rich text
    image_url = models.URLField()
    country = models.CharField(max_length=100)
    slug_feild = AutoSlugField(populate_from='name', unique=True, null=True, blank=True) #type: ignore

    def __str__(self):
        return self.name
