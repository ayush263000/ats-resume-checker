# ATS (Applicant Tracking System) Resume Checker

A Django-based ATS system that allows users to analyze their resumes against job descriptions using AI-powered analysis.

## Features

- **Admin Panel**: Admins can create and manage job descriptions
- **User Registration/Login**: Users can register and login to analyze resumes
- **Resume Analysis**: AI-powered resume analysis using Groq API
- **Analytics Dashboard**: Staff can view analytics and insights
- **Role-based Access**: Different interfaces for admins and regular users

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <your-repo-url>
cd ats_checker
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables
```bash
# Copy the example environment file
cp .env.example .env

# Edit .env file and add your actual values:
# - Get GROQ_API_KEY from https://console.groq.com/
# - Generate a new SECRET_KEY for production
```

### 5. Run Migrations
```bash
cd core
python manage.py makemigrations
python manage.py migrate
```

### 6. Create Superuser (Admin)
```bash
python manage.py createsuperuser
```

### 7. Run the Development Server
```bash
python manage.py runserver
```

### 8. Access the Application
- Main page: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/
- Choose login type: http://127.0.0.1:8000/choose_login/

## Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `GROQ_API_KEY` | Your Groq API key for AI analysis | Required |
| `SECRET_KEY` | Django secret key | Development key provided |
| `DEBUG` | Debug mode (True/False) | True |

## Project Structure

```
ats_checker/
├── core/                 # Django project directory
│   ├── manage.py
│   ├── core/            # Django settings
│   └── resumechecker/   # Main app
├── .env                 # Environment variables (not in git)
├── .env.example        # Example environment file
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## Usage

### For Admins:
1. Login as admin from the choose login page
2. Access Django admin panel to create job descriptions
3. View analytics dashboard for insights

### For Users:
1. Register/login as a regular user
2. Upload resume and select job description
3. Get AI-powered analysis and recommendations

## API Key Setup

1. Go to [Groq Console](https://console.groq.com/)
2. Create an account and get your API key
3. Add it to your `.env` file:
   ```
   GROQ_API_KEY=your_actual_api_key_here
   ```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Security Notes

- Never commit `.env` file to version control
- Generate a new `SECRET_KEY` for production
- Set `DEBUG=False` in production
- Use environment variables for all sensitive data
