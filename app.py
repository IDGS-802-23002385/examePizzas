from datetime import date
import re

from wtforms import form
from flask import Flask, render_template
from flask import request
from flask import flash
from flask import redirect, url_for, flash, session
from flask_wtf.csrf import CSRFProtect
from config import DevelopmentConfig
from flask import g
from flask_migrate import Migrate
from models import Cliente, DetallePedido, Pedido, Pizza, db
import forms

app = Flask(__name__)
app.config.from_object(DevelopmentConfig)
db.init_app(app)
app.config['SECRET_KEY'] = 'clave_secreta'
csrf=CSRFProtect()
migrate=Migrate(app,db)

@app.route("/", methods=['GET','POST'])
@app.route("/exampizzas")
def index():
	#tem=Alumnos.query('select * from alumnos')
	return render_template("index.html")


@app.route("/pedido", methods=["GET", "POST"])
def pedido():
    form = forms.pedidoForm(request.form)
    if "detalle" not in session:
        session["detalle"] = []
    if "Cliente" in session:
          form.nombre.data = session["Cliente"]["nombre"]
          form.direccion.data = session["Cliente"]["direccion"]
          form.telefono.data = session["Cliente"]["telefono"]
          form.fecha.data = date.fromisoformat(session["fecha"])
    if request.method == "POST":
        accion = request.form.get("accion")
        if accion == "agregar" and form.validate():
            precio=0
            tamano=form.tamano.data
            if tamano=="chica":
                   precio=40    
            elif tamano=="mediana":
                  precio=80
            elif tamano=="grande":
                  precio=120
            cantidad = int(form.cantidad.data)
            ing_lista=form.ingredientes.data
            ingredientes = ", ".join(ing_lista)
            precio_total=(precio+(len(ing_lista)*10))
            ultima_pizza = Pizza.query.order_by(Pizza.id_pizza.desc()).first()
            nuevo_id=0
            if ultima_pizza:
                  nuevo_id = ultima_pizza.id_pizza + 1
            nueva_pizza = {
                "id_pizza": nuevo_id,
                "tamano": tamano,
                "ingredientes": ingredientes,
                "precio": precio_total,
                "cantidad": cantidad,
                "subtotal": precio_total * cantidad
            }
            lista = session["detalle"]
            lista.append(nueva_pizza)
            session["detalle"] = lista
            if "Cliente" not in session:
                  session["Cliente"] = {
					"nombre": form.nombre.data,
					"direccion": form.direccion.data,
					"telefono": form.telefono.data
				}
            if "fecha" not in session:
                  session["fecha"] = form.fecha.data.strftime('%Y-%m-%d')      
            session.modified = True
            flash("Pizza agregada correctamente", "success")
            return redirect(url_for("pedido"))

        elif accion == "terminar":

            detalle = session.get("detalle", [])
            if len(detalle) == 0:
                flash("Debes agregar al menos una pizza", "danger")
                return redirect(url_for("pedido"))
            total = float(sum(p["subtotal"] for p in detalle))
            nombre = form.nombre.data
            direccion = form.direccion.data
            telefono = form.telefono.data

            cliente = Cliente.query.filter_by(
                nombre=nombre,
                telefono=telefono
            ).first()

            if not cliente:

                cliente = Cliente(
                    nombre=nombre,
                    direccion=direccion,
                    telefono=telefono
                )

                db.session.add(cliente)
                db.session.commit()

            pedido = Pedido(
                id_cliente=cliente.id_cliente,
                fecha=form.fecha.data,
                total=total
            )

            db.session.add(pedido)
            db.session.commit()
            for p in detalle:
                        pizza = Pizza.query.filter_by(
						tamano=p["tamano"],
						ingredientes=p["ingredientes"],
						precio=p["precio"]
						).first()
                        if not pizza:
                               pizza = Pizza(
								tamano=p["tamano"],
								ingredientes=p["ingredientes"],
								precio=p["precio"]
							)
                               db.session.add(pizza)
                               db.session.commit()
                        detalle_db = DetallePedido(
							id_pedido=pedido.id_pedido,
							id_pizza=pizza.id_pizza,
							cantidad=p["cantidad"],
							subtotal=p["subtotal"]
						)
                        db.session.add(detalle_db)
            db.session.commit()
            flash(f"Pedido registrado. Total a pagar: ${total}", "success")

            session.pop("detalle", None)
            session.pop("Cliente",None)
            session.pop("fecha",None)
            return redirect(url_for("pedido"))
    return render_template("pedido.html",form=form,detalle=session.get("detalle", [])    )

@app.route("/quitar/<int:id>")
def quitar(id):
    lista = session.get("detalle", [])
    if 0 <= id < len(lista):
        lista.pop(id)
    session["detalle"] = lista
    flash("Pizza eliminada del pedido", "warning")
    return redirect(url_for("pedido"))

@app.route("/ventas", methods=['GET','POST'])
def ventas():
      form=forms.pedidoForm(request.form)
      pedidos = Pedido.query.all()
      mes=request.args.get("mes")
      dia=request.args.get("dia")
      dias={
            "Lunes":0,
            "Martes":1,
            "Miercoles":2,
            "Jueves":3,
            "Viernes":4,
            "Sabado":5,
            "Domingo":6
            }
      meses={
            "Enero":1,
            "Febrero":2,
            "Marzo":3,
            "Abril":4,
            "Mayo":5,
            "Junio":6,
            "Julio":7,
            "Agosto":8,
            "Septiembre":9,
            "Octubre":10,
            "Noviembre":11,
            "Diciembre":12
        }
      if mes and mes!="any":
            filtered_pedidos = []
            for p in pedidos:
                  if p.fecha.month == meses.get(mes):
                        filtered_pedidos.append(p)
            pedidos = filtered_pedidos
      if dia and dia!="any":
            filtered_pedidos = []
            for p in pedidos:
                  if p.fecha.weekday() == dias.get(dia):
                        filtered_pedidos.append(p)
            pedidos = filtered_pedidos
      return render_template("ventas.html", pedidos=pedidos, form=form)
@app.route("/detalle")
def detalle():
      id=request.args.get("id")
      pedido = Pedido.query.get_or_404(id)
      detalles = DetallePedido.query.filter_by(id_pedido=id).all()
      return render_template("detalle.html", pedido=pedido, detalles=detalles)

if __name__ == '__main__':
	csrf.init_app(app)
	with app.app_context():
		db.create_all()
	app.run()