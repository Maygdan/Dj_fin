from django.db import models
from django.core.validators import MaxLengthValidator, MinLengthValidator, MaxValueValidator, MinValueValidator, FileExtensionValidator
from django.contrib.auth.models import User
from PIL import Image as PILImage
import os

class Category(models.Model):
    name = models.CharField(blank=False, unique=True, max_length=32)

    def __str__(self):
        return self.name

class Post(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID')
    title = models.CharField(
        validators=[MinLengthValidator(1, message='Название не должно быть пустым')],
        max_length=255,
        blank=False,
        verbose_name='Заголовок'
    )
    text = models.TextField(
        validators=[MinLengthValidator(1, message='Текст не должен быть пустым')],
        blank=False,
        null=False,
        verbose_name='Текст поста'
    )
    author = models.ForeignKey(User, on_delete=models.CASCADE,blank=True, null=True, verbose_name='Автор') 
    category = models.ManyToManyField(Category, blank=False, verbose_name='Категории')
    date = models.DateTimeField(auto_now_add=True, verbose_name='Дата публикации')
    image = models.ImageField(
        upload_to='photo/public/', 
        blank=True, 
        validators=[FileExtensionValidator(allowed_extensions=['jpeg', 'png', 'jpg'])],
        verbose_name='Изображение'
    )
    video = models.FileField(
        upload_to='video/', 
        blank=True, 
        validators=[FileExtensionValidator(allowed_extensions=['mp4', 'avi', 'mov'])],
        verbose_name='Видео'
    )

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.image:
            try:
                img = PILImage.open(self.image.path)
                if img.width > 800 or img.height > 800:
                    img.thumbnail((800, 800), PILImage.Resampling.LANCZOS)  
                    img.save(self.image.path, optimize=True, quality=85)  
            except Exception as e:
                print(f"Ошибка обработки изображения: {e}") 
    
    def delete(self, *args, **kwargs):
        if self.image and os.path.isfile(self.image.path):
            try:
                os.remove(self.image.path)
            except OSError:
                pass 
        if self.video and os.path.isfile(self.video.path):
            try:
                os.remove(self.video.path)
            except OSError:
                pass
        super().delete(*args, **kwargs)

class Response(models.Model):
    id = models.AutoField(primary_key=True, verbose_name='ID')
    post = models.ForeignKey('Post', on_delete=models.CASCADE, related_name='responses', verbose_name='Пост')
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Автор отклика')
    text = models.TextField(
        blank=False,  
        validators=[MinLengthValidator(1, 'Текст отклика не должен быть пустым')],  
        verbose_name='Текст отклика'
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    accepted = models.BooleanField(default=False) 

    class Meta:
        verbose_name = 'Отклик'
        verbose_name_plural = 'Отклики'
        ordering = ['-created_at']
        unique_together = ['post', 'user']

    def __str__(self):
        return f'Отклик от {self.user.username} на "{self.post.title}"'

