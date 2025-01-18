from django.db import models
from django.contrib.auth.models import User  # Importez User si vous n'avez pas déjà
from blog import Blog
app_name = 'blog'
class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)  # Assurez-vous que le chemin est correct
    text = models.TextField()
    date_created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text



