from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = '__all__'  # هذي الكلمة السحرية تجيب كل حقول المودل تلقائياً
        # أو تقدر تحددها يدوياً: fields = ['id', 'title', 'content', 'created_at']