from django.contrib import admin
from .models import *

class PostAdmin(admin.ModelAdmin):
    list_filter=["author","date","tags"]
    list_display=["author","date","title","excerpt"]
    prepopulated_fields={"slug":["title"]}


class AuthorAdmin(admin.ModelAdmin):
    list_display=["first_name","last_name","email"]
    
    

class TagAdmin(admin.ModelAdmin):
    list_display=["caption",]

admin.site.register(Posts,PostAdmin)
admin.site.register(Author,AuthorAdmin)
admin.site.register(Tag,TagAdmin)
