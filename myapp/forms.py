from django import forms

# This form defines the field for adding a new task
class NewTaskForm(forms.Form):
    task = forms.CharField(
        label='New Task',
        max_length=200,
        widget=forms.TextInput(attrs={'placeholder': 'Enter a task...'})
    )