
###base class for a card, featuring the attributes that are shared by all cards

class card():
###attributes for printing
    _print_attrs = [
        ("ID", "id"),
        ("NAME", "name"),
        ("TYPE", "card_type"),
        ("TAGS", "tags"),
        ("RULE TEXT", "rule_text"),
    ]

    def __init__(self, id, name, card_type, tags, rule_text):
        self.id = id
        self.name = name
        self.card_type = card_type
        self.tags = tags
        self.rule_text = rule_text

###prints information on the card
    def printinfo(self):
        for label, attr in self._print_attrs:
            print(f"{label}: {getattr(self, attr)}")
        print("   ")

###unit subclass

class unit(card):
    _print_attrs = card._print_attrs + [
        ("SUBTYPE", "card_subtype"),
        ("ENERGY POINT COST", "ep_cost"),
        ("ATTACK POWER", "atk_power"),
        ("HIT POINTS", "hit_points"),
    ]

    def __init__(self, id, name, card_type, card_subtype, tags, rule_text, ep_cost, atk_power, hit_points):
        super().__init__(id, name, card_type, tags, rule_text)
        self.card_subtype= card_subtype
        self.ep_cost = ep_cost
        self.atk_power = atk_power
        self.hit_points = hit_points
   

###building subclass 
class building(card):
    _print_attrs = card._print_attrs + [
            ("SUBTYPE", "card_subtype"),
            ("ENERGY POINT COST", "ep_cost"),
            ("HIT POINTS", "hit_points"),
        ]
    
    def __init__(self, id, name, card_type, tags, rule_text, card_subtype, ep_cost, hit_points):
        super().__init__(id, name, card_type, tags, rule_text)
        self.card_subtype = card_subtype
        self.ep_cost = ep_cost
        self.hit_points = hit_points
    

###ability subclass
class ability(card):
    _print_attrs = card._print_attrs + [
                ("SUBTYPE", "card_subtype"),
                ("ENERGY POINT COST", "ep_cost")
            ]
    
    def __init__(self, id, name, card_type, tags, rule_text, card_subtype, ep_cost):
        super().__init__(id, name, card_type, tags, rule_text)
        self.card_subtype = card_subtype
        self.ep_cost = ep_cost
   

###mission subclass
class mission(card):
    _print_attrs = card._print_attrs + [
                ("ENERGY POINT COST", "ep_cost"),
                ("MISSION COST", "mission_cost")
            ]
    
    def __init__(self, id, name, card_type, tags, rule_text, ep_cost, mission_cost):
        super().__init__(id, name, card_type, tags, rule_text)
        self.ep_cost = ep_cost
        self.mission_cost = mission_cost
   
###enhancement subclass
class enhancement(card):
    _print_attrs = card._print_attrs + [
                    ("ENERGY POINT COST", "ep_cost"),
                ]
    
    def __init__(self, id, name, card_type, tags, rule_text, ep_cost):
        super().__init__(id, name, card_type, tags, rule_text)
        self.ep_cost = ep_cost
   
####subclass for item cards
class item(card):
    _print_attrs = card._print_attrs + [
                    ("SUBTYPE", "card_subtype"),
                    ("OTHER SUBTYPE", "other_subtype"),
                    ("ENERGY POINT COST", "ep_cost")
                ]
    
    def __init__(self, id, name, card_type, tags, rule_text, card_subtype, other_subtype, ep_cost):
        super().__init__(id, name, card_type, tags, rule_text)
        self.card_subtype=card_subtype
        self.other_subtype=other_subtype
        self.ep_cost = ep_cost

####subclass for policy cards
class policy(card):
    _print_attrs = card._print_attrs + [
                    ("ENERGY POINT COST", "ep_cost")
                ]
    
    def __init__(self, id, name, card_type, tags, rule_text, ep_cost):
        super().__init__(id, name, card_type, tags, rule_text)
        self.ep_cost = ep_cost
    
###sybclass for headquarters cards
class headquarters(card):
    _print_attrs = card._print_attrs + [
                    ("HIT POINTS", "hit_points")
                ]
    
    def __init__(self, id, name, card_type, tags, rule_text, hit_points):
        super().__init__(id, name, card_type, tags, rule_text)
        self.hit_points = hit_points
  

####testing

Spacepiratehideaway = headquarters("200", "Space Pirate Hideaway", 
                                   "Headquarters", "#pirate", "THE ONE PIECE IS REAL!!!!!!", 40)

###Spacepiratehideaway.printinfo()
        