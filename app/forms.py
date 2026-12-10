"""Formularios Django de la interfaz web de rescEU-Kit."""

from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User


class Calculadora72hForm(forms.Form):
    """Formulario accesible para calcular necesidades de 72 horas (RF-01)."""

    adultos = forms.IntegerField(
        label="Número de adultos",
        min_value=0,
        initial=2,
        widget=forms.NumberInput(
            attrs={"class": "form-control", "min": "0", "max": "50"}
        ),
    )
    ninos = forms.IntegerField(
        label="Número de niños",
        min_value=0,
        initial=1,
        widget=forms.NumberInput(
            attrs={"class": "form-control", "min": "0", "max": "50"}
        ),
    )
    mayores = forms.IntegerField(
        label="Número de personas mayores",
        min_value=0,
        initial=1,
        widget=forms.NumberInput(
            attrs={"class": "form-control", "min": "0", "max": "50"}
        ),
    )

    def clean(self) -> dict:
        """Valida que haya al menos una persona en el hogar."""
        cleaned_data = super().clean()
        adultos = cleaned_data.get("adultos")
        ninos = cleaned_data.get("ninos")
        mayores = cleaned_data.get("mayores")

        if adultos is not None and ninos is not None and mayores is not None:
            if adultos + ninos + mayores < 1:
                raise forms.ValidationError(
                    "Introduce al menos una persona en el hogar para calcular."
                )
        return cleaned_data


class CheckoutSimuladoForm(forms.Form):
    """Formulario de finalización de pedido simulado con protección RGPD (RF-03, RNF-04)."""

    nombre = forms.CharField(
        label="Nombre o alias para la ficha familiar",
        max_length=100,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. Familia García",
                "autocomplete": "name",
            }
        ),
    )
    telefono = forms.CharField(
        label="Teléfono de contacto (opcional)",
        max_length=25,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. 600 000 000 (se almacena cifrado)",
                "autocomplete": "tel",
            }
        ),
    )
    direccion = forms.CharField(
        label="Dirección de referencia (opcional)",
        max_length=200,
        required=False,
        widget=forms.TextInput(
            attrs={
                "class": "form-control",
                "placeholder": "Ej. Calle Mayor 12 (se almacena cifrada)",
                "autocomplete": "street-address",
            }
        ),
    )
    codigo_postal = forms.CharField(
        label="Código postal orientativo (opcional)",
        max_length=12,
        required=False,
        widget=forms.TextInput(
            attrs={"class": "form-control", "placeholder": "Ej. 28001"}
        ),
    )
    confirmar_simulacion = forms.BooleanField(
        label=(
            "Confirmo que esta operación es una simulación formativa sin pago, "
            "envío ni compra real."
        ),
        required=True,
    )


class RegistroUsuarioForm(UserCreationForm):
    """Formulario sencillo de registro utilizando autenticación oficial Django."""

    email = forms.EmailField(
        label="Correo electrónico (opcional)",
        required=False,
        widget=forms.EmailInput(attrs={"class": "form-control"}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email")
