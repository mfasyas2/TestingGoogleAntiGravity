from django.db import models

# Create your models here.
class Notes(models.Model):
    title = models.CharField(max_length=50)
    subtitle = models.CharField(max_length=100)
    pub_date = models.DateField("date published")
    content = models.TextField()
    updated_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title