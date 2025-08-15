# SmartKart - Django E-commerce Website

SmartKart is a modern, feature-rich e-commerce website built with Django, featuring quality apparel and accessories with easy returns and fast shipping.

## Features

### 🎨 **Branding & Design**
- **Brand Colors**: Charcoal (#222), Warm Gray (#666), Accent Orange (#ff6a2b), Off-white (#fafafa)
- **Typography**: Poppins for headlines, Source Sans Pro for body text
- **Modern UI**: Clean, responsive design with smooth animations

### 🛍️ **E-commerce Features**
- **Product Catalog**: Browse products by category, size, color, fabric, and price
- **Advanced Filtering**: Multi-criteria search and filtering system
- **Shopping Cart**: Add, update, and remove items
- **User Accounts**: Registration, login, and order history
- **Product Details**: Comprehensive product information with images

### 📅 **Appointment Booking**
- **Personal Styling Sessions**: 30-minute consultations
- **Size & Fit Consultations**: 15-minute quick fittings
- **Wedding Fabric Selection**: 45-minute specialized sessions
- **Online Booking**: Easy appointment scheduling system

### 📞 **Contact & Support**
- **Contact Form**: Multi-field contact form with CRM integration
- **Business Information**: Complete company details and hours
- **Social Media Integration**: Links to social platforms

### 🎯 **Key Pages**
1. **Home Page**: Hero section with spring lineup, gallery grid, featured products
2. **Shop Page**: Product grid with advanced filters and sorting
3. **Product Details**: Individual product pages with images and descriptions
4. **Cart & Checkout**: Shopping cart management and checkout process
5. **Appointments**: Booking system for styling consultations
6. **Contact**: Contact form and company information
7. **User Account**: Order history, appointments, and account management

## Technology Stack

- **Backend**: Django 5.2.4
- **Database**: SQLite (development), PostgreSQL (production ready)
- **Frontend**: Bootstrap 5.3, HTML5, CSS3, JavaScript
- **Images**: Pillow for image processing
- **Authentication**: Django's built-in authentication system
- **Forms**: Django Forms with validation
- **Admin**: Django Admin with custom configurations

## Installation & Setup

### Prerequisites
- Python 3.8+
- pip (Python package installer)

### 1. Clone the Repository
```bash
git clone <repository-url>
cd SmartAlpha
```

### 2. Create Virtual Environment
```bash
python -m venv venv
# On Windows
venv\Scripts\activate
# On macOS/Linux
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run Migrations
```bash
python manage.py migrate
```

### 5. Create Superuser
```bash
python manage.py createsuperuser
```

### 6. Populate Sample Data
```bash
python manage.py populate_sample_data
```

### 7. Run Development Server
```bash
python manage.py runserver
```

The website will be available at `http://127.0.0.1:8000/`

## Project Structure

```
SmartAlpha/
├── manage.py
├── SmartAlpha/                 # Main project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
├── SmartKart/                  # Main app
│   ├── __init__.py
│   ├── admin.py               # Admin interface
│   ├── apps.py
│   ├── forms.py               # Contact and appointment forms
│   ├── models.py              # Database models
│   ├── views.py               # View functions
│   ├── urls.py                # URL patterns
│   ├── management/            # Custom management commands
│   │   └── commands/
│   │       └── populate_sample_data.py
│   └── templates/             # HTML templates
│       └── SmartKart/
│           ├── base.html
│           ├── home.html
│           ├── shop.html
│           ├── contact.html
│           └── appointments.html
├── static/                    # Static files
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── main.js
│   └── images/
│       └── gallery/
├── media/                     # User uploaded files
└── requirements.txt
```

## Database Models

### Core Models
- **Category**: Product categories with descriptions and images
- **Product**: Products with attributes (size, color, fabric, price)
- **ProductImage**: Multiple images per product
- **Order**: Customer orders with status tracking
- **OrderItem**: Individual items in orders
- **Cart**: Shopping cart items
- **Appointment**: Booking system for styling sessions
- **Contact**: Contact form submissions

### Features
- **Product Attributes**: Size, color, fabric options
- **Pricing**: Regular and sale prices
- **Inventory**: Stock quantity tracking
- **Featured Products**: Highlight special items
- **Order Status**: Pending, processing, shipped, delivered, cancelled

## Admin Interface

Access the admin panel at `http://127.0.0.1:8000/admin/`

### Admin Features
- **Product Management**: Add, edit, and manage products
- **Category Management**: Organize products by categories
- **Order Management**: Track and update order status
- **Appointment Management**: View and manage bookings
- **Contact Management**: Handle customer inquiries
- **User Management**: Manage customer accounts

## Customization

### Branding
Update colors and fonts in `static/css/style.css`:
```css
:root {
    --brand-accent: #ff6a2b;
    --charcoal: #222;
    --warm-gray: #666;
    --off-white: #fafafa;
}
```

### Content
- **Categories**: Add/modify in Django admin
- **Products**: Manage through admin interface
- **Appointment Types**: Configure in `models.py`
- **Contact Information**: Update in templates

## Deployment

### Production Settings
1. Update `settings.py` for production:
   - Set `DEBUG = False`
   - Configure `ALLOWED_HOSTS`
   - Set up database (PostgreSQL recommended)
   - Configure static and media file serving

2. Install production dependencies:
   ```bash
   pip install gunicorn psycopg2-binary
   ```

3. Set up web server (Nginx/Apache) and WSGI server (Gunicorn)

### Environment Variables
Create a `.env` file for sensitive settings:
```
SECRET_KEY=your-secret-key
DEBUG=False
DATABASE_URL=postgresql://user:password@localhost/dbname
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions:
- Email: info@smartkart.com
- Phone: +1 (555) 123-4567
- Address: 123 Fashion Street, Style City, SC 12345

## Acknowledgments

- Django framework and community
- Bootstrap for responsive design
- Font Awesome for icons
- Google Fonts for typography
