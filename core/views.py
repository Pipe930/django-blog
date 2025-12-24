from django.views.generic import TemplateView
from django.contrib.auth import get_user_model
from apps.posts.models import Post, Comment, Category
from apps.roles.mixin import AdminPanelAccessMixin

User = get_user_model()

class HomeView(TemplateView):
    template_name = "index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        posts_recent = Post.objects.filter(published=True).order_by("-created_at")[:3]
        categories = Category.objects.all()

        context.update({
            "posts_recent": posts_recent,
            "categories": categories
        })
        return context

class AboutView(TemplateView):
    template_name = "pages/about.html"

class DashboardView(AdminPanelAccessMixin, TemplateView):
    template_name = "dashboard.html"

    def get_context_data(self, **kwargs):

        context = super().get_context_data(**kwargs)
        posts = Post.objects.all()[:10]
        context.update({
            "posts_count": Post.objects.count(),
            "users_count": User.objects.count(),
            "comments_count": Comment.objects.count(),
            "posts": posts
        })

        return context