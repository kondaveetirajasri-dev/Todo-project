from django.db import models


class Task(models.Model):
    PRIORITY = (
        ('Low', 'Low'),
        ('Medium', 'Medium'),
        ('High', 'High'),
    )

    title = models.CharField(max_length=200)

    description = models.TextField(
        null=True,
        blank=True
    )

    complete = models.BooleanField(default=False)

    priority = models.CharField(
        max_length=10,
        choices=PRIORITY,
        default='Low'
    )

    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


from django.db import models

# Create your models here.
