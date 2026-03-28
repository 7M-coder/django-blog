from rest_framework import generics
from .models import Post
from .serializers import PostSerializer

# =========================================================
# جلب الكل + إنشاء جديد (GET & POST)
# =========================================================
class PostList(generics.ListCreateAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer

# =========================================================
# جلب مقالة، تعديل، حذف (GET, PUT, DELETE)
# =========================================================
class PostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Post.objects.all()
    serializer_class = PostSerializer
    lookup_field = 'id'  # ركز على هذا السطر، بيحدد كيفية البحث عن المقال
