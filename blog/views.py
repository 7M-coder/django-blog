from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Post
from .serializers import PostSerializer

# =========================================================
# الكلاس الأول: للتعامل مع القائمة كاملة (يعادل index و store)
# الرابط: /api/posts/
# =========================================================
class PostList(APIView):
    
    # دالة جلب كل المقالات (GET)
    def get(self, request):
        posts = Post.objects.all()
        # نمرر المقالات للـ Serializer عشان يحولها JSON
        # many=True ضرورية هنا لأننا نمرر مصفوفة (QuerySet) مو كائن واحد
        serializer = PostSerializer(posts, many=True)
        return Response({"data": serializer.data})
    
    # دالة إنشاء مقالة جديدة (POST)
    def post(self, request):
        # نمرر البيانات اللي جاية من الطلب (سواء JSON أو Form) للـ Serializer
        serializer = PostSerializer(data=request.data)
        
        # الفالديشن التلقائي (يتأكد من الحقول المطلوبة وطول النص وغيره)
        if serializer.is_valid():
            serializer.save() # يحفظ في الداتابيس مباشرة
            return Response({
                "message": "تم إنشاء المنشور بنجاح", 
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)
            
        # لو الفالديشن فشل، نرجع الأخطاء (تعادل استجابة 422)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# =========================================================
# الكلاس الثاني: للتعامل مع مقالة مفردة (يعادل show, update, destroy)
# الرابط: /api/posts/<id>/
# =========================================================
class PostDetail(APIView):
    
    # دالة جلب مقالة واحدة (GET)
    def get(self, request, id):
        # الأداة السحرية: تجيب المقالة أو ترجع 404 فوراً
        post = get_object_or_404(Post, id=id)
        
        # نحول المقالة لـ JSON (بدون many=True لأنها مقالة وحدة)
        serializer = PostSerializer(post)
        return Response({"data": serializer.data})

    # دالة تعديل مقالة (PUT)
    def put(self, request, id):
        post = get_object_or_404(Post, id=id)
        
        # نمرر الكائن القديم، والبيانات الجديدة للـ Serializer
        # عشان يعرف إنه جالس يسوي "تحديث" مو "إنشاء"
        serializer = PostSerializer(post, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "تم تحديث المنشور بنجاح",
                "data": serializer.data
            })
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # دالة حذف مقالة (DELETE)
    def delete(self, request, id):
        post = get_object_or_404(Post, id=id)
        post.delete()
        return Response({"message": "تم حذف المنشور بنجاح"}, status=status.HTTP_200_OK)