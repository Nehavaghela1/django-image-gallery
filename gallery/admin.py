from django.contrib import admin
from django.utils.html import format_html
from .models import GalleryImage


@admin.register(GalleryImage)
class GalleryImageAdmin(admin.ModelAdmin):
    """
    Admin interface for GalleryImage model.
    """
    list_display = ('title', 'image_preview', 'uploaded_at', 'image_info')
    list_filter = ('uploaded_at',)
    search_fields = ('title',)
    readonly_fields = ('uploaded_at', 'image_preview_large')
    date_hierarchy = 'uploaded_at'
    
    # Custom ordering - newest first
    ordering = ['-uploaded_at']
    
    # How many images to show per page
    list_per_page = 20
    
    def image_preview(self, obj):
        """
        Display a small thumbnail of the image in the admin list.
        """
        if obj.image:
            return format_html(
                '<img src="{}" width="50" height="50" style="object-fit: cover; border-radius: 4px;" />',
                obj.image.url
            )
        return "No Image"
    
    image_preview.short_description = 'Preview'
    
    def image_preview_large(self, obj):
        """
        Display a larger preview of the image in the admin detail view.
        """
        if obj.image:
            return format_html(
                '<img src="{}" style="max-width: 300px; max-height: 300px; object-fit: contain;" />',
                obj.image.url
            )
        return "No Image"
    
    image_preview_large.short_description = 'Image Preview'
    
    def image_info(self, obj):
        """
        Display image file information.
        """
        if obj.image:
            try:
                # Get file size in KB
                size_kb = obj.image.size / 1024
                return f"{size_kb:.1f} KB"
            except:
                return "Size unknown"
        return "No file"
    
    image_info.short_description = 'File Size'
