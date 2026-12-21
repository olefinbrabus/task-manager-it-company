from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from task_manager.models import Task, TaskType, Position

User = get_user_model()


@admin.register(User)
class WorkerAdmin(UserAdmin):
    # filter_horizontal = ("assigned_tasks",)
    list_display = admin.ModelAdmin.list_display + ("position",)
    fieldsets = UserAdmin.fieldsets + (
        ("Additional info", {"fields": ("position",)}),
        ("Tasks", {"fields": ("assigned_tasks",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Additional info",
            {
                "fields": (
                    "first_name",
                    "last_name",
                )
            },
        ),
        ("Tasks", {"fields": ("assigned_tasks",)}),
    )


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    filter_horizontal = ("assignees",)
    list_display = (
        "name",
        "is_completed",
        "priority",
        "deadline",
        "assignees__username",
    )
    list_filter = ("is_completed", "priority", "deadline", "assignees__username")
    search_fields = ("name", "description", "assignees__username", "assignees__first_name")


admin.site.register(Position)

admin.site.register(TaskType)
