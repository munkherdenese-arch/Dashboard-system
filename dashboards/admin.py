from django.contrib import admin
from .models import DashboardType, DashboardData # Цэг (.) байгаа эсэхийг шалгана уу

admin.site.register(DashboardType)
admin.site.register(DashboardData)