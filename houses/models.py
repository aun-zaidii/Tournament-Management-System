from django.db import models
from tournaments.models import Tournaments






class Houses (models.Model):
    name = models.CharField(max_length=200)
    tournament = models.ForeignKey(Tournaments, on_delete=models.CASCADE) 
    created_at = models.DateTimeField(auto_now=True)
    wins = models.IntegerField(blank=True, null=True)
    losses = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.name}, {self.wins}, {self.losses}"






