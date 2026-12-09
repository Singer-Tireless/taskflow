from django.shortcuts import render
from projects.models import Project


def project_list(request):
    projects = Project.objects.all()
    context = {'projects': projects}
    return render(request, "projects/project_list.html", context=context)
