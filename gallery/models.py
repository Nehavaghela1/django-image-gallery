from django.db import models
from django.urls import reverse


class GalleryImage(models.Model):
    """
    Model to store gallery images with titles.
    """
    title = models.CharField(
        max_length=200, 
        help_text="Title or description of the image"
    )
    image = models.ImageField(
        upload_to='uploads/gallery/',
        help_text="Upload an image file (JPG, PNG, etc.)"
    )
    uploaded_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-uploaded_at']  # Show newest images first
        verbose_name = "Gallery Image"
        verbose_name_plural = "Gallery Images"
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('gallery:gallery_list')
