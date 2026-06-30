from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register, name='register'),
    
    # Dashboards
    path('dashboard/', views.dashboard, name='dashboard'),
    path('my-uploads/', views.my_uploads, name='my_uploads'),
    path('upload-paper/', views.upload_paper, name='upload_paper'),
    path('saved-papers/', views.saved_papers, name='saved_papers'),
]
