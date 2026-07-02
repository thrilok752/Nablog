# NaBlog

NaBlog is a Django-based personal blogging platform that allows administrators to publish and manage blog posts through the Django Admin interface. Visitors can browse articles, leave comments, save posts to a Read Later list, and explore content organized by tags.

This project was built while learning Django through guided tutorials and later enhanced with cloud deployment, AWS integrations, and additional customizations.

---

## Features

### Blog Management

- Create, update, and delete blog posts using Django Admin
- Featured images for blog posts
- Slug-based URLs
- Automatic post timestamps
- Post excerpts
- Author management
- Tag-based categorization

### Visitor Features

- Browse all blog posts
- View detailed blog posts
- Read Later functionality using session storage
- Comment on blog posts without user registration
- View comments associated with each post

### Media & Static Files

- AWS S3 Storage for Static Files
- AWS S3 Storage for Media Files
- Image Upload Validation (Maximum 9 MB)

### Database

- PostgreSQL (AWS RDS)


## Sample Data

A sample fixture is included for demonstration purposes.

Load the sample data using:

```bash
python manage.py loaddata fixtures/data.json
```

This populates the database with example authors, tags, blog posts, and comments.

### Deployment

- AWS Elastic Beanstalk
- Environment Variable Configuration
- Custom Storage Classes using django-storages
- Production Configuration
- Nginx Upload Size Configuration

---

## Technologies Used

### Backend

- Python
- Django

### Frontend

- HTML
- CSS

### Database

- PostgreSQL (AWS RDS)

### Cloud Services

- AWS Elastic Beanstalk
- AWS S3

### Libraries

- Pillow
- boto3
- django-storages
- python-dotenv

---

## Project Structure

```text
NaBlog/
│
├── blog/
├── myweb/
├── templates/
├── static/
├── uploads/
├── .platform/
├── .ebextensions/
├── custom_storages.py
├── manage.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd NaBlog
```

---

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

Windows

```bash
venv\Scripts\activate
```

Linux / macOS

```bash
source venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```text
SECRET_KEY=

IS_DEVELOPMENT=True

DATABASE_NAME=
DATABASE_USER=
DATABASE_PASSWORD=
DATABASE_HOST=
DATABASE_PORT=

ACCESS_KEY_ID=
SECRET_ACCESS_KEY=
STORAGE_BUCKET_NAME=
S3_REGION_NAME=

APP_HOST=
```

---

## Running the Project

### Local Development

Configure your local database (SQLite or PostgreSQL).

Run migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Start the development server:

```bash
python manage.py runserver
```

---

### AWS Deployment

The project supports deployment using:

- AWS Elastic Beanstalk
- AWS RDS (PostgreSQL)
- AWS S3 for Static Files
- AWS S3 for Media Files

Configure the required AWS resources and environment variables before deploying the application.

---

## Project Highlights

- Django Class-Based Views
- Django Admin as a Content Management System
- Visitor Comment System
- Session-Based Read Later Feature
- Slug-Based Routing
- Many-to-Many Tag Relationships
- PostgreSQL Integration
- AWS Cloud Deployment

---

## Deployment

The application was successfully deployed and tested using:

- AWS Elastic Beanstalk
- AWS RDS (PostgreSQL)
- AWS S3 (Static Files)
- AWS S3 (Media Files)

The deployment was performed using AWS Free Tier resources for learning and testing purposes. Therefore, a permanent live deployment URL is not included.

---

## Acknowledgements

This project was built while learning Django through guided tutorials and later enhanced with cloud deployment, AWS integrations, production configuration, and additional customizations.