import os
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)
app.secret_key = 'votaciones_sena_adso_2025'



def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        documento  = request.form.get('documento', '').strip()
        nombre     = request.form.get('nombre', '').strip()
        ciudad     = request.form.get('ciudad', '').strip()
        telefono   = request.form.get('telefono', '').strip()

        if not documento or not nombre:
            flash('El documento y el nombre son obligatorios.', 'error')
            return redirect(url_for('registro'))

        try:
            conn = get_connection()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO ciudadanos (documento, nombre, ciudad, telefono) VALUES (%s, %s, %s, %s)",
                (documento, nombre, ciudad, telefono)
            )
            conn.commit()
            cursor.close()
            conn.close()
            flash(f'Ciudadano {nombre} registrado exitosamente.', 'success')
            return redirect(url_for('index'))
        except mysql.connector.IntegrityError:
            flash('El número de documento ya está registrado.', 'error')
        except Exception as e:
            flash(f'Error al registrar: {str(e)}', 'error')

    return render_template('registro.html')

@app.route('/consulta', methods=['GET', 'POST'])
def consulta():
    if request.method == 'POST':
        documento = request.form.get('documento', '').strip()
        if not documento:
            flash('Ingrese un número de documento.', 'error')
            return redirect(url_for('consulta'))
        return redirect(url_for('resultado', documento=documento))
    return render_template('consulta.html')

@app.route('/resultado/<documento>')
def resultado(documento):
    ciudadano = None
    puesto    = None
    try:
        conn   = get_connection()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM ciudadanos WHERE documento = %s", (documento,))
        ciudadano = cursor.fetchone()

        if ciudadano:
            cursor.execute("SELECT * FROM puestos_votacion WHERE documento = %s", (documento,))
            puesto = cursor.fetchone()



        cursor.close()
        conn.close()
    except Exception as e:
        flash(f'Error en la consulta: {str(e)}', 'error')

    return render_template('resultado.html', ciudadano=ciudadano, puesto=puesto, documento=documento)

@app.route('/listar')
def listar():
    ciudadanos = []
    try:
        conn   = get_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM ciudadanos ORDER BY nombre")
        ciudadanos = cursor.fetchall()
        cursor.close()
        conn.close()
    except Exception as e:
        flash(f'Error al obtener ciudadanos: {str(e)}', 'error')
    return render_template('listar.html', ciudadanos=ciudadanos)

@app.route('/puesto-manual', methods=['GET', 'POST'])
def puesto_manual():
    if request.method == 'POST':
        documento      = request.form.get('documento', '').strip()
        lugar_votacion = request.form.get('lugar_votacion', '').strip()
        direccion      = request.form.get('direccion', '').strip()
        mesa           = request.form.get('mesa', '').strip()
        zona           = request.form.get('zona', '').strip()

        if not documento or not lugar_votacion or not direccion or not mesa or not zona:
            flash('Todos los campos son obligatorios.', 'error')
            return redirect(url_for('puesto_manual'))

        try:
            conn = get_connection()
            cursor = conn.cursor(dictionary=True)

            cursor.execute("SELECT documento FROM ciudadanos WHERE documento = %s", (documento,))
            if not cursor.fetchone():
                flash('El documento no está registrado en el sistema.', 'error')
                cursor.close()
                conn.close()
                return redirect(url_for('puesto_manual'))

            cursor.execute("SELECT id FROM puestos_votacion WHERE documento = %s", (documento,))
            existente = cursor.fetchone()

            if existente:
                cursor.execute(
                    "UPDATE puestos_votacion SET lugar_votacion=%s, direccion=%s, mesa=%s, zona=%s WHERE documento=%s",
                    (lugar_votacion, direccion, mesa, zona, documento)
                )
            else:
                cursor.execute(
                    "INSERT INTO puestos_votacion (documento, lugar_votacion, direccion, mesa, zona) VALUES (%s, %s, %s, %s, %s)",
                    (documento, lugar_votacion, direccion, mesa, zona)
                )

            conn.commit()
            cursor.close()
            conn.close()
            flash('Puesto de votación guardado exitosamente.', 'success')
            return redirect(url_for('resultado', documento=documento))
        except Exception as e:
            flash(f'Error al guardar: {str(e)}', 'error')

    return render_template('puesto_manual.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT",5000)))
