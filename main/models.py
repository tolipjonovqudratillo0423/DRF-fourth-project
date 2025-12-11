from django.db import models
from django.utils.text import slugify
# Create your models here.
class Category(models.Model):
    title = models.CharField(max_length=100)
    slug = models.SlugField(max_length=555)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
    def save(self, *args, **kwargs):
        if not self.slug:  # если slug пустой
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
class Movie(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255)
    description = models.TextField()
    poster = models.FileField(upload_to='movie_poster/',null=True,blank=True)
    views = models.PositiveBigIntegerField()
    category = models.ForeignKey(Category,on_delete=models.CASCADE)
    star = models.PositiveSmallIntegerField()
    duration = models.TimeField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
    def save(self, *args, **kwargs):
        if not self.slug:  # если slug пустой
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

