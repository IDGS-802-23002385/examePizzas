from wtforms import Form, StringField, IntegerField, DecimalField, DateField, SelectField, SelectMultipleField
from wtforms import validators

class ClienteForm(Form):
    id_cliente = IntegerField('ID Cliente')
    nombre = StringField('Nombre', [
        validators.DataRequired(message="El nombre es requerido"),
        validators.Length(min=3, max=100, message="El nombre debe tener entre 3 y 100 caracteres")
    ])
    direccion = StringField('Dirección', [
        validators.DataRequired(message="La dirección es requerida"),
        validators.Length(min=5, max=200, message="La dirección es demasiado corta o larga")
    ])
    telefono = StringField('Teléfono', [
        validators.DataRequired(message="El teléfono es requerido"),
        validators.Length(min=10, max=20, message="Ingrese un teléfono válido")
    ])

class PizzaForm(Form):
    id_pizza = IntegerField('ID Pizza')
    tamano = StringField('Tamaño', [
        validators.DataRequired(message="El tamaño es requerido (ej. Grande, Mediana)"),
        validators.Length(max=20)
    ])
    ingredientes = StringField('Ingredientes', [
        validators.DataRequired(message="Indique los ingredientes"),
        validators.Length(max=200)
    ])
    precio = DecimalField('Precio', [
        validators.DataRequired(message="El precio es requerido")
    ], places=2)

class PedidoForm(Form):
    id_cliente = IntegerField('ID del Cliente', [
        validators.DataRequired(message="Debe asignar un cliente al pedido")
    ])
    fecha = DateField('Fecha', [
        validators.DataRequired(message="La fecha es requerida")
    ], format='%Y-%m-%d')
    total = DecimalField('Total', places=2)

class DetallePedidoForm(Form):
  
    id_pizza = IntegerField('ID Pizza', [
        validators.DataRequired(message="Seleccione una pizza")
    ])
    cantidad = IntegerField('Cantidad', [
        validators.DataRequired(message="La cantidad es requerida"),
        validators.NumberRange(min=1, max=50, message="Cantidad no válida")
    ])
    subtotal = DecimalField('Subtotal', places=2)

class pedidoForm(Form):
    id_cliente = IntegerField('ID Cliente')
    nombre = StringField('Nombre', [
        validators.DataRequired(message="El nombre es requerido"),
        validators.Length(min=3, max=100, message="El nombre debe tener entre 3 y 100 caracteres")
    ])
    direccion = StringField('Dirección', [
        validators.DataRequired(message="La dirección es requerida"),
        validators.Length(min=5, max=200, message="La dirección es demasiado corta o larga")
    ])
    telefono = StringField('Teléfono', [
        validators.DataRequired(message="El teléfono es requerido"),
        validators.Length(min=10, max=20, message="Ingrese un teléfono válido")
    ])
    id_pizza = IntegerField('ID Pizza')
    tamano = SelectField('Tamaño', choices=[
        ('chica','Chica $40'),
        ('mediana','Mediana $80'),
        ('grande','Grande $120')
    ])

    ingredientes = SelectMultipleField('Ingredientes', choices=[
        ('Jamón','Jamón'),
        ('Peperoni','Peperoni'),
        ('Champiñones','Champiñones')
    ])
    fecha = DateField('Fecha', [
        validators.DataRequired(message="La fecha es requerida")
    ], format='%Y-%m-%d')
    cantidad = IntegerField('Cantidad', [
        validators.DataRequired(message="La cantidad es requerida"),
        validators.NumberRange(min=1, max=50, message="Cantidad no válida")
    ],default=1)

