from django.shortcuts import render
from .scraper import scrape_propakistani_blogs

def blog_list(request):
    blogs = scrape_propakistani_blogs()
    return render(request, 'scraper/blog_list.html', {'blogs': blogs})
