from django.shortcuts import render
from .models import Post
# Create your views here.

def blog_list(request):
    post = Post.objects.all()
    return render (request, 'post_list.html', {'post':post})