from django.urls import path
from .views import (
    ListPostsView, 
    CreatePostView, 
    UpdatePostView, 
    DeletePostView, 
    ListPostsPublicView, 
    DetailPostPublicView,
    like_post_view
)

urlpatterns = [
    path("", ListPostsView.as_view(), name="list_posts"),
    path("create", CreatePostView.as_view(), name="create_post"),
    path("update/<int:pk>", UpdatePostView.as_view(), name="update_post"),
    path("delete/<int:pk>", DeletePostView.as_view(), name="delete_post")
]

urlspublics = [
    path("", ListPostsPublicView.as_view(), name="posts"),
    path("<slug:slug>", DetailPostPublicView.as_view(), name="post_detail"),
    path("post/like/<str:slug>", like_post_view, name="like_post")
]