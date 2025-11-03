from django import forms
from crispy_forms.layout import Layout, Row, Column, Submit, Reset, ButtonHolder, Field, HTML
from .models import Cliente

# Reuse the base form helper from productos to keep consistent styling
from productos.crispy import BaseFormHelper


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = ['nombre', 'apellido', 'numero_documento', 'email', 'telefono', 'direccion']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = BaseFormHelper()

        self.helper.layout = Layout(
            Row(
                Column('nombre', css_class='form-group col-md-6 mb-0'),
                Column('apellido', css_class='form-group col-md-6 mb-0'),
            ),
            Field('numero_documento'),
            Row(
                Column('email', css_class='form-group col-md-6 mb-0'),
                Column('telefono', css_class='form-group col-md-6 mb-0'),
            ),
            Field('direccion'),
            ButtonHolder(
                Submit('submit', 'Guardar', css_class='btn btn-success'),
                Reset('reset', 'Limpiar', css_class='btn btn-outline-secondary'),
                HTML('<a href="{%% url "clientes:cliente_list" %%}" class="btn btn-secondary">Cancelar</a>')
            )
        )