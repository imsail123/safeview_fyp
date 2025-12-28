from django.db import models
from django.contrib.auth.models import User

class CameraAccessLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    action = models.CharField(max_length=50)  # 'viewed', 'motion_detected'
    
    def __str__(self):
        return f"{self.user.username} - {self.action} at {self.timestamp}"



class Camera(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)

    ip = models.CharField(max_length=50)
    port = models.CharField(max_length=10, default="554")
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    path = models.CharField(max_length=100, default="live")

    def rtsp_url(self):
        return f"rtsp://{self.username}:{self.password}@{self.ip}:{self.port}/{self.path}"

    def __str__(self):
        return f"{self.name} ({self.user.username})"
