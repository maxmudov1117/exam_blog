from django.urls import path
from .views import *

urlpatterns = [
    path('articles/<slug:slug>/', ArticleDetailsView.as_view(), name='article-details'),
    path('articles/<slug:slug>/edit/', ArticleEditView.as_view(), name='article-edit'),
    path('articles/<slug:slug>/delete/confirm/', ArticleDeleteView.as_view(), name='article-delete')
]