from django.db import models
from EMS.shared import *
from tournaments.models import Tournaments
from events.models import Events
from EMS.shared import StatusChoices
from teams.models import Teams

class Knights (models.Model):

    name = models.CharField(max_length=200)
    region = models.TextField()
    team = models.ForeignKey(Teams, on_delete=models.SET_NULL, blank=True, null=True, related_name='knights')
    speciality = models.CharField(max_length=200)
    experience = models.CharField(max_length=200,choices=ExperienceChoices.choices)
    horse = models.CharField(max_length=200)
    armor = models.CharField(max_length=200,choices=ArmorChoices.choices, blank=True, null=True)
    weapon = models.CharField(max_length=200,choices=WeaponChoices.choices, blank=True, null=True)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return f"{self.id} {self.name} {self.region} {self.speciality} {self.experience} {self.horse} {self.armor} {self.weapon} {self.wins} {self.losses}"





class Registrations (models.Model):
    tournament = models.ForeignKey(Tournaments,on_delete=models.CASCADE)
    knight = models.ForeignKey(Knights,on_delete=models.CASCADE)
    events = models.ManyToManyField(Events)
    registration_date = models.DateTimeField(auto_now_add=True, blank=True, null=True)
    status = models.CharField(max_length=200, choices=StatusChoices, blank=True, null=True)
    
    def __str__(self):
        return f"{self.tournament} {self.knight} {self.events} {self.registration_date} {self.status}"
    

