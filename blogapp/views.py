from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from .models import Post, Comment, Report


def inicio(request):
    posts = Post.objects.all().order_by('-created_at')
    return render(request, 'inicio.html', {'posts': posts})


@login_required
def crear_post(request):
    if request.method == 'POST':
        Post.objects.create(
            title=request.POST['title'],
            content=request.POST['content'],
            image=request.FILES.get('image'),
            author=request.user
        )
        return redirect('inicio')
    return render(request, 'crear_post.html')


@login_required
def eliminar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.user == post.author or request.user.is_staff:
        post.delete()
    return redirect('inicio')


@login_required
def comentar(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        Comment.objects.create(
            post=post,
            author=request.user,
            content=request.POST['content']
        )
    return redirect('inicio')


@login_required
def denunciar(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == 'POST':
        Report.objects.create(
            post=post,
            reporter=request.user,
            reason=request.POST['reason']
        )
    return redirect('inicio')


def registro(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('inicio')
    else:
        form = UserCreationForm()
    return render(request, 'registro.html', {'form': form})
