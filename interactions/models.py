from django.db import models
from django.conf import settings
from papers.models import Paper

class Comment(models.Model):
    paper = models.ForeignKey(Paper, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, related_name='replies')
    created_at = models.DateTimeField(auto_now_add=True)
    is_spam = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Comment by {self.user.username} on {self.paper.title}"

class Rating(models.Model):
    paper = models.ForeignKey(Paper, on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    score = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('paper', 'user')

class Bookmark(models.Model):
    paper = models.ForeignKey(Paper, on_delete=models.CASCADE, related_name='bookmarked_by')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bookmarks')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('paper', 'user')

class DownloadHistory(models.Model):
    paper = models.ForeignKey(Paper, on_delete=models.CASCADE, related_name='downloads')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='download_history', null=True, blank=True)
    downloaded_at = models.DateTimeField(auto_now_add=True)
