from django.contrib import admin
from ckeditor.widgets import CKEditorWidget
from .models import Blog
from django.db import models
# Register your models here.
class BlogAdmin(admin.ModelAdmin):
    
        formfield_overrides = {
        models.TextField: {'widget': CKEditorWidget},
    }
         
admin.site.register(Blog, BlogAdmin)