from django.db import models

class Participant(models.Model):
    name = models.CharField(max_length=100, blank=True, null=True)
    college = models.CharField(max_length=150, blank=True, null=True)
    branch = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True, blank=True, null=True)
    phone = models.CharField(max_length=15, blank=True, null=True)
    event = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name if self.name else "Unnamed Participant"