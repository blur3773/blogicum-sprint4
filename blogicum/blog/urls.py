from django.urls import path

from . import views

app_name = 'blog'
post = 'posts/<int:post_id>/'

urlpatterns = [
    path('', views.index, name='index'),
    path('category/<slug:category_slug>/', views.category_posts,
         name='category_posts'),
    path('profile/<str:username>/', views.profile, name='profile'),
    path('edit_profile/', views.edit_profile, name='edit_profile'),
    path('posts/create/', views.post_form, name='create_post'),
    path(post, views.post_detail, name='post_detail'),
    path(post + 'edit/', views.post_form, name='edit_post'),
    path(post + 'delete/', views.delete_post, name='delete_post'),
    path(post + 'comment/', views.add_comment, name='add_comment'),
    path(post + 'edit_comment/<int:comment_id>/', views.change_comment,
         name='edit_comment'),
    path(post + 'delete_comment/<int:comment_id>/', views.change_comment,
         {'delete': True}, name='delete_comment'),
]
