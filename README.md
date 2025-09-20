# Django Voting App

A modern, secure voting application built with Django featuring user registration, OTP verification, admin approval, and blockchain integration.

## Features

### 🔐 Authentication System
- **User Registration**: First name, last name, email, branch, and password
- **OTP Verification**: Email-based OTP verification system
- **Admin Approval**: Superuser approval required for account activation
- **Secure Login**: Username/password authentication

### 👥 User Management
- **Student Registration**: Complete registration flow with validation
- **Admin Panel**: Approve/reject student requests
- **Candidate Management**: Add and manage election candidates

### 🗳️ Voting System
- **Poll Creation**: Create voting polls with multiple candidates
- **Secure Voting**: One vote per user with blockchain integration
- **Results Display**: Real-time voting results (admin controlled)

### 💬 Feedback System
- **Anonymous Feedback**: Submit feedback anonymously
- **Blockchain Storage**: Feedback stored on blockchain
- **Thank You Page**: Confirmation after feedback submission

## Technology Stack

- **Backend**: Django 5.0.7
- **Database**: SQLite (development)
- **Frontend**: HTML, CSS, JavaScript
- **Blockchain**: Web3 integration (Shardeum)
- **Email**: SMTP for OTP delivery

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd votingapp
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install django python-dotenv web3 pillow
   ```

4. **Run migrations**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create superuser**
   ```bash
   python manage.py createsuperuser
   ```

6. **Run development server**
   ```bash
   python manage.py runserver
   ```

## Configuration

### Email Setup (Optional)
To enable email OTP sending:

1. Run the email setup script:
   ```bash
   python setup_email.py
   ```

2. Or manually create a `.env` file:
   ```env
   EMAIL_HOST=smtp.gmail.com
   EMAIL_PORT=587
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   ```

### Blockchain Configuration
Update the `.env` file with your blockchain settings:
```env
SHARDEUM_RPC=https://dapps.shardeum.org
CHAIN_ID=8081
RELAYER_PRIVATE_KEY=your-private-key
POLL_CONTRACT_ADDRESS=0x1234567890abcdef
FEEDBACK_CONTRACT_ADDRESS=0xabcdef1234567890
```

## Usage

### For Users
1. **Register**: Visit `/register/` and fill the registration form
2. **Verify OTP**: Check email for OTP and verify
3. **Wait for Approval**: Admin must approve your account
4. **Login**: Use your email and password to login
5. **Vote**: Participate in active polls
6. **Feedback**: Submit anonymous feedback

### For Admins
1. **Login**: Use superuser credentials
2. **Approve Users**: Visit `/approve_requests/` to approve students
3. **Add Candidates**: Add election candidates
4. **Manage Polls**: Control voting and results visibility

## Project Structure

```
votingapp/
├── evot/                    # Main app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── forms.py            # Django forms
│   ├── urls.py             # URL patterns
│   ├── admin.py            # Admin configuration
│   └── management/         # Custom commands
├── templates/              # HTML templates
├── static/                 # Static files
├── votingapp/             # Project settings
└── manage.py              # Django management
```

## API Endpoints

- `/` - Home page
- `/register/` - User registration
- `/login/` - User login
- `/verify_otp/<id>/` - OTP verification
- `/approve_requests/` - Admin approval page
- `/poll/` - Voting page
- `/results/` - Results page
- `/feedback/` - Feedback form
- `/admin/` - Django admin

## Security Features

- **Password Hashing**: Secure password storage
- **CSRF Protection**: Cross-site request forgery protection
- **Input Validation**: Form validation and sanitization
- **Admin Approval**: Manual account verification
- **OTP Verification**: Email-based verification

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Custom Commands
```bash
python manage.py create_test_user
python manage.py setup_election
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support, email support@votingapp.com or create an issue on GitHub.
