from django import forms
from django.contrib.auth import password_validation
from django.contrib.auth.hashers import make_password
from tenants.models import User


class UserAdminForm(forms.ModelForm):
    class Meta:
        Model = User
        fields = "__all__"

    def clean_password(self):
        password = self.cleaned_data.get("password")
        
        try:
            password_validation.validate_password(password, self.instance)
        except forms.ValidationError as e:
            raise forms.ValidationError(e.messages)
        
        # Hash the password only if it isn't hashed yet
        if password and not password.startswith("pbkdf2_"):
            return make_password(password)

        return password