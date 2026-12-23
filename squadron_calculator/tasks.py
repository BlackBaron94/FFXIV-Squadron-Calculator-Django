from celery import shared_task


@shared_task(bind=True)
def count_a_lot(self):
    for i in range(10000):
        self.update_state(
            state='PROGRESS',
            meta={
                "number": f"{i}"
            }
        )
    return 'Done'



@shared_task(bind=True)
def optimize(self, mission_id):
    from .models import SquadronMission
    from .optimizer_utils import do_stuff
    mission = SquadronMission.objects.get(id=mission_id)
    do_stuff(mission)
    return 'Done'