from django import forms

from usuarios.models import Usuario

from .models import Admin


class AdminCreateForm(forms.Form):
    usuario = forms.ModelChoiceField(
        label="Seleccionar usuario",
        queryset=Usuario.objects.none(),
    )
    nombre_completo = forms.CharField(label="Nombre completo", max_length=255)
    telefono = forms.CharField(label="Teléfono", max_length=20, required=False)
    departamento = forms.CharField(label="Departamento", max_length=100, required=False)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["usuario"].queryset = Usuario.objects.filter(activo=True, es_admin=False).order_by("username")
        self.fields["usuario"].widget.attrs.update({"class": "form-select"})
        self.fields["nombre_completo"].widget.attrs.update({"class": "form-control"})
        self.fields["telefono"].widget.attrs.update({"class": "form-control"})
        self.fields["departamento"].widget.attrs.update({"class": "form-control"})

    def clean_usuario(self):
        usuario = self.cleaned_data["usuario"]
        if Admin.objects.filter(usuario=usuario).exists():
            raise forms.ValidationError("El usuario ya tiene perfil de administrador")
        return usuario


class AdminUpdateForm(forms.ModelForm):
    class Meta:
        model = Admin
        fields = ["nombre_completo", "telefono", "departamento"]
        labels = {
            "nombre_completo": "Nombre completo",
            "telefono": "Teléfono",
            "departamento": "Departamento",
        }
        widgets = {
            "nombre_completo": forms.TextInput(attrs={"class": "form-control"}),
            "telefono": forms.TextInput(attrs={"class": "form-control"}),
            "departamento": forms.TextInput(attrs={"class": "form-control"}),
        }