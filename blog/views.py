from django.shortcuts import render, redirect, get_object_or_404
from .models import Article

#Liste des articles

def liste_articles(request):
    articles = Article.objects.all()
    return render(request, 'blog/liste.html', {'articles': articles})


#Ajouter un article

def ajouter_article(request):
    if request.method == 'POST':
        titre = request.POST.get('titre')
        contenu = request.POST.get('contenu')

        Article.objects.create(titre=titre, contenu=contenu)
        return redirect('liste_articles')
    
    return render(request, 'blog/ajouter.html')
    
    # Modifier
def modifier_article(request, id):
    article = get_object_or_404(Article, id=id)

    if request.method == 'POST':
        article.titre = request.POST.get('titre')
        article.contenu = request.POST.get('contenu')
        article.save()
        return redirect('liste_articles')

    return render(request, 'blog/modifier.html', {'article': article})

# Supprimer
def supprimer_article(request, id):
    article = get_object_or_404(Article, id=id)
    article.delete()
    return redirect('liste_articles')