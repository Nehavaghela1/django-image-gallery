# My Memories - Django Image Gallery 🎨

A beautiful Django web application featuring image uploads, media handling, and a colorful gallery with smooth animations, lightbox functionality, and easy deletion options.

## ⚠️ Security Notice

**IMPORTANT:** This repository does not include:
- `db.sqlite3` - Database file (contains user data)
- `/media` folder - Uploaded images
- `.env` file - Environment variables and secrets

**For Development Setup:** 
- Copy `.env.example` to `.env` and update with your settings
- Create a superuser: `python manage.py createsuperuser`
- Never commit sensitive credentials to version control

## 🚀 Quick Start Commands

```bash
# Clone the repository
git clone <your-repo-url>
cd "5. Simple Image Gallery"

# Create virtual environment (recommended)
python -m venv venv
venv\Scripts\activate  # On Windows
# source venv/bin/activate  # On macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Setup environment variables
copy .env.example .env  # On Windows
# cp .env.example .env  # On macOS/Linux
# Edit .env and update SECRET_KEY and other settings

# Setup database
python manage.py makemigrations
python manage.py migrate

# Create admin user (interactive)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

**🌐 Access URLs:**
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## 🎨 Design Features

### Color Palette
- **Primary Pink**: #ff6b9d
- **Secondary Purple**: #9b59b6
- **Accent Blue**: #74b9ff
- **Warm Yellow**: #ffd166
- **Cream Background**: #fff7ed

### Visual Elements
- **Playfair Display font** for elegant headings
- **Poppins font** for clean, modern body text
- **Smooth hover animations** with scale and shadow effects
- **Colorful gradient backgrounds** (hero section)
- **Modern card-based design** with soft shadows
- **Pinterest-style responsive grid**
- **Lightbox gallery** for immersive image viewing
- **One-click delete** with confirmation prompt

## 🌟 Key Features

- **Image Upload**: Easy image uploading through Django admin interface
- **Media File Handling**: Proper configuration of MEDIA_URL and MEDIA_ROOT
- **Responsive Gallery**: Bootstrap-powered responsive image grid
- **Lightbox View**: Click images to view in full-size overlay
- **Pagination**: Automatic pagination for large galleries
- **Admin Interface**: Custom Django admin with image previews
- **Professional UI**: Modern design with animations and hover effects

## 📋 Project Structure

```
5. Simple Image Gallery/
├── manage.py                     # Django management script
├── requirements.txt              # Python dependencies
├── README.md                    # This file
├── db.sqlite3                   # SQLite database (created after migration)
├── media/                       # Uploaded images directory (created automatically)
│   └── uploads/gallery/         # Gallery images storage
├── gallery/                     # Main gallery app
│   ├── __init__.py
│   ├── admin.py                # Admin interface with image previews
│   ├── apps.py                 # App configuration
│   ├── models.py               # GalleryImage model
│   ├── urls.py                 # URL routing
│   ├── views.py                # ListView and home view
│   └── migrations/             # Database migration files
│       ├── __init__.py
│       └── 0001_initial.py
├── gallery_project/            # Project settings
│   ├── __init__.py
│   ├── settings.py             # Django settings with media configuration
│   ├── urls.py                 # Main URL configuration with media serving
│   └── wsgi.py                 # WSGI configuration
└── templates/gallery/          # HTML templates
    ├── base.html               # Base template with Bootstrap and lightbox
    ├── home.html               # Homepage with recent images
    └── gallery_list.html       # Full gallery with pagination
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Extract/Download the Project**
   ```powershell
   # Navigate to the project directory
   cd "C:\path\to\5. Simple Image Gallery"
   ```

2. **Create Virtual Environment** (Recommended)
   ```powershell
   # Create virtual environment
   python -m venv gallery_env
   
   # Activate virtual environment
   # On Windows:
   gallery_env\Scripts\activate
   
   # You should see (gallery_env) in your prompt
   ```

3. **Install Dependencies**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Setup Database**
   ```powershell
   # Create migration files (already included)
   python manage.py makemigrations
   
   # Apply migrations to create database tables
   python manage.py migrate
   ```

5. **Create Admin User**
   ```powershell
   python manage.py createsuperuser
   # Follow prompts to create username, email, and password
   ```

6. **Run Development Server**
   ```powershell
   python manage.py runserver
   ```

7. **Access the Application**
   - **Homepage**: http://127.0.0.1:8000/
   - **Gallery**: http://127.0.0.1:8000/gallery/
   - **Admin Interface**: http://127.0.0.1:8000/admin/

## 🎯 How to Use

### For Users
1. Visit the homepage at http://127.0.0.1:8000/
2. View recent images on the homepage
3. Click "View Gallery" to see all images
4. Click any image to view it in lightbox mode
5. Use pagination to browse through multiple pages of images
6. Click outside the lightbox or press Escape to close it

### For Administrators
1. Access the admin interface at http://127.0.0.1:8000/admin/
2. Log in with your superuser credentials
3. Click on "Gallery Images" to manage images
4. Click "Add Gallery Image" to upload new images
5. Features available:
   - Upload images with titles
   - View image thumbnails in list view
   - See file size information
   - Search and filter images by upload date
   - Edit or delete existing images

## 🛠️ Technical Details

### Models (`gallery/models.py`)
```python
class GalleryImage(models.Model):
    title = models.CharField(max_length=200)           # Image title/description
    image = models.ImageField(upload_to='uploads/gallery/')  # Image file
    uploaded_at = models.DateTimeField(auto_now_add=True)    # Upload timestamp
```

### Key Components

#### Media Configuration (`gallery_project/settings.py`)
```python
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
```

#### Image Upload Directory
- Images are stored in `media/uploads/gallery/`
- Django automatically creates this directory structure
- Files are served during development via URL configuration

#### Views (`gallery/views.py`)
- **GalleryListView**: Class-based ListView with pagination (12 images per page)
- **home_view**: Function-based view showing recent 6 images

#### Admin Interface (`gallery/admin.py`)
- **Custom List Display**: Shows title, thumbnail, upload date, and file size
- **Image Previews**: Small thumbnails in list view, large preview in detail view
- **Search and Filter**: Search by title, filter by upload date
- **File Information**: Displays file size in KB

### Frontend Features

#### Bootstrap Components Used
- **Responsive Grid**: 12-column Bootstrap grid system
- **Cards**: Image containers with titles and dates
- **Navigation**: Fixed top navigation bar
- **Pagination**: Bootstrap pagination components
- **Lightbox**: Custom JavaScript lightbox implementation
- **Icons**: Bootstrap Icons for visual enhancement

#### Responsive Design
- **Mobile-First**: Designed for all screen sizes
- **Grid Breakpoints**: 
  - XL screens: 4 images per row
  - Large screens: 3 images per row
  - Medium screens: 2 images per row
  - Small screens: 1 image per row

#### Lightbox Functionality
- **Click to Expand**: Click any image to view full-size
- **Keyboard Support**: Press Escape to close
- **Smooth Animations**: CSS transitions for professional feel
- **Background Overlay**: Dark semi-transparent background

## 🎨 Customization

### Adding New Features

1. **Image Categories**
   ```python
   # Add to models.py
   category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
   ```

2. **Image Descriptions**
   ```python
   # Add to models.py
   description = models.TextField(blank=True)
   ```

3. **Image Likes/Views**
   ```python
   # Add to models.py
   views = models.PositiveIntegerField(default=0)
   likes = models.PositiveIntegerField(default=0)
   ```

### Styling Customization
- **Colors**: Modify CSS custom properties in base.html
- **Layout**: Adjust Bootstrap grid classes in templates
- **Animations**: Modify CSS transitions and hover effects

### Configuration Options
- **Pagination**: Change `paginate_by` in GalleryListView
- **Upload Directory**: Modify `upload_to` in GalleryImage model
- **Image Sizes**: Add image processing with Pillow
- **File Types**: Add file validation in forms

## 🧪 Testing

### Manual Testing Steps
1. **Homepage Access**: Verify homepage loads with proper styling
2. **Empty State**: Test gallery when no images are uploaded
3. **Admin Upload**: 
   - Upload various image formats (JPG, PNG, GIF)
   - Test with different file sizes
   - Verify image previews in admin
4. **Gallery Display**: 
   - Check responsive layout on different screen sizes
   - Test pagination with multiple images
   - Verify lightbox functionality
5. **Navigation**: Test all navigation links and buttons

### Test Data Creation
```powershell
# Access Django shell to create test data
python manage.py shell

# In the shell:
from gallery.models import GalleryImage
from django.core.files.uploadedfile import SimpleUploadedFile

# Create test image (you need actual image files)
with open('path/to/test/image.jpg', 'rb') as f:
    GalleryImage.objects.create(
        title="Test Image",
        image=SimpleUploadedFile("test.jpg", f.read(), content_type="image/jpeg")
    )
```

## 📝 Learning Objectives

This project demonstrates:
- **Django ImageField**: Handling file uploads in Django
- **Media Files**: Configuring MEDIA_URL and MEDIA_ROOT
- **File Storage**: Understanding Django's file storage system
- **Admin Customization**: Creating user-friendly admin interfaces
- **ListView**: Using Django's generic class-based views
- **Pagination**: Implementing pagination for large datasets
- **Responsive Design**: Creating mobile-friendly layouts
- **JavaScript Integration**: Adding interactive features with JS
- **URL Configuration**: Setting up media file serving
- **Template Inheritance**: Organizing templates efficiently

## 🔧 Advanced Configuration

### Production Settings

For production deployment, consider these settings:

```python
# settings.py
DEBUG = False
ALLOWED_HOSTS = ['yourdomain.com']

# Use cloud storage for media files
DEFAULT_FILE_STORAGE = 'storages.backends.s3boto3.S3Boto3Storage'
AWS_STORAGE_BUCKET_NAME = 'your-bucket-name'
```

### Image Processing

Add image processing with Pillow:

```python
# models.py
from PIL import Image
import os

def save(self, *args, **kwargs):
    super().save(*args, **kwargs)
    
    # Resize image
    img = Image.open(self.image.path)
    if img.height > 800 or img.width > 800:
        output_size = (800, 800)
        img.thumbnail(output_size)
        img.save(self.image.path)
```

### Security Considerations

```python
# settings.py
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB

# Allowed file extensions
ALLOWED_IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif']
```

## 🐛 Troubleshooting

### Common Issues

1. **Pillow Installation Errors**
   ```powershell
   # On Windows, you might need Visual C++ Build Tools
   pip install --upgrade pip
   pip install Pillow
   ```

2. **Media Files Not Displaying**
   ```python
   # Ensure these are in settings.py
   MEDIA_URL = "/media/"
   MEDIA_ROOT = BASE_DIR / "media"
   
   # And in main urls.py
   from django.conf.urls.static import static
   if settings.DEBUG:
       urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   ```

3. **Upload Directory Permissions**
   ```powershell
   # Ensure the media directory is writable
   mkdir media
   mkdir media\uploads
   mkdir media\uploads\gallery
   ```

4. **Large File Uploads**
   ```python
   # In settings.py
   FILE_UPLOAD_MAX_MEMORY_SIZE = 26214400  # 25MB
   DATA_UPLOAD_MAX_MEMORY_SIZE = 26214400  # 25MB
   ```

5. **ImageField Validation**
   ```python
   # Custom validation in forms.py
   def clean_image(self):
       image = self.cleaned_data.get('image')
       if image:
           if image.size > 5*1024*1024:  # 5MB
               raise forms.ValidationError("Image file too large (max 5MB)")
       return image
   ```

## 📚 Next Steps

### Enhancement Ideas
1. **Image Categories**: Add category system for organizing images
2. **User Uploads**: Allow regular users to upload images
3. **Image Search**: Add search functionality by title/tags
4. **Image Editing**: Basic image editing tools (crop, rotate, filters)
5. **Social Features**: Comments, likes, sharing functionality
6. **Bulk Upload**: Multiple image upload at once
7. **Image Metadata**: EXIF data display and management
8. **Download Options**: Different image sizes for download

### Integration Possibilities
- **Cloud Storage**: AWS S3, Google Cloud Storage integration
- **CDN**: CloudFlare or AWS CloudFront for faster image delivery
- **Image Processing**: Advanced thumbnails and watermarks
- **API**: REST API for mobile app integration
- **Social Login**: Login with Google/Facebook for user uploads

## 💡 Tips for Beginners

1. **Understanding ImageField**:
   - Requires Pillow library for image processing
   - Stores file path in database, actual file on disk
   - `upload_to` parameter defines storage directory

2. **Media vs Static Files**:
   - **Static**: CSS, JS, images that are part of your app
   - **Media**: User-uploaded content like profile pictures, documents

3. **File Upload Security**:
   - Always validate file types and sizes
   - Consider virus scanning for production
   - Use cloud storage for better security and scalability

4. **Performance Tips**:
   - Use image thumbnails for list views
   - Implement lazy loading for large galleries
   - Consider using a CDN for faster image delivery

## 🤝 Contributing

This is a learning project. Feel free to:
- Add new features like image categories or search
- Improve the UI/UX design
- Add more comprehensive tests
- Implement advanced image processing
- Create API endpoints for mobile apps

---

**Happy Learning! 🎉**

This image gallery project demonstrates essential Django file handling concepts in a practical, visually appealing application. Use it as a foundation for more complex media-rich Django projects!