from django.urls import path
from user_app.views import register_user_view, login_user_view
from rest_framework_simplejwt.views import TokenRefreshView

# Create your urls here.
urlpatterns = [
    path("register/", register_user_view, name="register"),
    path("login/", login_user_view, name="login"),
    path("refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]