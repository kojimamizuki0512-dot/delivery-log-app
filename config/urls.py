from django.contrib import admin
from django.urls import path, include
from logs import views as logs_views
from django.contrib.auth import views as auth_views # Djangoの認証ビューをインポート

urlpatterns = [
    path('admin/', admin.site.urls),
    path('logs/', include('logs.urls')),
    path('accounts/signup/', logs_views.signup, name='signup'),
    
    # ↓↓↓↓ ログイン・ログアウト用のURLを2行追加 ↓↓↓↓
    path('accounts/login/', auth_views.LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
]