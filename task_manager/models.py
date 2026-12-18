from django.contrib.auth.models import AbstractUser
from django.db import models
from django.urls import reverse

from config import settings


class Task(models.Model):
    class Priority(models.TextChoices):
        URGENT = "UG", "Urgent"
        HIGH = "HI", "High"
        MEDIUM = "ME", "Medium"
        LOW = "LO", "Low"

    name = models.CharField(max_length=255)
    description = models.TextField()
    deadline = models.DateTimeField()
    is_completed = models.BooleanField(default=False)
    priority = models.CharField(
        max_length=15,
        choices=Priority.choices,
        default=Priority.MEDIUM,
    )

    class Meta:
        ordering = ("is_completed", "priority", "deadline", "name")



class TaskType(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name


class Worker(AbstractUser):

    class Meta:
        ordering = ("username",)


class Position(models.Model):
    name = models.CharField(max_length=255)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name
