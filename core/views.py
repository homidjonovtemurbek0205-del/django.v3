from django.shortcuts import render
from .models import Post

def home_view(request):
    posts = Post.objects.all()
    return render(request, 'index.html', {'posts': posts, 'title': 'Barcha yangiliklar'})

def sport_view(request):
    posts = Post.objects.filter(category='Sport')
    return render(request, 'index.html', {'posts': posts, 'title': 'Sport yangiliklari'})

def technology_view(request):
    posts = Post.objects.filter(category='Texnologiya')
    return render(request, 'index.html', {'posts': posts, 'title': 'Texnologiya yangiliklari'})

def politics_view(request):
    posts = Post.objects.filter(category='Siyosat')
    return render(request, 'index.html', {'posts': posts, 'title': 'Siyosat yangiliklari'})