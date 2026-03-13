# VotaFácil – Sistema de Consulta de Puestos de Votación
**SENA – Análisis y Desarrollo de Software (ADSO) | 2025**

---

## 📁 Estructura del Proyecto
```
votaciones_app/
├── app.py
├── config.py
├── database.sql
├── requirements.txt
├── /templates
│   ├── base.html
│   ├── index.html
│   ├── registro.html
│   ├── consulta.html
│   ├── resultado.html
│   └── listar.html
└── /static
    ├── /css
    │   └── styles.css
    ├── /js
    │   └── script.js
    └── /img
        ├── registraduria_logo.jpg
        └── votacion_banner.jpg
```

---

## 🚀 Pasos para ejecutar

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Configurar la base de datos
- Abre MySQL Workbench, phpMyAdmin o tu cliente favorito.
- Ejecuta el archivo `database.sql` completo.
- Edita `config.py` con tu usuario y contraseña de MySQL.

### 3. Ejecutar la aplicación
```bash
python app.py
```

### 4. Abrir en el navegador
```
http://127.0.0.1:5000
```

---

## 🔑 Documentos de prueba
| Documento   | Ciudadano               |
|-------------|-------------------------|
| 1032456789  | Ana María Torres        |
| 1045678901  | Carlos Andrés López     |
| 1023456780  | Laura Sofía Ruiz        |
| 1098765432  | Juan Pablo Gómez        |
| 1011223344  | María Fernanda Díaz     |
