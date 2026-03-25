from django.db import models

class Post(models.Model): 
    # All required by default
    title = models.CharField(max_length=62)
    content = models.TextField() 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title + ' ' + self.content[:100]