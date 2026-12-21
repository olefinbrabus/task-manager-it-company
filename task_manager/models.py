from django.contrib.auth.models import AbstractUser
from django.db import models

from config import settings


class TaskType(models.Model):
    name = models.CharField(max_length=255, unique=True)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name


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
    task_type = models.ForeignKey(
        TaskType,
        on_delete=models.CASCADE,
        related_name="tasks",
    )
    assignees = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="assigned_tasks",
    )

    class Meta:
        ordering = ("is_completed", "priority", "deadline", "name")

    def __str__(self):
        return f"{self.name}, deadline: {self.deadline} ({self.get_priority_display()})"


class Position(models.Model):
    name = models.CharField(max_length=255, unique=True)

    class Meta:
        ordering = ("name",)

    def __str__(self):
        return self.name


class Worker(AbstractUser):
    position = models.ForeignKey(
        Position,
        on_delete=models.SET_NULL,
        related_name="workers",
        blank=True,
        null=True,
    )

    REQUIRED_FIELDS = ["email"]

    class Meta:
        ordering = ("username",)

    def __str__(self):
        return (
            f"{self.username},"
            f" {self.position.name if self.position else 'without position'}:"
            f" ({self.first_name} {self.last_name})"
        )
