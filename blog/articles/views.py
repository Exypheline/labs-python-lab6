from django.shortcuts import render, redirect
from django.http import Http404
from .models import Article
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect

def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})

def get_article(request, article_id):
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {"post": post})
    except Article.DoesNotExist:
        raise Http404

def create_post(request):
    if not request.user.is_anonymous: 
        if request.method == "POST":
            form = {
                'text': request.POST.get("text", ""),
                'title': request.POST.get("title", "")
            }
            
            if form["text"] and form["title"]:
                # Проверка на уникальность названия
                if Article.objects.filter(title=form["title"]).exists():
                    form['errors'] = "Статья с таким названием уже существует"
                    return render(request, 'create_post.html', {'form': form})
                
                article = Article.objects.create(
                    text=form["text"], 
                    title=form["title"], 
                    author=request.user
                )
                return redirect('get_article', article_id=article.id)
            else:
                form['errors'] = "Не все поля заполнены"
                return render(request, 'create_post.html', {'form': form})
        else:
            return render(request, 'create_post.html', {})
    else:
        raise Http404
def register(request):
    if request.method == "POST":
        form = {
            'username': request.POST.get("username", ""),
            'email': request.POST.get("email", ""),
            'password': request.POST.get("password", "")
        }
        
        if form["username"] and form["password"]:
            if User.objects.filter(username=form["username"]).exists():
                form['errors'] = "Пользователь с таким логином уже существует"
                return render(request, 'register.html', {'form': form})
            
            User.objects.create_user(
                username=form["username"], 
                email=form["email"], 
                password=form["password"]
            )
            return redirect('login')
        else:
            form['errors'] = "Логин и пароль обязательны для заполнения"
            return render(request, 'register.html', {'form': form})
            
    return render(request, 'register.html', {})
def user_login(request):
    if request.method == "POST":
        form = {
            'username': request.POST.get("username", ""),
            'password': request.POST.get("password", "")
        }
        
        if form["username"] and form["password"]:
            user = authenticate(username=form["username"], password=form["password"])
            
            if user is not None:
                login(request, user)
                return redirect('archive')
            else:
                form['errors'] = "Неверный логин или пароль"
                return render(request, 'login.html', {'form': form})
        else:
            form['errors'] = "Логин и пароль обязательны для заполнения"
            return render(request, 'login.html', {'form': form})
            
    return render(request, 'login.html', {})