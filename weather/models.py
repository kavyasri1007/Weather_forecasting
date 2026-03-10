from django.db import models

class WeatherHistory(models.Model):
    city = models.CharField(max_length=100)
    temperature = models.FloatField()
    wind_speed = models.FloatField()
    condition = models.CharField(max_length=200)
    search_time = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.city
