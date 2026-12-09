from django import forms

from projects.models import Project, Task, Comment


class ProjectForm(forms.ModelForm):


    class Meta:
        model = Project
        fields = ('title', 'description')

        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
                field.widget.attrs['class'] = 'form-control'


class TaskForm(forms.ModelForm):


    class Meta:
        model = Task
        fields = ('title', 'description', 'status', 'priority', 'assignee', 'due_date')
        widgets = {'due_date': forms.DateInput(attrs={'type': 'date'})}


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
                field.widget.attrs['class'] = 'form-control'
