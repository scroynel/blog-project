from django.urls import path
from .views import MainView, CreateCommentView, TogglePostLikeView


urlpatterns = [
    path('', MainView.as_view(), name='main'),
    path('posts/<uuid:post_id>/comment/', CreateCommentView.as_view(), name='create_comment'),
    path('posts/<uuid:post_id>/like/', TogglePostLikeView.as_view(), name='toggle_post_like')
]