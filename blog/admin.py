from django.contrib import admin
from .models import Post, Author, Tags, Comments

# Register your models here.

class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "date", "author",)
    list_filter = ("author","tags","date")
    prepopulated_fields = {"slug" : ("title",)}

class CommentAdmin(admin.ModelAdmin):
    list_display = ("user_name", "post")

admin.site.register(Post, PostAdmin)
admin.site.register(Author)
admin.site.register(Tags)
admin.site.register(Comments, CommentAdmin)