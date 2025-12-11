from django.urls import path
from .views import (
    ListCategoriesView,
    CreateCategoryView,
    UpdateCategoryView,
    ListTagsView,
    CreateTagView,
    UpdateTagView,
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
    path("delete/<int:pk>", DeletePostView.as_view(), name="delete_post"),
    path("categories/", ListCategoriesView.as_view(), name="list_categories"),
    path("categories/create", CreateCategoryView.as_view(), name="create_category"),
    path("categories/update/<int:pk>", UpdateCategoryView.as_view(), name="update_category"),
    path("tags/", ListTagsView.as_view(), name="list_tags"),
    path("tags/create", CreateTagView.as_view(), name="create_tag"),
    path("tags/update/<int:pk>", UpdateTagView.as_view(), name="update_tag"),
]

urlspublics = [
    path("", ListPostsPublicView.as_view(), name="posts"),
    path("<slug:slug>", DetailPostPublicView.as_view(), name="post_detail"),
    path("post/like/<str:slug>", like_post_view, name="like_post")
]