# from django.shortcuts import render
# from django.http import JsonResponse
# from .models import Post
# from django.views.decorators.http import require_GET
# from django.views.decorators.csrf import csrf_exempt
# import json


# # Create your views here.
# @csrf_exempt #middleware to allow us to make api request from postman (outside the browser)
# def posts(request):
  
#   if request.method == 'GET':
#     posts = Post.objects.all().values("title", "content", "updated_at")
#     print(Post.objects.all())
#     return JsonResponse({"data": list(posts)})
  
#   elif request.method == 'POST':
#     try:
#       data = json.loads(request.body)
#       title = data.get('title')
#       content = data.get('content')
#       return JsonResponse({
#         "message": "تم إنشاء المنشور بنجاح",
#       }, status=201)
#     except KeyError:
#       # لو أرسل طلب بدون عنوان أو محتوى
#       return JsonResponse({
#         "message": "يجب إدخال عنوان و محتوى للمنشور"
#       }, status=400)
#     except json.JSONDecodeError:
#       # لو أرسل JSON صيغته مضروبة
#       return JsonResponse({
#         "message": "JSON غير صالح"
#       }, status=400)

# @csrf_exempt
# def post_detail(request, id): 
#   try:
#     post = Post.objects.get(id=id)
#   except Post.DoesNotExist:
#     return JsonResponse({
#       "message": "لم يتم العثور على المنشور"
#     }, status=404)
  
#   if request.method == 'GET':
#     return JsonResponse({
#       "data": {
#         "title": post.title,
#         "content": post.content,
#         "created_at": post.created_at,
#         "updated_at": post.updated_at
#       }
#     })

import json
from django.http import JsonResponse
from django.views import View  # نستدعي الكلاس الأساسي
from django.utils.decorators import method_decorator # أداة تطبيق المُغلفات على الكلاسات
from django.views.decorators.csrf import csrf_exempt
from .models import Post
from django.shortcuts import get_object_or_404

# ==========================================
# كلاس جلب الكل والإضافة (يعادل index و store)
# ==========================================
@method_decorator(csrf_exempt, name='dispatch')
class PostList(View):
    
    def get(self, request):
        posts = Post.objects.all().values("id", "title", "content", "updated_at")
        return JsonResponse({"data": list(posts)})
    
    def post(self, request):

        try:
            data = json.loads(request.body)
            title = data['title']
            content = data['content']
            
            # أنشأنا المنشور فعلياً في قاعدة البيانات
            new_post = Post.objects.create(title=title, content=content)
            
            return JsonResponse({
                "message": "تم إنشاء المنشور بنجاح",
                "data": {"id": new_post.id, "title": new_post.title}
            }, status=201)
            
        except KeyError:
            return JsonResponse({"message": "يجب إدخال عنوان ومحتوى للمنشور"}, status=400)
        except json.JSONDecodeError:
            return JsonResponse({"message": "JSON غير صالح"}, status=400)


# ==========================================
# كلاس عرض مقالة معينة (يعادل show)
# ==========================================
@method_decorator(csrf_exempt, name='dispatch')
class PostDetail(View):
    
    def get(self, request, id): 
        post = get_object_or_404(Post, id=id)

        return JsonResponse({
            "data": {
                "id": post.id,
                "title": post.title,
                "content": post.content,
                "created_at": post.created_at,
                "updated_at": post.updated_at
            }
        })


    def put(self, request, id):
        post = get_object_or_404(Post, id=id)
        # 1. نتأكد إن المنشور موجود أول (نفس طريقة الـ GET)
        
        
        # 2. نقرأ البيانات الجديدة من الطلب
        try:
            data = json.loads(request.body)
            
            # نحدث الخصائص (استخدمنا get عشان لو ما أرسل حقل معين، نحتفظ بالقيمة القديمة)
            post.title = data.get('title', post.title)
            post.content = data.get('content', post.content)
            
            # نحفظ التعديلات في قاعدة البيانات
            post.save()
            
            return JsonResponse({
                "message": "تم تحديث المنشور بنجاح",
                "data": {
                    "id": post.id,
                    "title": post.title,
                    "content": post.content,
                    "updated_at": post.updated_at
                }
            })
            
        except json.JSONDecodeError:
            return JsonResponse({"message": "JSON غير صالح"}, status=400)

    def delete(self, request, id):
        # سطر واحد يغنيك عن الـ try و except و DoesNotExist!
        post = get_object_or_404(Post, id=id) 
        
        # 2. نحذف المنشور من قاعدة البيانات
        post.delete()
        
        return JsonResponse({"message": "تم حذف المنشور بنجاح"}, status=200)