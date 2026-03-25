from django.urls import path
from . import views

# urlpatterns = [
#     path('api/posts/', views.posts, name='post-list'),
#     path('api/posts/<int:id>/', views.post_detail, name='post-detail'),
# ]

urlpatterns = [
    # لاحظ إضافة .as_view() في نهاية استدعاء الكلاس
    path('api/posts/', views.PostList.as_view(), name='posts-list'),
    path('api/posts/<int:id>/', views.PostDetail.as_view(), name='post-detail'),
]