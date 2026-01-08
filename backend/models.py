from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password
import secrets

# Create your models here.
class UsersProfile(models.Model):
    """User profile storing detailed user information"""
    profile_id = models.AutoField(primary_key=True)
    profile_url = models.CharField(max_length=255, blank=True, null=True)
    f_name = models.CharField(max_length=50)
    m_name = models.CharField(max_length=50, blank=True, null=True)
    l_name = models.CharField(max_length=50)

    user_type = models.CharField(max_length=50, default='Consumer')
    province = models.CharField(max_length=50, blank=True, null=True)
    district = models.CharField(max_length=50, blank=True, null=True)
    municipal = models.CharField(max_length=50, blank=True, null=True)
    ward = models.CharField(max_length=50, blank=True, null=True)
    tole = models.CharField(max_length=100, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    sex = models.CharField(max_length=20, blank=True, null=True)
    phone02 = models.CharField(max_length=15, blank=True, null=True)
    email = models.CharField(max_length=100, blank=True, null=True)
    facebook = models.CharField(max_length=255, blank=True, null=True)
    whatsapp = models.CharField(max_length=15, blank=True, null=True)
    join_date = models.DateTimeField(default=timezone.now)
    about = models.CharField(max_length=50, blank=True, null=True)

    @property
    def get_Address(self):
        province = self.province
        district = self.district
        municipal = self.municipal
        ward = self.ward
        tole = self.tole
        return f"{municipal}-{ward} {tole}, {district}, {province}"


    @property
    def get_Full_Name(self):
        middle_name = self.m_name
        if middle_name != None:
            full_name = f"{self.f_name} {middle_name} {self.l_name}"
        else:
            full_name = f"{self.f_name} {self.l_name}"
        return full_name
    

    @classmethod
    def create_profile(cls, f_name, m_name, l_name, user_type, province, district, municipal, ward, tole, dob, sex, phone02, email, facebook, whatsapp, about, profile_url=None):
        obj = cls.objects.create(
            f_name=f_name,
            m_name=m_name,
            l_name=l_name,
            user_type=user_type,
            province=province,
            district=district,
            municipal=municipal,
            ward=ward,
            tole=tole,
            dob=dob,
            sex=sex,
            phone02=phone02,
            email=email,
            facebook=facebook,
            whatsapp=whatsapp,
            about=about,
            join_date=timezone.now()
        )
        return obj

    def __str__(self):
        return f"{self.f_name} {self.l_name}"

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(user_type__in=['Consumer', 'Farmer', 'VerifiedConsumer', 'VerifiedFarmer', 'Admin', 'SuperAdmin']),
                name='valid_user_type'
            )
        ]

class Users(models.Model):
    """User model storing basic user information"""
    user_id = models.CharField(max_length=20, primary_key=True)
    phone = models.CharField(max_length=15, blank=True)
    password = models.CharField(max_length=128)

    profile_status = models.CharField(max_length=20, default='ACTIVATED')
    is_admin = models.BooleanField(default=False)
    profile_id = models.ForeignKey(UsersProfile, on_delete=models.PROTECT)

    def set_password(self, raw_password):
        """Hash and store password securely"""
        self.password = make_password(raw_password)

    def check_password(self, raw_password):
        """Verify password against stored hash"""
        return check_password(raw_password, self.password)
    
    def check_pass(self, raw_pass):
        if self.password == raw_pass:
            return True 
        
        return False

    def update_password(self, new_password):
        """Update to a new password"""
        self.password = make_password(new_password)
        self.save(update_fields=['password'])

    @property
    def get_email_from_usersModel(self):
        return self.profile_id.email
    

    def __str__(self):
        return f"User {self.user_id}"


    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(profile_status__in=['PENDING', 'ACTIVATED', 'SUSPENDED', 'DELETED']),
                name='valid_profile_status'
            )
        ]

class Tokens(models.Model):
    """Tokens model for JWT token management"""
    user_id = models.ForeignKey(Users, on_delete=models.PROTECT, db_index=True)
    token = models.TextField(db_index=True)
    device_info = models.CharField(max_length=255, blank=True, null=True)
    issued_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField()
    refresh_token = models.TextField(blank=True, null=True)
    token_status = models.CharField(max_length=20, default='ACTIVE')


    @classmethod
    def create_token(cls, user, days=40):
        """Generate a random token and set expiry days ahead"""

        token = secrets.token_urlsafe(32)
        refresh_token = secrets.token_urlsafe(32)
        return cls.objects.create(
            user_id=user,
            token=token,
            refresh_token=refresh_token,
            issued_at=timezone.now(),
            expires_at=timezone.now() + timezone.timedelta(days=days),
            token_status='ACTIVE'
        )

    def suspend(self):
        """Suspend this token"""
        self.token_status = 'SUSPENDED'
        self.save(update_fields=['token_status'])

    def deactivate(self):
        """Deactivate this token"""
        self.token_status = 'INACTIVE'
        self.save(update_fields=['token_status'])

    def activate(self):
        """Reactivate this token"""
        self.token_status = 'ACTIVE'
        self.save(update_fields=['token_status'])

    @classmethod
    def deactivate_all_user_tokens(cls, user):
        """Deactivate all tokens for a user (logout all devices)"""
        cls.objects.filter(user_id=user, token_status='ACTIVE').update(token_status='INACTIVE')

    @property
    def is_active(self):
        """Check if the token is still active"""
        return self.token_status == 'ACTIVE' and not self.is_expired

    @property
    def is_expired(self):
        """Check if the token has expired"""
        return timezone.now() > self.expires_at

    def __str__(self):
        return f"Token for {self.user_id}"

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(token_status__in=['ACTIVE', 'INACTIVE', 'SUSPENDED']),
                name='valid_token_status'
            )
        ]

class OTPs(models.Model):
    """Track OTPs for user authentication"""
    otp_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(Users, on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    otp_type = models.CharField(max_length=20, default='LOGIN')
    otp_status = models.CharField(max_length=20, default='ACTIVE')
    created_at = models.DateTimeField(default=timezone.now)
    expires_at = models.DateTimeField()

    def __str__(self):
        return f"{self.user_id} - {self.otp_type} ({self.otp_status})"


    @property
    def get_OTP(self):
        return self.otp
    
    @property
    def is_expired(self):
        """Check if the OTP has expired"""
        return timezone.now() > self.expires_at


    @property
    def effective_status_OTP(self):
        """Check if the OTP is still active"""
        if self.otp_status == 'ACTIVE' and not self.is_expired:
            return 'ACTIVE'
        elif self.is_expired and self.otp_status == 'ACTIVE':
            self.otp_status = 'EXPIRED'
            self.save(update_fields=['otp_status'])
            return 'EXPIRED'
        elif self.otp_status == 'USED':
            return 'USED'
        elif self.otp_status == 'EXPIRED':
            return 'EXPIRED'
        
    
    @classmethod
    def create_otp(cls, user, otp, otp_type, created_at,expires_in=2):
        """Create a new OTP"""
        return cls.objects.create(
            user_id=user,
            otp=otp,
            otp_type=otp_type,
            otp_status='ACTIVE',
            created_at=created_at,
            expires_at=timezone.now() + timezone.timedelta(minutes=expires_in)
        )


    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(otp_status__in=['ACTIVE', 'USED', 'EXPIRED']),
                name='valid_otp_status'
            )
        ]