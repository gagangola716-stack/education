from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from papers.models import Paper
from papers.forms import PaperUploadForm
from interactions.models import Bookmark

def register(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

@login_required
def dashboard(request):
    # If admin, redirect to Django admin or custom admin dashboard
    if request.user.is_staff:
        # We'll just show the user dashboard for now, they can click "Admin Panel"
        pass
        
    recent_uploads = Paper.objects.filter(uploaded_by=request.user).order_by('-upload_date')[:5]
    saved_count = Bookmark.objects.filter(user=request.user).count()
    
    context = {
        'recent_uploads': recent_uploads,
        'saved_count': saved_count,
        'upload_count': Paper.objects.filter(uploaded_by=request.user).count(),
    }
    return render(request, 'accounts/dashboard.html', context)

@login_required
def my_uploads(request):
    papers = Paper.objects.filter(uploaded_by=request.user).order_by('-upload_date')
    return render(request, 'accounts/my_uploads.html', {'papers': papers})

@login_required
def upload_paper(request):
    if request.method == 'POST':
        form = PaperUploadForm(request.POST, request.FILES)
        if form.is_valid():
            paper = form.save(commit=False)
            paper.uploaded_by = request.user
            paper.status = 'PENDING'
            paper.save()
            return redirect('my_uploads')
    else:
        form = PaperUploadForm()
    return render(request, 'accounts/upload_paper.html', {'form': form})

@login_required
def saved_papers(request):
    bookmarks = Bookmark.objects.filter(user=request.user).select_related('paper')
    return render(request, 'accounts/saved_papers.html', {'bookmarks': bookmarks})
