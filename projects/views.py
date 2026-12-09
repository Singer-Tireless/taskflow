from django.shortcuts import render, redirect
from projects.forms import ProjectForm, TaskForm
from projects.models import Project, Task, Comment, ProjectMember
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden


def project_list(request):
    if request.user.is_authenticated:
        projects = Project.objects.filter(projectmember__user=request.user).distinct().order_by('-created_at')
    else:
        projects = []
    context = {'projects': projects}
    return render(request, "projects/project_list.html", context=context)


@login_required
def project_detail(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    membership = ProjectMember.objects.filter(project=project, user=request.user).first()
    if membership is None:
        return HttpResponseForbidden("У вас нет доступа к этому проекту")
    
    tasks = Task.objects.filter(project=project)
    todo = tasks.filter(status=Task.Status.TODO)
    in_progress = tasks.filter(status=Task.Status.IN_PROGRESS)
    done = tasks.filter(status=Task.Status.DONE)

    context = {'project': project,
               'membership': membership,
               'tasks': tasks,
               'todo': todo,
               'in_progress': in_progress,
               'done': done
               }
    
    return render(request, "projects/project_detail.html", context=context)


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
    if membership is None:
        return HttpResponseForbidden("У вас нет доступа к этой задаче")
    
    comments = Comment.objects.filter(task=task)

    context = {'task': task,
               'comments': comments}
    
    return render(request, "projects/task_detail.html", context=context)


@login_required
def project_create(request):
    if request.method == "POST":
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            ProjectMember.objects.create(project=project, user=request.user, role=ProjectMember.Role.OWNER)

            return redirect('projects:project_detail', project_id=project.id) 
    else:
        form = ProjectForm()

    context = {
        'form': form, 
        'title': 'Новый проект'
    }

    return render(request, 'projects/form.html', context=context)

@login_required
def task_create(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    membership = ProjectMember.objects.filter(project=project, user=request.user).first()
    if membership is None or membership.role == ProjectMember.Role.VIEWER:
        return HttpResponseForbidden("Наблюдатели не могут создавать задачи")
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.project = project
            task.save()

            return redirect('projects:project_detail', project_id=project_id)
    else:
        form = TaskForm()

    context = {
        'form': form,
        'title': 'Новая задача'
    }
    return render(request, 'projects/form.html', context=context)
