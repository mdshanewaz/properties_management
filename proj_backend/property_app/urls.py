from django.urls import path
from property_app.views import create_property_view


# Create your urls here.
urlpatterns = [
    path('create/', create_property_view, name="create_property"),
]