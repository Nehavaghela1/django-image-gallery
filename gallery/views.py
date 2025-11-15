from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView
from .models import GalleryImage
from django.views.decorators.http import require_POST
from django.contrib import messages


class GalleryListView(ListView):
    """
    ListView to display all gallery images.
    """
    model = GalleryImage
    template_name = 'gallery/gallery_list.html'
    context_object_name = 'images'
    paginate_by = 12  # Show 12 images per page
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_images'] = GalleryImage.objects.count()
        return context


def home_view(request):
    """
    Home page view with gallery preview.
    """
    recent_images = GalleryImage.objects.all()[:6]  # Show 6 most recent images
    total_images = GalleryImage.objects.count()
    
    context = {
        'recent_images': recent_images,
        'total_images': total_images,
    }
    return render(request, 'gallery/home.html', context)


@require_POST
def image_delete(request, pk):
    """
    Public endpoint to delete an image. This implementation allows any visitor
    to delete images (per user's request). The view deletes the file from
    storage and the database, then redirects back to the gallery list.
    """
    image = get_object_or_404(GalleryImage, pk=pk)
    # Delete file from storage first
    try:
        image.image.delete(save=False)
    except Exception:
        pass
    image.delete()
    messages.success(request, 'Image deleted')
    # Redirect back to gallery list
    return redirect('gallery:gallery_list')
