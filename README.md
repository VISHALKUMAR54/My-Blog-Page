# Django Blog Project

This is a simple Django-based blog application. It supports creating, viewing, and commenting on blog posts, with image upload and static file support.

## Features
- User-friendly blog post creation and management
- Image upload for posts
- Commenting system
- Static and media file handling
- Admin interface

## Project Structure
- `blog/` - Main app with models, views, templates, and static/media files
- `my_site/` - Project settings and configuration
- `static/`, `staticFiles/` - Static files
- `uploads/` - Uploaded media files
- `templates/` - HTML templates

## Setup Instructions
1. **Clone the repository**
2. **Install dependencies**
   ```sh
   pip install -r requirements.txt
   ```
3. **Apply migrations**
   ```sh
   python manage.py migrate
   ```
4. **Run the development server**
   ```sh
   python manage.py runserver
   ```
5. **Access the site**
   Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

## Environment Variables
- Place your Django secret key and other sensitive settings in a `.env` file.

## Admin Access
- Create a superuser:
  ```sh
  python manage.py createsuperuser
  ```
- Access the admin at `/admin/`

## License
MIT License
