from django.db import models
from tournaments.models import *
from EMS.shared import *



class Events(models.Model):
    tournament = models.ForeignKey(Tournaments, on_delete=models.CASCADE, related_name='event')
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=200, choices=EventChoices.choices)
    date = models.DateField()
    maxParticipants = models.IntegerField()
    status = models.CharField(max_length=200, choices=StatusChoices.choices, blank=True, null= True)


    def __str__(self):
        return f"{self.name} {self.type} {self.date} {self.maxParticipants} {self.status} "



