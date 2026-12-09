from django import forms

from projects.models import Project, Task, Comment, ProjectMember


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


class InviteMemberForm(forms.Form):
     username = forms.CharField(max_length=150, label="Логин пользователя")
     role = forms.ChoiceField(choices=ProjectMember.Role.choices, label="Роль")


     def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('text',)
        widgets = {'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Напишите комментарий...'})}


    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'