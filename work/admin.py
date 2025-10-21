from django.contrib import admin
from .models import Category, Post,Response

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'categories'] 
    filter_horizontal = ['category']
    
    def categories(self, obj):
        return ", ".join([cat.name for cat in obj.category.all()])
    categories.short_description = "Категории"   
    
    def save_model(self, request, obj, form, change):
        if not obj.author:  
            obj.author = request.user  
        super().save_model(request, obj, form, change)

@admin.register(Response)
class Respdmin(admin.ModelAdmin):
        list_display = ['text', 'user'] 


    