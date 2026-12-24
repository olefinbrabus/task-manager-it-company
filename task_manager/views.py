from django.contrib.auth import get_user_model
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import QuerySet, Prefetch
from django.http import HttpResponse, HttpRequest, Http404
from django.http.response import HttpResponseRedirect
from django.shortcuts import render
from django.views import generic
from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView,
    TemplateView
)
from django.urls import reverse, reverse_lazy

from task_manager.forms import PositionForm, TaskForm
from task_manager.models import Position, Task, TaskType

User = get_user_model()


class IndexView(TemplateView):
    template_name = "task_manager/index.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["worker_count"] = User.objects.count()
        context["positions_count"] = Position.objects.count()
        context["tasks_count"] = Task.objects.filter(is_completed=True).count()
        context["tasks_type_count"] = TaskType.objects.count()
        num_visits = self.request.session.get("num_visits", 0) + 1
        self.request.session["num_visits"] = num_visits
        context["num_visits"] = num_visits
        return context


class PositionListView(LoginRequiredMixin, ListView):
    model = Position
    paginate_by = 5
    template_name = "task_manager/position_list.html"


class PositionCreateView(LoginRequiredMixin, CreateView):
    model = Position
    form_class = PositionForm
    template_name = "task_manager/position_form.html"
    success_url = reverse_lazy("task_manager:position-list")


class PositionUpdateView(LoginRequiredMixin, UpdateView):
    model = Position
    form_class = PositionForm
    template_name = "task_manager/position_form.html"
    success_url = reverse_lazy("task_manager:position-list")


class PositionDeleteView(LoginRequiredMixin, DeleteView):
    model = Position
    template_name = "task_manager/position_confirm_delete.html"
    success_url = reverse_lazy("task_manager:position-list")


class TaskListView(LoginRequiredMixin, ListView):
    model = Task
    paginate_by = 2
    queryset = Task.objects.select_related(
        "task_type"
    ).prefetch_related("assignees")
    template_name = "task_manager/task_list.html"

class TaskDetailView(LoginRequiredMixin, DetailView):
    model = Task
    template_name = "task_manager/task_detail.html"
    queryset = Task.objects.select_related(
        "task_type"
    ).prefetch_related("assignees")


class TaskCreateView(LoginRequiredMixin, CreateView):
    model = Task
    form_class = TaskForm
