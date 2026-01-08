from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from backend.permissions import HasValidTokenForUser
from rest_framework.response import Response
from rest_framework import status
from backend.models import Users, UsersProfile
import secrets
from django.utils import timezone
from django.utils.crypto import get_random_string
from backend.utils.dataVerifier import is_email, is_phone



##########################################################################################
#                            Signup Start
##########################################################################################


@api_view(['POST'])
@permission_classes([AllowAny])
def register(request):
    """Register new user with profile"""
    created_by = request.data.get('created_by')

    user_id = request.data.get('user_id')
    if created_by == 'Admin':
        password = get_random_string(length=8)
    else:
        password = request.data.get('password')

    f_name = request.data.get('f_name') # required
    m_name = request.data.get('m_name', None) # optional
    l_name = request.data.get('l_name')
    province = request.data.get('province')
    district = request.data.get('district')
    municipal = request.data.get('municipal')
    ward = request.data.get('ward')
    tole = request.data.get('tole')
    phone = request.data.get('phone')
    phone02 = request.data.get('phone2', None)
    email = request.data.get('email')
    whatsapp = request.data.get('whatsapp', None)
    facebook = request.data.get('facebook', None)
    about = request.data.get('about', None)
    sex = request.data.get('sex')
    dob_str = request.data.get('dob')
    
    user_type = request.data.get('user_type')

    from django.utils.dateparse import parse_date
    dob = parse_date(dob_str)

    if not all([user_id, password, f_name, l_name, user_type, phone, province, district, municipal, ward, tole, dob, sex]):
        return Response({
            'error': 'Required fields are missing.'
            }, status=status.HTTP_400_BAD_REQUEST)
    
    if Users.objects.filter(user_id=user_id).exists():
        return Response({
            #'registration_success': False,
            'error': 'User ID already exists.'}, status=status.HTTP_400_BAD_REQUEST)
    
    #check given name phone no and email are valid or not.
    if not is_phone(phone):
        return Response({
            'error': 'Invalid phone number.'}, status=status.HTTP_400_BAD_REQUEST)
    if phone02 and not is_phone(phone02):
        return Response({
            'error': 'Invalid secondary phone number.'}, status=status.HTTP_400_BAD_REQUEST)
    if not is_email(email):
        return Response({
            'error': 'Invalid email.'}, status=status.HTTP_400_BAD_REQUEST)
    
  
    if user_type == 'SuperAdmin' and created_by == 'Admin':
        return Response({
            'error': 'You are trying to create higher level user.'}, status=status.HTTP_403_FORBIDDEN)
    
    if user_type not in ['SuperAdmin', 'Admin']:
        is_admin = False
    else:
        is_admin = True

    '''
    A user can able to create total 3 accounts with one phone number but must have 1 active account at a time.
    Check if phone number already exists ACTIVE or PENDING status in Users model. If exists, return error.
    '''
    if Users.objects.filter(phone=phone).count() >= 3:
        return Response({
            'error': 'You have already created 3 accounts with this phone number. Try another phone number.'}, status=status.HTTP_400_BAD_REQUEST)

    active_user_count = Users.objects.filter(phone=phone, profile_status__in=['ACTIVE', 'PENDING']).count()
    if active_user_count >= 1:
        return Response({
           # 'registration_success': False,
            'error': 'You have already created an account with this phone number.'}, status=status.HTTP_400_BAD_REQUEST)
    

    profile = UsersProfile.create_profile(
        f_name=f_name,
        m_name=m_name or None,
        l_name=l_name,
        user_type=user_type,
        province=province,
        district=district,
        municipal=municipal,
        ward=ward,
        tole=tole,
        dob=dob,
        sex=sex,
        phone02=phone02 or None,
        email=email,
        facebook=facebook or None,
        whatsapp=whatsapp or None,
        about=about or None,
    )

    if created_by in ['Admin', 'SuperAdmin']:
        profile_status = 'PENDING'
    else:
        profile_status = 'ACTIVATED'

    if user_type == 'SuperAdmin' and created_by == 'SuperAdmin':
        profile_status = 'ACTIVATED'
    
    user = Users.objects.create(
        user_id=user_id,
        phone=phone,
        profile_status=profile_status,
        profile_id=profile,
        is_admin=is_admin
    )
    user.set_password(password)
    user.save()
    if created_by in ['Admin', 'SuperAdmin']:
        message = "Registration successful. Use password: \"" + password + "\" to login." if profile_status == 'PENDING' else "Registration successful. Please login."
    else:
        message = "Registration successful. Please login."
    
    return Response({
       'message': message
    }, status=status.HTTP_201_CREATED)

##########################################################################################
#                            Signup
##########################################################################################
