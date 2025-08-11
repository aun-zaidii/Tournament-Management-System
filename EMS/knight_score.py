
import random







def experience_score(experience):
    score ={
        'novice' : 4 ,
        'expert' : 7 ,
        'legendary' : 10 ,
    }
    return score.get(experience,0)




def weapon_score(weapon):
    score ={
        'lance' : 5 ,
        'bow' : 5 ,
        'crossbow' : 7 ,
        'longsword' : 7,
        'arming_sword':10,
        'axe' : 10

    }
    return score.get (weapon, 0)





def armor_score(armor):
    score = {
        'leather': 5,
        'padded' : 7, 
        'brigandine': 8, 
        'scale': 9,
        'plate': 10
    }
    return score.get(armor,0)




def calculate_score(data):
    luck_factor = random.randint(-10, 10)
    score = (
        armor_score(data['armor'])+
        weapon_score(data['weapon'])+
        experience_score (data['experience'])+
        data['wins']+
        luck_factor
    )
    return score
