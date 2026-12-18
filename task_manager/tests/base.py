from datetime import timedelta

from django.contrib.auth import get_user_model
from django.utils import timezone
from django.test import TestCase

from task_manager import models


class BaseTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.task_types = [
            models.TaskType.objects.create(name=f"type{i}")
            for i in range(10)
        ]

        cls.positions = [
            models.Position.objects.create(name=f"position{i}")
            for i in range(10)
        ]

        cls.workers: list = []
        for i in range(11):
            worker = get_user_model().objects.create_user(
                username=f"username{i}",
                password=f"TesPassWord{i}tinG_5",
                first_name=f"First{i}",
                last_name=f"Last{i}",
                position_id=i,
            )
            cls.workers.append(worker)

        priorities = [
            models.Task.Priority.URGENT,
            models.Task.Priority.URGENT,
            models.Task.Priority.HIGH,
            models.Task.Priority.MEDIUM,
            models.Task.Priority.MEDIUM,
            models.Task.Priority.MEDIUM,
            models.Task.Priority.LOW,
            models.Task.Priority.LOW,
            models.Task.Priority.LOW,
            models.Task.Priority.LOW,
            models.Task.Priority.LOW,
        ]
        cls.tasks: list[models.Task] = []
        for i in range(10):
            time = timezone.now() + timedelta(days=i if i > 5 else -i)

            task = models.Task.objects.create(
                name=f"Task{i}",
                description=f"Lorem ipsum dolor sit amet,"
                            f" consectetur adipisicing elit."
                            f" Cum doloremque eius harum"
                            f" ipsam quam qui ullam!{i}",
                deadline=time,
                is_completed=i > 5,
                priority=priorities[i],
                task_type=cls.task_types[i]
            )
            task.assignees.set((cls.workers[i], cls.workers[i + 1]))
            cls.tasks.append(task)
