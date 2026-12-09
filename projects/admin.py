from django.contrib import admin
from .models import Project, ProjectMember, Task, Comment


@admin.register(Project)
class CustomProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'created_at')
    search_fields = ('title', 'description')


@admin.register(ProjectMember)
class CustomProjectMemberAdmin(admin.ModelAdmin):
    list_display = ('project', 'user', 'role')
    search_fields = ('user__username',)
    list_filter = ('role', 'user', 'project')
    
@admin.register(Task)
class CustomTaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'status', 'priority', 'assignee', 'due_date')
    search_fields = ('title', 'description')
    list_filter = ('status', 'priority', 'project')


@admin.register(Comment)
class CustomCommentAdmin(admin.ModelAdmin):
    list_display = ('task', 'author')
    search_fields = ('task__title', 'text')
