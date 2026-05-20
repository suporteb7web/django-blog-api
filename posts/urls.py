from django.urls import path
from .views import CategoryViewSet, CommentViewSet, PostViewSet
from rest_framework.routers import DefaultRouter
from rest_framework_nested import routers

router = DefaultRouter(trailing_slash=False)
router.register('posts', PostViewSet, basename='post')
router.register('categories', CategoryViewSet, basename='category')

posts_router = routers.NestedDefaultRouter(router, 'posts', lookup='post')
posts_router.register('comments', CommentViewSet, basename='post-comments')

urlpatterns = router.urls + posts_router.urls