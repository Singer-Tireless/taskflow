from django.shortcuts import render, redirect
from projects.forms import ProjectForm, TaskForm, InviteMemberForm, CommentForm
from projects.models import Project, Task, Comment, ProjectMember
from users.models import User
from django.contrib.auth import get_user_model
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.db.models import Q

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from .serializers import TaskStatusSerializer


User = get_user_model()


class TaskStatusUpdateAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def patch(self, request, task_id):
        task = get_object_or_404(Task, id=task_id)
        membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
        if membership is None or membership.role == ProjectMember.Role.VIEWER:
            return Response({'detail':'Недостаточно прав'}, status=status.HTTP_403_FORBIDDEN)
        serializer = TaskStatusSerializer(task, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        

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
    
    tasks = Task.objects.filter(project=project).order_by('-created_at')
    search_query = request.GET.get('q', '').strip()
    priority_filter = request.GET.get('priority','')
    if search_query:
        tasks = tasks.filter(Q(title__icontains=search_query) | Q(description__icontains=search_query))
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    todo = tasks.filter(status=Task.Status.TODO)
    in_progress = tasks.filter(status=Task.Status.IN_PROGRESS)
    done = tasks.filter(status=Task.Status.DONE)

    context = {'project': project,
               'membership': membership,
               'tasks': tasks,
               'search_query': search_query,
               'priority_filter': priority_filter,
               'todo': todo,
               'in_progress': in_progress,
               'done': done,
               'priorities': Task.Priority.choices
               }
    
    return render(request, "projects/project_detail.html", context=context)


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
    if membership is None:
        return HttpResponseForbidden("У вас нет доступа к этой задаче")
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.task = task
            comment.author = request.user
            comment.save()

            return redirect('projects:task_detail', task_id=task_id)
    else:
        form = CommentForm()
        
    comments = Comment.objects.filter(task=task).order_by('-created_at')

    context = {
        'form': form,
        'task': task,
        'comments': comments,
        'membership': membership,
        'statuses': Task.Status.choices
    }
    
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


@login_required
def project_invite(request, project_id):
    project = get_object_or_404(Project, id=project_id)
    membership = ProjectMember.objects.filter(project=project, user=request.user).first()
    if membership is None or membership.role != ProjectMember.Role.OWNER:
        return HttpResponseForbidden("Только владелец может приглашать участников")
    if request.method == 'POST':
        form = InviteMemberForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            invited_user = User.objects.filter(username=username).first()
            if invited_user == project.owner:
                form.add_error('username', 'Нельзя изменить роль владельца проекта')
            elif not invited_user:
                form.add_error('username', 'Пользователь с таким логином не найден')
            else:
                ProjectMember.objects.update_or_create(project=project, user=invited_user, defaults={'role': form.cleaned_data['role']})
                return redirect('projects:project_detail', project_id=project.id)
    else:
        form = InviteMemberForm()

    context = {
        'form': form,
        'project': project,
        'title': f'Пригласить в {project.title}'
    }
    return render(request, 'projects/form.html', context=context)  


@login_required
def task_change_status(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
    if membership is None or membership.role == ProjectMember.Role.VIEWER:
        return HttpResponseForbidden("Только владелец и исполнитель меняют роли задачи")
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in Task.Status.values:
            task.status = new_status
            task.save()
            return redirect('projects:task_detail', task_id=task.id)

    context = {
        'task': task,
    }
    return render(request, 'projects/task_detail.html', context=context)



@login_required
def task_edit(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
    if membership is None or membership.role == ProjectMember.Role.VIEWER:
        return HttpResponseForbidden("Только владелец и исполнитель меняют задачи")
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            task = form.save()
            task.save()
            return redirect('projects:task_detail', task_id=task.id)
    else:
        form = TaskForm(instance=task)

    context = {
        'task': task,
        'form': form,
        'title': 'Редактировать задачу',
    }
    return render(request, 'projects/form.html', context=context)


@login_required
def task_delete(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    membership = ProjectMember.objects.filter(project=task.project, user=request.user).first()
    if membership is None or membership.role != ProjectMember.Role.OWNER:
        return HttpResponseForbidden("Только владелец может удалять задачи")
    if request.method == 'POST':
        project_id = task.project.id
        task.delete()
        return redirect('projects:project_detail', project_id=project_id)

    return redirect('projects:task_detail', task_id=task.id)
