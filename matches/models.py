from django.db import models
from events.models import Events
from knights.models import Knights
from teams.models import Teams
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey








class MatchParticipant(models.Model):
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    participant = GenericForeignKey('content_type', 'object_id')

    def __str__(self):
        return str(self.participant)



class Matches(models.Model):
    event = models.ForeignKey(Events, on_delete=models.CASCADE, related_name='match')
    participant1 = models.ForeignKey(MatchParticipant, on_delete=models.CASCADE, related_name='participant1')
    participant2 = models.ForeignKey(MatchParticipant, on_delete=models.CASCADE, related_name= 'participant2')
    winner = models.ForeignKey(MatchParticipant, on_delete=models.CASCADE, related_name='winner', null=True, blank=True)
    score = models.CharField(max_length = 200, blank = True, null=True)
    notes = models.TextField(null = True, blank = True)
    scheduledTime = models.DateTimeField()
    completedat = models.DateTimeField(blank = True, null= True)

    def __str__(self):
        return f"{self.event} {self.participant1} {self.participant2}  {self.winner} {self.score} {self.notes} {self.scheduledTime} {self.completedat}"





class MatchBrackets(models.Model):
    event = models.ForeignKey(Events, on_delete=models.CASCADE)
    brackets = models.TextField()
    round = models.IntegerField()