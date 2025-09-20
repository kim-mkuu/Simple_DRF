# Simple_DRF

Simple_DRF is a Django REST Framework (DRF) project that provides a basic API for managing items. It demonstrates the use of Django's app structure, model serialization, class-based API views, and integration with the Django admin interface.

## Features

- **Django REST Framework Integration:**
  - Utilizes DRF for building RESTful APIs.
  - Implements `ListAPIView` for listing model instances.

- **Item Management:**
  - Defines an `Item` model in the `base` app.
  - Serializes model data using a custom serializer.
  - Provides API endpoints for listing items.

- **Admin Interface:**
  - Registers models with Django admin for easy management.
  - Supports admin privileges for CRUD operations via the admin panel.

- **Testing:**
  - Includes automated tests for API endpoints using Django's test framework and DRF's test utilities.

## Getting Started

1. **Clone the repository:**

   ```bash
   git clone <repo-url>
   cd Simple_DRF/myproject
   ```

2. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

   *(Create `requirements.txt` if not present: include `Django` and `djangorestframework`)*

3. **Apply migrations:**

   ```bash
   python manage.py migrate
   ```

4. **Create a superuser (optional, for admin access):**

   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

6. **Access the API:**
   - API endpoints are available at `/api/` (configure in `urls.py`).
   - Admin interface is available at `/admin/`.

## Running Tests

To run the test suite:

```bash
python manage.py test base
```

## Customization

- Define models in `base/models.py`.
- Update serializers in `api/serializer.py`.
- Add new API views in `base/views.py` or `api/views.py`.
- Register additional models in `base/admin.py` for admin access.

## License

This project is for educational purposes and can be freely modified or extended.
