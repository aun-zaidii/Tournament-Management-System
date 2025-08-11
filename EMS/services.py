from knights.models import *
import math
from matches.models import Matches, MatchParticipant, MatchBrackets
from datetime import datetime
import random
from teams.models import Teams
from django.db.models import Count
from django.contrib.contenttypes.models import ContentType

class TournamentService:
    def start(self , id):
        try:
            Tournaments.objects.filter(id=id).first()
            team_winners = []
            solo_winners=[]
            events = Events.objects.filter(tournament = id).values_list('id',flat=True)
            for event in events:
                print (event)
                solo_winner = self.registered_knights(event,1)
                solo_winners.append(solo_winner)
                team_winner = self.registered_teams(event,1)
                team_winners.append(team_winner)
            return {
                "solo_winners":solo_winners,
                "team_winners":team_winners
            }
        except Exception as e:
            return {"error": str(e)}




    def get_team_winner(self , t1 , t2):
        team1 = Teams.objects.filter(id = t1).first()
        team2 = Teams.objects.filter(id = t2).first()
        team1.score = (self.calculate_team_score(t1))
        team1.save()
        team2.score = (self.calculate_team_score(t2))
        team2.save()
        if team1.score==team2.score:
            luck1 = random.randint(-10, 10)
            luck2 = random.randint(-10, 10)
            if luck1 == luck2:
                luck2 = random.randint(-10, 10)
            p1 = team1.score+luck1
            p2 = team2.score+luck2
            if p1 < p2:
                winner = t2
                return winner
            else:
                winner = t1
                return winner        
        elif team1.score>team2.score:
            winner = t1
            return winner
        elif team2.score>team1.score:
            winner = t2
            return winner




    def get_winner(self , id1 , id2):
        knight1 = Knights.objects.filter(id = id1).first()
        knight2 = Knights.objects.filter(id = id2).first()
        if knight1.score==knight2.score:
            luck1 = random.randint(-10, 10)
            luck2 = random.randint(-10, 10)
            p1 = knight1.score+luck1
            p2 = knight2.score+luck2
            if p1 < p2:
                winner = id2
                return winner
            else:
                winner = id1
                return winner        
        elif knight1.score>knight2.score:
            winner = id1
            return winner
        elif knight2.score>knight1.score:
            winner = id2
            return winner




    def knights_bracket(self, knights, event_id,round):
        if len(knights) == 1:
            return knights
        else:
            event = Events.objects.filter(id=event_id).first()
            if len(knights)%2 !=0:
                total_slots = len(knights)+1 
                while len(knights) < total_slots:
                    knights.append(None)  
            next_round = [] 

            brackets= []
            
            for i in range(0, len(knights), 2):
                player1=knights[i]
                player2=knights[i+1]
                
                if knights[i]!=None:
                    p1 = Knights.objects.filter(id = knights[i]).first()
                    pair1 = p1.name
                else:
                    pair1 = None

                if knights[i+1]!=None:
                    p2 = Knights.objects.filter(id = knights[i+1]).first()
                    pair2 = p2.name
                else:
                    pair2 = None

                pair= f'({pair1}, {pair2})'
                brackets.append(pair)
                if player1 == None and player2 == None:
                    winner = None
                elif player1 == None:
                    winner = player2
                elif player2 ==None:
                    winner = player1
                else:
                    player1_obj = Knights.objects.filter(id = player1).first()
                    player2_obj = Knights.objects.filter(id = player2).first()




                    participant1,_ = MatchParticipant.objects.get_or_create(
                        content_type = ContentType.objects.get_for_model(player1_obj),
                        object_id = player1_obj.id
                    )

                    participant2,_ = MatchParticipant.objects.get_or_create(
                        content_type = ContentType.objects.get_for_model(player2_obj),
                        object_id = player2_obj.id
                    )


                    match = Matches.objects.create(
                    event=event,
                    participant1=participant1,
                    participant2=participant2,
                    scheduledTime=datetime.now()
                    )
                    winner = self.get_winner(player1,player2)
                    if winner:
                        if player1 != winner:
                            loser = player1
                            w = participant2
                        elif player2 != winner:
                            loser = player2
                            w = participant1
                        loser_knight = Knights.objects.filter(id = loser).first()
                        winner_knight = Knights.objects.filter(id = winner).first()
                        loser_knight.losses +=1
                        winner_knight.wins +=1
                        loser_knight.save()
                        winner_knight.save()
                        match.winner  = w
                        match.score = f"{player1_obj.score} - {player2_obj.score}"
                        match.notes = f"{winner_knight.name} win this match because he performed very well and his scored more then other player"
                        match.completedat = datetime.now()
                        match.save()
            

                next_round.append(winner)
            
            MatchBrackets.objects.create(brackets = str(brackets),round = round , event = event)
            round+=1
            return self.knights_bracket(next_round,event_id,round)





    def registered_knights(self, event_id ,round):
    
        registrations = Registrations.objects.filter(events =event_id)
        knights = [reg.knight.id for reg in registrations]
        answer = self.knights_bracket(knights,event_id,round)
        final_answer = (answer[0],event_id)
        return final_answer
            



    def calculate_team_score(self, id):
        score = 0
        knights = Knights.objects.filter(team = id)
        for knight in knights:
            score +=knight.score
            print(score)
        return score






    def registered_teams (self, event_id,round):
        teams = list(Teams.objects.annotate(knight_count = Count('knights')).filter(events = event_id , knight_count__gte = 3 ).values_list('id',flat=True))
        answer = self.teams_bracket(teams,event_id, round)
        final_answer = (answer[0],event_id)
        return final_answer






    def teams_bracket(self, teams, event_id, round):
        if len(teams) == 1:
            return teams
        else:
            event = Events.objects.filter(id=event_id).first()
            if len(teams)%2 !=0:
                total_slots = len(teams)+1 
                while len(teams) < total_slots:
                    teams.append(None)  
            next_round = [] 
            brackets= []
            for i in range(0, len(teams), 2): 
                team1=teams[i]
                team2=teams[i+1]
                if teams[i]!=None:
                    p1 = Teams.objects.filter(id = teams[i]).first()
                    pair1 = p1.name
                else:
                    pair1 = None

                if teams[i+1]!=None:
                    p2 = Teams.objects.filter(id = teams[i+1]).first()
                    pair2 = p2.name
                else:
                    pair2 = None

                pair= f'({pair1}, {pair2})'
                brackets.append(pair)
                if team1 == None and team2 == None:
                    winner = None
                elif team1 == None:
                    winner = team2
                elif team2 ==None:
                    winner = team1
                else:
                    team1_obj = Teams.objects.filter(id = team1).first()
                    team2_obj = Teams.objects.filter(id = team2).first()
                    participant1,_ = MatchParticipant.objects.get_or_create(
                        content_type = ContentType.objects.get_for_model(team1_obj),
                        object_id = team1_obj.id
                    )

                    participant2,_ = MatchParticipant.objects.get_or_create(
                        content_type = ContentType.objects.get_for_model(team2_obj),
                        object_id = team2_obj.id
                    )

                    match = Matches.objects.create(
                    event=event,
                    participant1=participant1,
                    participant2=participant2,
                    scheduledTime=datetime.now()
                    )
                    winner = self.get_team_winner(team1,team2)
                    if winner:
                        if team1 != winner:
                            loser = team1
                            w=participant2
                        elif team2 != winner:
                            loser = team2
                            w = participant1
                        loser_team = Teams.objects.filter(id = loser).first()
                        winner_team = Teams.objects.filter(id = winner).first()
                        loser_team.losses +=1
                        winner_team.wins +=1
                        loser_team.save()
                        winner_team.save()
                        match.winner  = w
                        match.score = f"{team1_obj.score} - {team2_obj.score}"
                        match.notes = f"{winner_team.name} win this match because he performed very well and his scored more then other player"
                        match.completedat = datetime.now()
                        match.save()

                next_round.append(winner)
            MatchBrackets.objects.create(brackets = str(brackets),round = round , event = event)
            round+=1
            return self.teams_bracket(next_round,event_id,round)