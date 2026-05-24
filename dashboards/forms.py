from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class MongolSignUpForm(UserCreationForm):
    username = forms.CharField(
        label="Хэрэглэгчийн нэр", 
        help_text="150-аас цөөн тэмдэгт. Зөвхөн үсэг, тоо болон @/./+/-/_ ашиглана."
    )
    # Нууц үгийн талбаруудыг монгол болгох
    password1 = forms.CharField(
        label="Нууц үг",
        widget=forms.PasswordInput,
        help_text="Нууц үг хамгийн багадаа 8 тэмдэгт байх ёстой."
    )
    password2 = forms.CharField(
        label="Нууц үг давтах",
        widget=forms.PasswordInput,
        help_text="Өмнөх нууц үгээ ижилхэн оруулна уу."
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})