from django import forms
from .models import CustomUser

class UserForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, min_length=8)
    password2 = forms.CharField(widget=forms.PasswordInput, min_length=8)
    class Meta:
        model = CustomUser
        fields = ['username', 'email','first_name','last_name', 'password', 'password2']


    def validate(self, data):
        if data['password'] != data['password2']:
            raise forms.ValidationError('Passwords do not match')
        return data
    def save(self, validated_data):
        validated_data.pop('password2')
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password'],
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
        )
        return user