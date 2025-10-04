from django.db import models


class Tag(models.Model):
    '''Various attributes of a champion such as the resource they use, the type of damage they deal, and whether or not they have a free dash'''
    name = models.CharField(max_length=20)
    def __str__(self):
      return self.name

class Category(models.Model):
    '''The role that the champion plays within a team setting'''
    name = models.CharField(max_length=20)
    class Meta:
      # Fix how the plurality displays on the admin page
      verbose_name_plural = "categories"
    def __str__(self):
      return self.name
    
class Champion(models.Model):
    '''Characters with special abilities'''
    name = models.CharField(max_length=20)
    # A short snippet of their bio
    description = models.CharField(max_length=250)
    category = models.ForeignKey(Category, on_delete=models.RESTRICT)
    tags = models.ManyToManyField(Tag)
    def __str__(self):
      return self.name
