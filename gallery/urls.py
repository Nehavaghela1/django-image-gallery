from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('gallery/', views.GalleryListView.as_view(), name='gallery_list'),
    path('image/<int:pk>/delete/', views.image_delete, name='image_delete'),
]