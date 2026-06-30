from django.shortcuts import render
from .models import Category, Paper

def homepage(request):
    categories = Category.objects.all()[:8]
    latest_papers = Paper.objects.filter(status='APPROVED').order_by('-upload_date')[:6]
    trending_papers = Paper.objects.filter(status='APPROVED').order_by('-view_count')[:6]
    
    context = {
        'categories': categories,
        'latest_papers': latest_papers,
        'trending_papers': trending_papers,
    }
    return render(request, 'papers/homepage.html', context)
