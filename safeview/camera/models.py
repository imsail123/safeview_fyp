from django.db import models
from django.contrib.auth.models import User

class CameraAccessLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    timestamp = models.DateTimeField(auto_now_add=True)
    action = models.CharField(max_length=50)  # 'viewed', 'motion_detected'
    
    def __str__(self):
        return f"{self.user.username} - {self.action} at {self.timestamp}"
    


from django.db import models
from django.contrib.auth.models import User

class Camera(models.Model):
   
    admin = models.CharField(max_length=100)
    password = models.CharField(max_length=100)
    ip = models.GenericIPAddressField()
    port = models.CharField(max_length=10)
    
    def __str__(self):
        return f"{self.ip}:{self.port}"
