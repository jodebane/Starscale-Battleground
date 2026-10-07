import card_lookup
import card_classes


###print(list(card_lookup.cardsearch("starscale alpha")[0]))



###turns a result from card lookup into an object

def new_card_object(listinput):

    listresult = list(card_lookup.cardsearch(listinput))
    ###parameters do not fit neatly with the way results of card_lookup are displayed, so 
    ###there needs to be a rearranging of the list items
    ###self, id, name, card_type, card_subtype, tags, rule_text, ep_cost, atk_power, hit_points
    id=listresult[0]
    name = listresult[1]
    type = listresult[2]
    subtype = listresult[3]
    other_subtype = listresult[4]
    tags = listresult[5]
    ep_cost = listresult[6]
    mission_cost = listresult[7]
    atk_power = listresult[8]
    hit_points = listresult[9]
    rule_text = listresult[10]
    
   ###converts unit card result to object

    if listresult[2] == "Unit":
        return card_classes.unit(
                                 id,
                                 name,
                                 type,
                                 subtype,
                                 tags,
                                 rule_text, 
                                 ep_cost,
                                 atk_power,
                                 hit_points
                                 )

    if listresult[2] == "Building":
        return card_classes.building(id,
                                     name,
                                     type,
                                     tags,
                                     rule_text,
                                     subtype, 
                                     ep_cost,
                                     hit_points
                                     )
    if listresult[2] == "Ability":
        return card_classes.ability(id,
                                     name,
                                     type,
                                     tags,
                                     rule_text,
                                     subtype, 
                                     ep_cost
                                     )
    if listresult[2] == "Mission":
            return card_classes.mission(id,
                                         name,
                                         type,
                                         tags,
                                         rule_text, 
                                         ep_cost,
                                         mission_cost
                                         )
    if listresult[2] == "Enhancement":
                return card_classes.enhancement(id,
                                             name,
                                             type,
                                             tags,
                                             rule_text, 
                                             ep_cost
                                             )
    
    if listresult[2] == "Item":
                return card_classes.item(id,
                                        name,
                                        type,
                                        tags,
                                        rule_text,
                                        subtype,
                                        other_subtype,
                                        ep_cost
                                        )
    
    if listresult[2] == "Policy":
                return card_classes.policy(id,
                                        name,
                                        type,
                                        tags,
                                        rule_text,
                                        ep_cost
                                        )
    if listresult[2] == "Headquarters":
                return card_classes.headquarters(id,
                                        name,
                                        type,
                                        tags,
                                        rule_text,
                                        hit_points,
                                        )
    

for i in range(0, len(decklist)):
    new_card_object(decklist[i]).printinfo()



