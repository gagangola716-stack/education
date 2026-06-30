from django.contrib import admin
from .models import Comment, Rating, Bookmark, DownloadHistory

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user', 'paper', 'created_at', 'is_spam')
    list_filter = ('is_spam', 'created_at')
    search_fields = ('content', 'user__username', 'paper__title')

@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'paper', 'score', 'created_at')
    list_filter = ('score', 'created_at')

@admin.register(Bookmark)
class BookmarkAdmin(admin.ModelAdmin):
    list_display = ('user', 'paper', 'created_at')

@admin.register(DownloadHistory)
class DownloadHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'paper', 'downloaded_at')
