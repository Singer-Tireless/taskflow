from django.shortcuts import render
from projects.models import Project, Task, Comment
from django.shortcuts import get_object_or_404


def project_list(request):
    projects = Project.objects.all()
    context = {'projects': projects}
    return render(request, "projects/project_list.html", context=context)


def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    tasks = Task.objects.filter(project=project)
    todo = tasks.filter(status=Task.Status.TODO)
    in_progress = tasks.filter(status=Task.Status.IN_PROGRESS)
    done = tasks.filter(status=Task.Status.DONE)
    context = {'project': project,
               'tasks': tasks,
               'todo': todo,
               'in_progress': in_progress,
               'done': done
               }
    return render(request, "projects/project_detail.html", context=context)


def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    comments = Comment.objects.filter(task=task)
    context = {'task': task,
               'comments': comments}
    return render(request, "projects/task_detail.html", context=context)
