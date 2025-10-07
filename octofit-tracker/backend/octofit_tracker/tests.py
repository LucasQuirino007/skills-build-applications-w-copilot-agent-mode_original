from django.test import TestCase
from .models import Team, User, Activity, Workout, Leaderboard

class ModelsTestCase(TestCase):
    def setUp(self):
        marvel = Team.objects.create(name='Marvel')
        dc = Team.objects.create(name='DC')
        ironman = User.objects.create_user(username='ironman', email='ironman@marvel.com', team=marvel)
        batman = User.objects.create_user(username='batman', email='batman@dc.com', team=dc)
        Activity.objects.create(user=ironman, type='run', duration=30)
        Workout.objects.create(name='Cardio Blast', description='Intenso treino de cardio')
        Leaderboard.objects.create(team=marvel, points=100)

    def test_team_count(self):
        self.assertEqual(Team.objects.count(), 2)
    def test_user_count(self):
        self.assertEqual(User.objects.count(), 2)
    def test_activity_count(self):
        self.assertEqual(Activity.objects.count(), 1)
    def test_workout_count(self):
        self.assertEqual(Workout.objects.count(), 1)
    def test_leaderboard_count(self):
        self.assertEqual(Leaderboard.objects.count(), 1)
