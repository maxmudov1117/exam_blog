from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User


class Tag(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


class Article(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255, blank=True, null=True)
    context = models.CharField(max_length=255, blank=True, null=True)
    tags = models.ManyToManyField(Tag, blank=True, related_name='articles')


    user = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateField(auto_now_add=True, blank=True, null=True)
    def save(self, *args, **kwargs):
        base_slug = slugify(self.title)
        unique_slug = base_slug
        count = 0

        while Article.objects.filter(slug=unique_slug).exists():
            unique_slug = base_slug + str(count)
            count += 1
        self.slug = unique_slug
        super().save( *args, **kwargs)
        
    def __str__(self):
        return self.title
