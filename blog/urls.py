from django.urls import path
from . import views


urlpatterns = [
    # لاحظ إضافة .as_view() في نهاية استدعاء الكلاس
    path('api/posts/', views.PostList.as_view(), name='posts-list'),
    path('api/posts/<int:id>/', views.PostDetail.as_view(), name='post-detail'),
]