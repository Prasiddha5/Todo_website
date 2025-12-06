from django.db import models

# Create your models here.


#If there is any change in moels.py do these:
# Python manage.py makemigrations
# Python manage.py migrate

class Todo(models.Model):
    title=models.CharField(max_length=255)
    def __str__(self): #agadi paxadi double underscore ho
        return self.title
    