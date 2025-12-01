from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_articles, name='liste_articles'),
    path('ajouter/', views.ajouter_article, name='ajouter_article'),
    path('modifier/<int:id>/', views.modifier_article, name='modifier_article'),
    path('supprimer/<int:id>/', views.supprimer_article, name='supprimer_article'),
]
