from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Электронная почта",
        widget=forms.EmailInput(attrs={
            "class": "auth-input",
            "placeholder": "name@example.com",
        }),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "password1", "password2")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["username"].widget.attrs.update(
            {"class": "auth-input", "placeholder": "Имя пользователя"}
        )
        self.fields["username"].label = "Имя пользователя"
        self.fields["password1"].widget.attrs.update(
            {"class": "auth-input", "placeholder": "Пароль"}
        )
        self.fields["password1"].label = "Пароль"
        self.fields["password2"].widget.attrs.update(
            {"class": "auth-input", "placeholder": "Повторите пароль"}
        )
        self.fields["password2"].label = "Подтверждение пароля"

    def clean_email(self):
        email = self.cleaned_data["email"].lower()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("Пользователь с такой почтой уже зарегистрирован.")
        return email
