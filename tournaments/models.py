from django.db import models
from EMS.shared import StatusChoices

class Tournaments (models.Model): #imp (error handling)
    name = models.CharField(max_length=200)
    location = models.TextField()
    startDate = models.DateField()
    endDate = models.DateField(blank=True, null = True)
    maxParticipants = models.IntegerField()
    created_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=200,choices=StatusChoices.choices, blank=True, null=True)



def __str__(self):
    return f"{self.name} {self.location} {self.startDate} {self.endDate} {self.status}"



