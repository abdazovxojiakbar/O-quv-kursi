from django import forms

from education.edu_models import Group


class GroupForm(forms.ModelForm):
    class Meta:
        model = Group
        fields = [
            'name',
            'course',
            'teacher',
            'students',
            'start_date',
            'end_date',
        ]