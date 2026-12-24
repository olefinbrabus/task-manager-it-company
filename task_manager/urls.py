from django.urls import path

from task_manager.views import (
    IndexView,
    PositionCreateView,
    PositionListView,
    PositionUpdateView,
    PositionDeleteView,
    TaskListView,
    TaskDetailView,
)

app_name = "task_manager"

urlpatterns = [
    path("", IndexView.as_view(), name="index"),
    # path("task-type/", TaskTypeListView.as_view(), name="task-type-list"),
    # path(
    #     "task-type/create/",
    #     TaskTypeCreateView.as_view(),
    #     name="task-type-create"
    # ),
    # path(
    #     "task-type/<int:pk>/update",
    #     TaskTypeUpdateView.as_view(),
    #     name="task-type-update",
    # ),
    # path(
    #     "task-type/<int:pk>/delete",
    #     TaskTypeDeleteView.as_view(),
    #     name="task-type-delete",
    # ),
    path("task/", TaskListView.as_view(), name="task-list"),
    path("task/<int:pk>/", TaskDetailView.as_view(), name="task-detail"),
    # path("task/create/", TaskCreateView.as_view(), name="task-create"),
    # path(
    #     "task/<int:pk>/update",
    #     TaskUpdateView.as_view(),
    #     name="task-update"
    # ),
    # path(
    #     "task/<int:pk>/delete",
    #     TaskDeleteView.as_view(),
    #     name="task-delete"
    # ),
    path("position/", PositionListView.as_view(), name="position-list"),
    path("position/create/", PositionCreateView.as_view(), name="position-create"),
    path(
        "position/<int:pk>/update/",
        PositionUpdateView.as_view(),
        name="position-update",
    ),
    path(
        "position/<int:pk>/delete",
        PositionDeleteView.as_view(),
        name="position-delete"
    ),
    # path("worker/", TaskListView.as_view(), name="worker-list"),
    # path("worker/<int:pk>/", TaskDetailView.as_view(), name="worker-detail"),
    # path("worker/create/", TaskCreateView.as_view(), name="worker-create"),
]
