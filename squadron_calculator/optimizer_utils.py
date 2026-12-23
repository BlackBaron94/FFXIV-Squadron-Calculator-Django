from .models import SquadronMember, SquadronMission
from math import factorial
class Scenario:
    def __init__(self):
        pass

class MemberCombination:
    def __init__(self, members):
        self.members = members

    def add_mem(self, member):
        if len(self.members) >= 4:
            raise ValueError("Cannot add more than 4 members to a combination.")
        self.members.add(member)

    def __eq__(self, other):
        if not isinstance(other, MemberCombination):
            return NotImplemented
        return self.members == other.members
    
def enum_all_combs(total_members):
    return factorial(total_members)

def do_stuff(mission_to_solve):
    members = SquadronMember.objects.select_related(
        'chemistry'
    ).all().order_by('-chemistry__priority')
    if members.count() < 4:
        raise ValueError("Not enough members to form a combination.")
    combs = []
    for first_member in members:
        for second_member in members.exclude(id=first_member.pk):
            for third_member in members.exclude(id__in=[first_member.pk, second_member.pk]):
                for fourth_member  in members.exclude(id__in=[first_member.pk, second_member.pk, third_member.pk]):
                    combo = {first_member, second_member, third_member, fourth_member}
                    if combo not in combs:
                        combs.append(combo)

    missions = []
    for combo in combs:
        