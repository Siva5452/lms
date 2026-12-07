from django.db import models
from module_management.models import Module
from accounts.models import User

# Create your models here.
class Task(models.Model):

    module=models.ForeignKey(Module,on_delete=models.CASCADE)

    title=models.CharField(max_length=200)

    description=models.TextField()
    
    created_by=models.ForeignKey(User,on_delete=models.CASCADE)