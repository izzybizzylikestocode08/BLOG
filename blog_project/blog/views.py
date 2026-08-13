from django.shortcuts import render

# blog/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .models import Post, Category


def post_list(request):
    posts = Post.objects.select_related('category').all().order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'categories': categories,
    })


def posts_by_category(request, category_id):
    category = get_object_or_404(Category, pk=category_id)
    posts = category.posts.all().order_by('-created_at')
    categories = Category.objects.all()
    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'categories': categories,
        'current_category': category,
    })


def post_create(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        category_id = request.POST.get('category')
        category = get_object_or_404(Category, pk=category_id)
        Post.objects.create(title=title, content=content, category=category)
        return redirect('post_list')
    return render(request, 'blog/post_form.html', {'categories': categories})


def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    categories = Category.objects.all()
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.content = request.POST.get('content')
        category_id = request.POST.get('category')
        post.category = get_object_or_404(Category, pk=category_id)
        post.save()
        return redirect('post_list')
    return render(request, 'blog/post_form.html', {'post': post, 'categories': categories})


def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        post.delete()
        return redirect('post_list')
    return render(request, 'blog/post_confirm_delete.html', {'post': post})
