from django.db import models

class Asset(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Incident(models.Model):
    asset = models.ForeignKey(Asset, on_delete=models.CASCADE, related_name='incidents')
    title = models.CharField(max_length=255)
    summary = models.TextField()
    status = models.CharField(max_length=50, default='open')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} ({self.asset.name})"
