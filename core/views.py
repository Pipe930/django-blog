from django.views.generic import TemplateView
from django.contrib.auth import get_user_model
from apps.posts.models import Post, Comment
from django.contrib.auth.mixins import LoginRequiredMixin

User = get_user_model()

class HomeView(TemplateView):
    template_name = "index.html"

class AboutView(TemplateView):
    template_name = "pages/about.html"

class DashboardView(LoginRequiredMixin, TemplateView):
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