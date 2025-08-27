from django.db import models

# Create your models here.
class Anime(models.Model):
    title = models.CharField(max_length=200)
    description= models.TextField()
    genre = models.CharField(max_length=100,default="Unknown")
    image_url = models.URLField(blank=True)
    start_date = models.DateField()
    end_date= models.DateField(blank=True, null=True)
    episodes = models.PositiveIntegerField()

    def __str__(self):
        return self.title