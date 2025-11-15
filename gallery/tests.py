from django.test import TestCase, Client
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from gallery.models import GalleryImage
from django.contrib.auth.models import User
import os


class GalleryImageModelTests(TestCase):
    """Test cases for the GalleryImage model."""
    
    def setUp(self):
        """Set up test data."""
        # Create a simple test image file
        self.test_image = SimpleUploadedFile(
            name='test_image.jpg',
            content=b'\x47\x49\x46\x38\x39\x61\x01\x00\x01\x00\x00\x00\x00\x21\xf9\x04\x01\x00\x00\x00\x00\x2c\x00\x00\x00\x00\x01\x00\x01\x00\x00\x02\x02\x04\x01\x00\x3b',
            content_type='image/jpeg'
        )
    
    def test_gallery_image_creation(self):
        """Test creating a GalleryImage instance."""
        image = GalleryImage.objects.create(
            title='Test Image',
            image=self.test_image
        )
        
        self.assertEqual(image.title, 'Test Image')
        self.assertTrue(image.image)
        self.assertIsNotNone(image.uploaded_at)
    
    def test_gallery_image_str_representation(self):
        """Test the string representation of GalleryImage."""
        image = GalleryImage.objects.create(
            title='Test Image Title',
            image=self.test_image
        )
        
        self.assertEqual(str(image), 'Test Image Title')
    
    def test_gallery_image_ordering(self):
        """Test that images are ordered by upload date (newest first)."""
        import time
        
        # Create two images with a small delay
        image1 = GalleryImage.objects.create(
            title='First Image',
            image=SimpleUploadedFile('img1.jpg', b'content1', content_type='image/jpeg')
        )
        
        # Small delay to ensure different timestamps
        time.sleep(0.01)
        
        image2 = GalleryImage.objects.create(
            title='Second Image',
            image=SimpleUploadedFile('img2.jpg', b'content2', content_type='image/jpeg')
        )
        
        # Get all images
        images = GalleryImage.objects.all()
        
        # Second image should come first (newest first)
        self.assertEqual(images[0], image2)
        self.assertEqual(images[1], image1)


class GalleryViewTests(TestCase):
    """Test cases for gallery views."""
    
    def setUp(self):
        """Set up test client and data."""
        self.client = Client()
        
        # Create test images
        self.image1 = GalleryImage.objects.create(
            title='Test Image 1',
            image=SimpleUploadedFile('test1.jpg', b'content1', content_type='image/jpeg')
        )
        self.image2 = GalleryImage.objects.create(
            title='Test Image 2',
            image=SimpleUploadedFile('test2.jpg', b'content2', content_type='image/jpeg')
        )
    
    def test_home_page_loads(self):
        """Test that the home page loads successfully."""
        response = self.client.get(reverse('gallery:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Welcome to Simple Image Gallery')
    
    def test_gallery_list_page_loads(self):
        """Test that the gallery list page loads successfully."""
        response = self.client.get(reverse('gallery:gallery_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Image Gallery')
    
    def test_home_page_shows_recent_images(self):
        """Test that home page displays recent images."""
        response = self.client.get(reverse('gallery:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Image 1')
        self.assertContains(response, 'Test Image 2')
    
    def test_gallery_list_shows_all_images(self):
        """Test that gallery list shows all images."""
        response = self.client.get(reverse('gallery:gallery_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Image 1')
        self.assertContains(response, 'Test Image 2')
    
    def test_gallery_list_pagination(self):
        """Test pagination functionality."""
        # Create many images to test pagination
        for i in range(15):
            GalleryImage.objects.create(
                title=f'Bulk Image {i}',
                image=SimpleUploadedFile(f'bulk{i}.jpg', f'content{i}'.encode(), content_type='image/jpeg')
            )
        
        response = self.client.get(reverse('gallery:gallery_list'))
        self.assertEqual(response.status_code, 200)
        
        # Should have pagination with 12 images per page
        self.assertTrue(response.context['is_paginated'])
        self.assertEqual(len(response.context['images']), 12)
    
    def test_empty_gallery_shows_message(self):
        """Test that empty gallery shows appropriate message."""
        # Delete all images
        GalleryImage.objects.all().delete()
        
        response = self.client.get(reverse('gallery:gallery_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'No Images in Gallery')


class GalleryURLTests(TestCase):
    """Test URL routing for gallery app."""
    
    def test_home_url_resolves(self):
        """Test that home URL resolves correctly."""
        url = reverse('gallery:home')
        self.assertEqual(url, '/')
    
    def test_gallery_list_url_resolves(self):
        """Test that gallery list URL resolves correctly."""
        url = reverse('gallery:gallery_list')
        self.assertEqual(url, '/gallery/')
    
    def test_urls_use_correct_views(self):
        """Test that URLs use the correct view functions."""
        from django.urls import resolve
        from gallery import views
        
        # Test home URL
        resolver = resolve('/')
        self.assertEqual(resolver.func, views.home_view)
        
        # Test gallery list URL
        resolver = resolve('/gallery/')
        self.assertEqual(resolver.func.__name__, views.GalleryListView.as_view().__name__)
