from django.db import models
from django.conf import settings
from ckeditor.fields import RichTextField

class Category(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    class Meta:
        verbose_name_plural = 'Categories'
        
    def __str__(self):
        return self.name

class Paper(models.Model):
    DIFFICULTY_CHOICES = (
        ('EASY', 'Easy'),
        ('MEDIUM', 'Medium'),
        ('HARD', 'Hard'),
    )
    
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
    )

    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, max_length=255)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='papers')
    exam = models.CharField(max_length=100, blank=True)
    subject = models.CharField(max_length=100, blank=True)
    year = models.IntegerField(null=True, blank=True)
    language = models.CharField(max_length=50, default='English')
    
    description = RichTextField(blank=True, null=True)
    
    pdf_file = models.FileField(upload_to='papers/pdfs/')
    answer_key_pdf = models.FileField(upload_to='papers/answers/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='papers/thumbnails/', blank=True, null=True)
    
    tags = models.CharField(max_length=255, blank=True, help_text="Comma separated tags")
    difficulty = models.CharField(max_length=10, choices=DIFFICULTY_CHOICES, default='MEDIUM')
    
    download_count = models.IntegerField(default=0)
    view_count = models.IntegerField(default=0)
    
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='uploaded_papers')
    upload_date = models.DateTimeField(auto_now_add=True)
    
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='PENDING')
    
    extracted_text = models.TextField(blank=True, null=True, help_text="Auto-extracted text for search")
    
    def __str__(self):
        return self.title
