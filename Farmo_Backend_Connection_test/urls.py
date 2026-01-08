"""
URL configuration for Farmo_Backend_Connection_test project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from backend.services.helloworld import hello, login2
from backend.services.userHandeler import register
from backend.services.authentications import login, login_with_token, logout, logout_all_devices, forgot_password, forget_password_verify_email, forget_password_verify_otp, forget_password_change_password



urlpatterns = [
    #path('admin/', admin.site.urls),
    path('api/hello/', hello),
    path('api/login/', login),
    path('api/login2/', login2),
    path('api/login_with_token/', login_with_token),
    path('api/logout/', logout),
    path('api/logout_all_devices/', logout_all_devices),
    path('api/register/', register),
    path('api/forgot_password/', forgot_password),
    path('api/forget_password_verify_email/', forget_password_verify_email),
    path('api/forget_password_verify_otp/', forget_password_verify_otp),
    path('api/forget_password_change_password/', forget_password_change_password),
] 

