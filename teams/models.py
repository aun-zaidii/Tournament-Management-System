from django.db import models
from houses.models import Houses
from events.models import Events





class Teams (models.Model):

    name = models.CharField(max_length=200)
    house = models.ForeignKey(Houses, on_delete=models.CASCADE)
    events = models.ManyToManyField(Events)
    speciality = models.CharField(max_length=200)
    wins = models.IntegerField(default=0)
    losses = models.IntegerField(default=0)
    score = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)




    def __str__(self):
        return f"{self.name} {self.speciality} {self.wins} {self.losses} {self.events}"

