from django.shortcuts import render, get_object_or_404
from .models import BlogPost, Publication

def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True)
    # Add 'blog/' prefix here 👇
    return render(request, 'blog/blog_list.html', {'posts': posts})

def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    # Add 'blog/' prefix here 👇
    return render(request, 'blog/blog_detail.html', {'post': post})

def publications(request):
    pubs = Publication.objects.filter(is_published=True)
    # Add 'blog/' prefix here 👇
    return render(request, 'blog/publications.html', {'publications': pubs})
