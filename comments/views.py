from django.shortcuts import render, redirect
from .models import Comment
from .forms import CommentForm

def add_comment(request, article_id):
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.user = request.user  # Assurez-vous que l'utilisateur est authentifié
            comment.article_id = article_id
            comment.save()
            return redirect('article_detail', article_id=article_id)
    # Gérer le cas où le formulaire n'est pas valide

