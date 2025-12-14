from django.db import models
from portfolio.models import Portfolio   # add this import

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    short_description = models.CharField(max_length=500)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)

    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)

    technologies = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    featured = models.BooleanField(default=False)

    # NEW: connect project to a portfolio (optional for normal projects)
    portfolio = models.ForeignKey(
        Portfolio,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='projects'
    )

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
