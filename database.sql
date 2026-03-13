CREATE DATABASE IF NOT EXISTS votaciones_db
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_spanish_ci;

USE votaciones_app_db;


CREATE TABLE IF NOT EXISTS ciudadanos (
    id        INT AUTO_INCREMENT PRIMARY KEY,
    documento VARCHAR(15)  UNIQUE NOT NULL,
    nombre    VARCHAR(100) NOT NULL,
    ciudad    VARCHAR(100),
    telefono  VARCHAR(20)
);

CREATE TABLE IF NOT EXISTS puestos_votacion (
    id             INT AUTO_INCREMENT PRIMARY KEY,
    documento      VARCHAR(15),
    lugar_votacion VARCHAR(150),
    direccion      VARCHAR(150),
    mesa           VARCHAR(10),
    zona           VARCHAR(50),
    FOREIGN KEY (documento) REFERENCES ciudadanos(documento)
);

INSERT INTO ciudadanos (documento, nombre, ciudad, telefono) VALUES
('1032456789', 'Ana María Torres',    'Bogotá',    '3101234567'),
('1045678901', 'Carlos Andrés López', 'Medellín',  '3209876543'),
('1023456780', 'Laura Sofía Ruiz',    'Cali',      '3154567890'),
('1098765432', 'Juan Pablo Gómez',    'Bogotá',    '3167891234'),
('1011223344', 'María Fernanda Díaz', 'Barranquilla','3185556677');

INSERT INTO puestos_votacion (documento, lugar_votacion, direccion, mesa, zona) VALUES
('1032456789', 'Institución Educativa San Martín',      'Cra 12 # 45 - 67',     'Mesa 14', 'Zona 3'),
('1045678901', 'Colegio Nacional Antioquia',            'Cl 50 # 30 - 20',      'Mesa 7',  'Zona 1'),
('1023456780', 'Universidad del Valle – Sede Cali',     'Av 6N # 36N - 00',     'Mesa 21', 'Zona 5'),
('1098765432', 'Institución Educativa Simón Bolívar',   'Transv 15 # 80 - 10',  'Mesa 3',  'Zona 2'),
('1011223344', 'Colegio Distrital Karl C. Parrish',     'Cl 79B # 52B - 37',    'Mesa 18', 'Zona 4');
