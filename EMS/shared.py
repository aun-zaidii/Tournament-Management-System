from django.db import models



class StatusChoices (models.TextChoices):
    upcoming = "upcoming","Upcomming"
    registration_open = "registration_open","Registration_Open"
    completed = "completed","Completed"
    cancelled = "cancelled", "Cancelled"


class EventChoices (models.TextChoices):
    jousting = "jousting","Jousting"
    archery = "archery","Archery"
    sword_fighting = "sword_fighting","Sword_fighting"
    horse_racing = "horse_racing","Horse_Racing"


class ExperienceChoices (models.TextChoices):
    novice = "novice","Novice"
    expert = "expert","Expert"
    legendary = "legendary","Legendary"


class ArmorChoices(models.TextChoices):
    # Light Armor - for speed-based events
    leather = "leather", "Leather"
    padded = "padded", "Padded"
    
    # Medium Armor - balanced protection
    brigandine = "brigandine", "Brigandine"
    scale = "scale", "Scale"
    
    # Heavy Armor - used in melee and jousting
    plate = "plate", "Plate"



class WeaponChoices(models.TextChoices):
    # Jousting
    lance = "lance", "Lance"
    
    # Archery
    bow = "bow", "Bow"
    crossbow = "crossbow", "Crossbow"

    # Sword Fighting
    longsword = "longsword", "Longsword"
    arming_sword = "arming_sword", "Arming Sword"
    axe = "axe", "Axe"
    


