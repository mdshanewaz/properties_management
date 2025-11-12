from django.db import models
from location_app.models import *
from django.contrib.auth.models import User

# Create your models here.

# Model for property
class PropertyModel(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='property')
    division = models.ForeignKey(DivisionModel, on_delete=models.CASCADE, related_name='property_division')
    district=models.ForeignKey(DistrictModel, on_delete=models.CASCADE, related_name='property_district')
    title = models.CharField(max_length=100, blank=True, null=True)
    address = models.TextField(max_length=2000, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    floor = models.IntegerField(max_length=10, blank=True, null=True)
    area = models.IntegerField(max_length=100, blank=True, null=True)
    master_bed_room = models.IntegerField(max_length=100, blank=True, null=True)
    

    def __str__(self):
        return self.title
