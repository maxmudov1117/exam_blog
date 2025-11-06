from django.shortcuts import render, redirect, get_object_or_404
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin
from main.models import *


class HomeView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request):
        articles = Article.objects.filter(user=request.user).order_by('-created_at')
        return render(request, 'index.html', {'articles': articles})

    def post(self, request):
        tags = request.POST.get('tags')
        article = Article.objects.create(
            title=request.POST.get('title'),
            context=request.POST.get('context'),
            user=request.user
        )
        if tags:
            tag, created = Tag.objects.get_or_create(name=tags)
            article.tags.add(tag)
        return redirect('home')


class ArticleDetailsView(LoginRequiredMixin, View):
    login_url = 'login'

    def get(self, request, slug):
        article = get_object_or_404(Article, user=request.user, slug=slug)
        context = {
            'article': article,
        }
        return render(request, 'articles.html', context=context)

class ArticleEditView(LoginRequiredMixin,View):
    login_url = 'login'
    def get(self, request, slug):
        article = get_object_or_404(Article,user=request.user, slug=slug)

        context = {
            'article':article,
        }

        return render(request, 'edit.html', context=context)

    def post(self,request, slug):
        article = get_object_or_404(Article, user=request.user, slug=slug)
        article.title = request.POST.get('title')
        article.context = request.POST.get('context')
        article.save()
        tags_name = request.POST.get('tags')
        if tags_name:
            tag, created = Tag.objects.get_or_create(name=tags_name)
            article.tags.set([tag])
        return redirect('home')

class ArticleDeleteView(LoginRequiredMixin, View):
    login_url = 'login'
    def get(self, request, slug):
        article = get_object_or_404(Article, user=request.user, slug=slug)
        context={
            'article':article,
        }

        return render(request, 'delete.html', context=context)
    def post(self, request, slug):
        article=get_object_or_404(Article, user=request.user, slug=slug)
        article.delete()
        return redirect('home')