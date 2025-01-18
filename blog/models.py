from datetime import date
from ckeditor.fields import RichTextField
from category.models import Category
from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class Blog(models.Model):         
        title = models.CharField(max_length=200)
        image = models.ImageField(upload_to='blog/images/')
        description = RichTextField() # Integration de  CkEditor 
        
        creator = models.ForeignKey(User, on_delete=models.CASCADE, default=1) # Lien vers le user
        category = models.ForeignKey(Category, on_delete=models.CASCADE, default=1)  # Lien vers la catégorie
       # category = models.CharField(max_length=100, default='')
        date = models.DateField()
        
  #class Like(models.Model):
    #user = models.ForeignKey(User, on_delete=models.CASCADE)
    #blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    #date_created = models.DateTimeField(auto_now_add=True)



