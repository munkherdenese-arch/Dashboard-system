from django.db import models
from django.contrib.auth.models import User # Хэрэглэгчийн модел оруулж ирэх

class DashboardType(models.Model):
    name = models.CharField(max_length=100)
    template_file = models.FileField(upload_to='templates/')
    icon_name = models.CharField(max_length=50, blank=True, null=True)

    show_bar_chart = models.BooleanField(default=True, verbose_name="Баганан график харуулах")
    show_pie_chart = models.BooleanField(default=True, verbose_name="Дугуй график харуулах")
    show_data_table = models.BooleanField(default=True, verbose_name="Өгөгдлийн хүснэгт харуулах")

    def __str__(self):
        return self.name

class DashboardData(models.Model):
    # Хэрэглэгчийг холбох хэсэг (ForeignKey)
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Эзэмшигч")
    category = models.ForeignKey(DashboardType, on_delete=models.CASCADE)
    json_data = models.JSONField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.category.name} ({self.created_at.strftime('%Y-%m-%d %H:%M')})"