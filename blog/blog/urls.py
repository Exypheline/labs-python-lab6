from django.contrib import admin
from django.urls import path, re_path
from articles import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.archive, name='archive'),
    path('article/new/', views.create_post, name='create_post'),
    re_path(r'^article/(?P<article_id>\d+)/$', views.get_article, name='get_article'),
    path('register/', views.register, name='register'), # <-- Новый
    path('login/', views.user_login, name='login'),     # <-- Новый
]