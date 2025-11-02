-- ============================================
-- Sistema de Gestión de Venta de Pasajes
-- Empresa: Copacabana
-- Base de Datos: PostgreSQL 18.0.2
-- ============================================

-- Eliminar tablas si existen (en orden inverso por dependencias)
DROP TABLE IF EXISTS ventas CASCADE;
DROP TABLE IF EXISTS viaje_choferes CASCADE;
DROP TABLE IF EXISTS viajes CASCADE;
DROP TABLE IF EXISTS asientos CASCADE;
DROP TABLE IF EXISTS rutas CASCADE;
DROP TABLE IF EXISTS vehiculos CASCADE;
DROP TABLE IF EXISTS choferes CASCADE;
DROP TABLE IF EXISTS clientes CASCADE;
DROP TABLE IF EXISTS usuarios CASCADE;

-- ============================================
-- TABLA: usuarios
-- ============================================
CREATE TABLE usuarios (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    correo VARCHAR(100) UNIQUE NOT NULL,
    contraseña VARCHAR(255) NOT NULL,
    rol VARCHAR(20) NOT NULL CHECK (rol IN ('Administrador', 'Vendedor')),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para usuarios
CREATE INDEX idx_usuarios_correo ON usuarios(correo);
CREATE INDEX idx_usuarios_rol ON usuarios(rol);

-- ============================================
-- TABLA: clientes
-- ============================================
CREATE TABLE clientes (
    id SERIAL PRIMARY KEY,
    nombres VARCHAR(100) NOT NULL,
    apellidos VARCHAR(100) NOT NULL,
    tipo_documento VARCHAR(10) NOT NULL CHECK (tipo_documento IN ('CI', 'NIT')),
    numero_documento VARCHAR(20) UNIQUE NOT NULL,
    telefono VARCHAR(20),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para clientes
CREATE INDEX idx_clientes_documento ON clientes(numero_documento);
CREATE INDEX idx_clientes_nombre ON clientes(nombres, apellidos);

-- ============================================
-- TABLA: choferes
-- ============================================
CREATE TABLE choferes (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    ci VARCHAR(20) UNIQUE NOT NULL,
    telefono VARCHAR(20),
    licencia_conducir VARCHAR(50) NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para choferes
CREATE INDEX idx_choferes_ci ON choferes(ci);

-- ============================================
-- TABLA: vehiculos
-- ============================================
CREATE TABLE vehiculos (
    id SERIAL PRIMARY KEY,
    placa VARCHAR(20) UNIQUE NOT NULL,
    capacidad INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('Normal', 'Semicama', 'Cama', 'Suite')),
    estado VARCHAR(20) NOT NULL CHECK (estado IN ('Activo', 'Mantenimiento', 'Inactivo')),
    marca VARCHAR(50) NOT NULL,
    modelo VARCHAR(50) NOT NULL,
    año INTEGER NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para vehiculos
CREATE INDEX idx_vehiculos_placa ON vehiculos(placa);
CREATE INDEX idx_vehiculos_tipo ON vehiculos(tipo);
CREATE INDEX idx_vehiculos_estado ON vehiculos(estado);

-- ============================================
-- TABLA: rutas
-- ============================================
CREATE TABLE rutas (
    id SERIAL PRIMARY KEY,
    descripcion VARCHAR(200) NOT NULL,
    origen VARCHAR(100) NOT NULL,
    destino VARCHAR(100) NOT NULL,
    tipo_bus VARCHAR(20) NOT NULL CHECK (tipo_bus IN ('Normal', 'Semicama', 'Cama', 'Suite')),
    precio_base DECIMAL(10, 2) NOT NULL,
    duracion_estimada_horas DECIMAL(4, 2) NOT NULL,
    estado VARCHAR(20) NOT NULL CHECK (estado IN ('Activa', 'Inactiva')),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para rutas
CREATE INDEX idx_rutas_origen_destino ON rutas(origen, destino);
CREATE INDEX idx_rutas_estado ON rutas(estado);

-- ============================================
-- TABLA: asientos
-- ============================================
CREATE TABLE asientos (
    id SERIAL PRIMARY KEY,
    id_vehiculo INTEGER NOT NULL REFERENCES vehiculos(id) ON DELETE CASCADE,
    nro_asiento INTEGER NOT NULL,
    tipo VARCHAR(20) NOT NULL CHECK (tipo IN ('Ventana', 'Pasillo')),
    piso INTEGER NOT NULL CHECK (piso IN (1, 2)),
    fila INTEGER NOT NULL,
    columna INTEGER NOT NULL,
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (id_vehiculo, nro_asiento)
);

-- Índices para asientos
CREATE INDEX idx_asientos_vehiculo ON asientos(id_vehiculo);

-- ============================================
-- TABLA: viajes
-- ============================================
CREATE TABLE viajes (
    id SERIAL PRIMARY KEY,
    id_ruta INTEGER NOT NULL REFERENCES rutas(id) ON DELETE RESTRICT,
    id_vehiculo INTEGER NOT NULL REFERENCES vehiculos(id) ON DELETE RESTRICT,
    fecha_salida DATE NOT NULL,
    hora_salida TIME NOT NULL,
    precio DECIMAL(10, 2) NOT NULL,
    estado VARCHAR(20) NOT NULL CHECK (estado IN ('Programado', 'En Curso', 'Finalizado', 'Cancelado')),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    actualizado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para viajes
CREATE INDEX idx_viajes_fecha ON viajes(fecha_salida);
CREATE INDEX idx_viajes_ruta ON viajes(id_ruta);
CREATE INDEX idx_viajes_estado ON viajes(estado);

-- ============================================
-- TABLA: viaje_choferes (Relación Muchos a Muchos)
-- ============================================
CREATE TABLE viaje_choferes (
    id SERIAL PRIMARY KEY,
    id_viaje INTEGER NOT NULL REFERENCES viajes(id) ON DELETE CASCADE,
    id_chofer INTEGER NOT NULL REFERENCES choferes(id) ON DELETE RESTRICT,
    rol VARCHAR(20) NOT NULL CHECK (rol IN ('Principal', 'Acompañante')),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (id_viaje, id_chofer)
);

-- Índices para viaje_choferes
CREATE INDEX idx_viaje_choferes_viaje ON viaje_choferes(id_viaje);
CREATE INDEX idx_viaje_choferes_chofer ON viaje_choferes(id_chofer);

-- ============================================
-- TABLA: ventas (Pasajes)
-- ============================================
CREATE TABLE ventas (
    id SERIAL PRIMARY KEY,
    numero_boleto VARCHAR(50) UNIQUE NOT NULL,
    id_viaje INTEGER NOT NULL REFERENCES viajes(id) ON DELETE RESTRICT,
    id_cliente INTEGER NOT NULL REFERENCES clientes(id) ON DELETE RESTRICT,
    id_asiento INTEGER NOT NULL REFERENCES asientos(id) ON DELETE RESTRICT,
    precio_venta DECIMAL(10, 2) NOT NULL,
    fecha_venta DATE NOT NULL,
    hora_venta TIME NOT NULL,
    id_vendedor INTEGER NOT NULL REFERENCES usuarios(id) ON DELETE RESTRICT,
    estado VARCHAR(20) NOT NULL CHECK (estado IN ('Vendido', 'Reservado', 'Cancelado')),
    metodo_pago VARCHAR(20) NOT NULL CHECK (metodo_pago IN ('Efectivo', 'Tarjeta', 'Transferencia', 'QR')),
    observaciones TEXT,
    fecha_cancelacion DATE,
    cancelado_por INTEGER REFERENCES usuarios(id),
    creado_en TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Índices para ventas
CREATE INDEX idx_ventas_boleto ON ventas(numero_boleto);
CREATE INDEX idx_ventas_viaje ON ventas(id_viaje);
CREATE INDEX idx_ventas_cliente ON ventas(id_cliente);
CREATE INDEX idx_ventas_vendedor ON ventas(id_vendedor);
CREATE INDEX idx_ventas_fecha ON ventas(fecha_venta);
CREATE INDEX idx_ventas_estado ON ventas(estado);

-- ============================================
-- Comentarios en las tablas
-- ============================================
COMMENT ON TABLE usuarios IS 'Usuarios del sistema (Administradores y Vendedores)';
COMMENT ON TABLE clientes IS 'Clientes/Pasajeros que compran pasajes';
COMMENT ON TABLE choferes IS 'Choferes que conducen los vehículos';
COMMENT ON TABLE vehiculos IS 'Vehículos de la empresa';
COMMENT ON TABLE rutas IS 'Rutas interdepartamentales disponibles';
COMMENT ON TABLE asientos IS 'Configuración de asientos por vehículo';
COMMENT ON TABLE viajes IS 'Instancias de viajes programados';
COMMENT ON TABLE viaje_choferes IS 'Asignación de choferes a viajes';
COMMENT ON TABLE ventas IS 'Ventas de pasajes realizadas';

COMMIT;
