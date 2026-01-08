# Farmo Backend - Fixed and Demo Data Setup

## Issues Fixed

### 1. **Model Issues**
- Fixed `UsersProfile.create_profile()` method signature - made `profile_url` optional with default None
- Fixed `effective_status_OTP` property - changed `is_expired()` to `is_expired` (property, not method)
- Method now returns the profile object instead of profile_id

### 2. **Authentication Service Issues**
- Removed references to non-existent `UserActivity` model
- Fixed `OTPs.create_otp()` method call - changed from `OTPs.objects.create()` to `OTPs.create_otp()`
- Fixed password validation logic in `forget_password_change_password()` - inverted the condition
- Fixed typo: "soo weak" → "too weak"

### 3. **User Handler Issues**
- Fixed profile creation call - changed from `UsersProfile.objects.create_profile()` to `UsersProfile.create_profile()`

### 4. **Settings Issues**
- Added `django.contrib.admin` to INSTALLED_APPS

## Demo Users Created

The system will automatically create 3 demo users if the database is empty:

### 1. SuperAdmin
- **User ID:** SUPER001
- **Password:** SuperAdmin@123
- **Phone:** 9841000001
- **Email:** superadmin@farmo.com
- **Name:** Super Admin

### 2. Farmer
- **User ID:** FARM001
- **Password:** Farmer@123
- **Phone:** 9841000011
- **Email:** ram.farmer@farmo.com
- **Name:** Ram Bahadur Thapa

### 3. Consumer
- **User ID:** CONS001
- **Password:** Consumer@123
- **Phone:** 9841000021
- **Email:** sita.consumer@farmo.com
- **Name:** Sita Sharma

## Setup Instructions

### Option 1: Using Batch Script (Recommended for Windows)
```bash
setup_demo.bat
```

### Option 2: Using Python Script
```bash
# Activate virtual environment
.venv_farmo\Scripts\activate

# Run the script
python populate_demo_data.py
```

### Option 3: Manual Setup
```bash
# Activate virtual environment
.venv_farmo\Scripts\activate

# Create migrations
python manage.py makemigrations

# Run migrations
python manage.py migrate

# Create demo users
python manage.py create_demo_users
```

## Output

After running any of the above methods, you will get:
- ✅ Database tables created
- ✅ 3 demo users created (SuperAdmin, Farmer, Consumer)
- ✅ `demo_users.txt` file with all login credentials

## Testing the API

### 1. Start the server
```bash
python manage.py runserver
```

### 2. Test Login
```bash
# Login as SuperAdmin
POST http://localhost:8000/api/login/
{
    "identifier": "SUPER001",
    "password": "SuperAdmin@123",
    "is_admin": true,
    "device_info": "Windows PC"
}

# Login as Farmer
POST http://localhost:8000/api/login/
{
    "identifier": "FARM001",
    "password": "Farmer@123",
    "is_admin": false,
    "device_info": "Mobile"
}

# Login as Consumer
POST http://localhost:8000/api/login/
{
    "identifier": "CONS001",
    "password": "Consumer@123",
    "is_admin": false,
    "device_info": "Tablet"
}
```

## Files Modified

1. `backend/models.py` - Fixed create_profile method and effective_status_OTP property
2. `backend/services/authentications.py` - Removed UserActivity references, fixed OTP creation
3. `backend/services/userHandeler.py` - Fixed profile creation call
4. `Farmo_Backend_Connection_test/settings.py` - Added django.contrib.admin

## Files Created

1. `backend/management/commands/create_demo_users.py` - Django management command
2. `populate_demo_data.py` - Standalone script to create demo users
3. `setup_demo.bat` - Batch script for easy setup
4. `demo_users.txt` - Generated file with user credentials (created after running setup)
5. `README_SETUP.md` - This file

## Notes

- All demo users are pre-activated and ready to use
- Passwords follow the required pattern (uppercase, lowercase, digit, min 8 chars)
- The script checks if users already exist before creating new ones
- All credentials are saved in `demo_users.txt` for easy reference
- The database file is `db.sqlite3` in the root directory

## Troubleshooting

### If you get "Users already exist" message:
Delete the database and run setup again:
```bash
del db.sqlite3
setup_demo.bat
```

### If migrations fail:
Delete migration files and try again:
```bash
del backend\migrations\0*.py
python manage.py makemigrations
python manage.py migrate
```

### If virtual environment is not activated:
```bash
.venv_farmo\Scripts\activate.bat
```
