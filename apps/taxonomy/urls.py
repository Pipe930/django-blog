from django.urls import path
from .views import (
    ListCategoriesView,
    CreateCategoryView,
    UpdateCategoryView,
    DeleteCategoryView,
    ListTagsView,
    CreateTagView,
    UpdateTagView,
    DeleteTagView
)

urlpatterns = [    
    path("categories/", ListCategoriesView.as_view(), name="list_categories"),
    path("categories/create", CreateCategoryView.as_view(), name="create_category"),
    path("categories/update/<int:pk>", UpdateCategoryView.as_view(), name="update_category"),
    path("categories/delete/<int:pk>", DeleteCategoryView.as_view(), name="delete_category"),
    path("tags/", ListTagsView.as_view(), name="list_tags"),
    path("tags/create", CreateTagView.as_view(), name="create_tag"),
    path("tags/update/<int:pk>", UpdateTagView.as_view(), name="update_tag"),
    path("tags/delete/<int:pk>", DeleteTagView.as_view(), name="delete_tag")
]

