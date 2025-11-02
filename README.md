# Sistema de Gestión de Venta de Pasajes - Copacabana

Sistema completo de gestión de venta de pasajes interdepartamentales desarrollado con Python, PyQt6 y PostgreSQL.

## Características

- Autenticación de usuarios con roles (Administrador/Vendedor)
- Gestión completa de usuarios (CRUD)
- Interfaz gráfica moderna con PyQt6
- Base de datos PostgreSQL
- Arquitectura MVC

## Requisitos Previos

- Python 3.8 o superior
- PostgreSQL 18.0.2 o superior
- pip (gestor de paquetes de Python)

## Instalación

### 1. Clonar el repositorio o descargar el proyecto

### 2. Crear entorno virtual

```bash
python -m venv venv
```

### 3. Activar entorno virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Linux/Mac:**
```bash
source venv/bin/activate
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Configurar base de datos

1. Asegúrese de que PostgreSQL esté ejecutándose
2. Cree la base de datos:

```sql
CREATE DATABASE copacabana;
```

3. Ejecute el script de creación de tablas:

```bash
psql -U postgres -d copacabana -f sql/create_tables.sql
```

O desde pgAdmin, ejecute el contenido del archivo `sql/create_tables.sql`

### 6. Configurar variables de entorno

El archivo `.env` ya está creado con la configuración por defecto:

```
DB_NAME=copacabana
DB_USER=postgres
DB_PASSWORD=12345678
DB_HOST=localhost
DB_PORT=5432
```

Modifique estos valores según su configuración de PostgreSQL.

### 7. Poblar datos iniciales

**Usuarios y clientes básicos:**
```bash
python seeds/seed_data.py
```

**Más clientes (30 clientes adicionales):**
```bash
python seeds/seed_clientes.py
```

**Planificación (choferes, vehículos, rutas, asientos):**
```bash
python seeds/seed_planificacion.py
```

**Viajes de ejemplo (próximos 30 días):**
```bash
python seeds/seed_viajes.py
```

**Usuarios iniciales creados:**

**Administrador:**
- Correo: admin@copacabana.bo
- Contraseña: admin123

**Vendedores:**
- Correo: vendedor1@copacabana.bo
- Contraseña: vendedor123

- Correo: vendedor2@copacabana.bo
- Contraseña: vendedor123

## Ejecución

```bash
python main.py
```

## Estructura del Proyecto

```
ProyectoFinal/
├── config/
│   ├── __init__.py
│   └── database.py              # Pool de conexiones PostgreSQL
├── models/                       # 10 modelos
│   ├── __init__.py
│   ├── usuario.py
│   ├── cliente.py
│   ├── chofer.py
│   ├── vehiculo.py
│   ├── ruta.py
│   ├── asiento.py
│   ├── viaje.py                 # ✅ EPIC 4
│   ├── viaje_chofer.py          # ✅ EPIC 4
│   └── venta.py                 # ✅ EPIC 4
├── controllers/                  # 10 controladores
│   ├── __init__.py
│   ├── usuario_controller.py
│   ├── cliente_controller.py
│   ├── chofer_controller.py
│   ├── vehiculo_controller.py
│   ├── ruta_controller.py
│   ├── asiento_controller.py
│   ├── viaje_controller.py      # ✅ EPIC 4
│   ├── venta_controller.py      # ✅ EPIC 4
│   └── reporte_controller.py    # ✅ EPIC 5
├── views/                        # 15 vistas
│   ├── __init__.py
│   ├── login_view.py
│   ├── main_window.py
│   ├── usuario_view.py
│   ├── cliente_view.py
│   ├── chofer_view.py
│   ├── vehiculo_view.py
│   ├── ruta_view.py
│   ├── asiento_view.py
│   ├── viaje_view.py            # ✅ EPIC 4
│   ├── venta_view.py            # ✅ EPIC 4
│   ├── cancelacion_view.py      # ✅ EPIC 4
│   ├── dashboard_view.py        # ✅ EPIC 5
│   ├── reporte_ventas_view.py   # ✅ EPIC 5
│   └── reporte_vendedores_view.py # ✅ EPIC 5
├── utils/
│   ├── __init__.py
│   ├── validaciones.py          # Validaciones bolivianas
│   ├── pdf_generator.py         # ✅ EPIC 4 - Generador de PDFs
│   └── excel_exporter.py        # ✅ EPIC 5 - Exportador a Excel
├── seeds/
│   ├── seed_data.py             # Usuarios + clientes básicos
│   ├── seed_clientes.py         # 30 clientes
│   ├── seed_planificacion.py    # Choferes, vehículos, rutas, asientos
│   └── seed_viajes.py           # ✅ EPIC 4 - Viajes próximos 30 días
├── sql/
│   └── create_tables.sql        # Todas las 9 tablas
├── diagramas/                    # ✅ Diagramas UML (10 diagramas)
│   ├── 01_casos_de_uso.puml
│   ├── 02_diagrama_objetos.puml
│   ├── 03_secuencia_login.puml
│   ├── 04_secuencia_vender_pasaje.puml
│   ├── 05_secuencia_programar_viaje.puml
│   ├── 06_secuencia_generar_reporte.puml
│   ├── 07_secuencia_dashboard.puml
│   ├── 08_secuencia_cancelar_venta.puml
│   ├── 09_diagrama_clases_persistentes.puml  # Base de Datos
│   ├── 10_diagrama_modelo_dominio.puml       # Arquitectura Python
│   └── README_DIAGRAMAS.md      # Guía de visualización
├── main.py                       # Punto de entrada
├── requirements.txt              # Dependencias
└── README.md                     # Este archivo
```

**Total: 47 archivos Python + 10 Diagramas UML + Documentación**

## Funcionalidades Implementadas

### ✅ EPIC 1: Módulo de Usuarios y Autenticación

- Sistema de autenticación con bcrypt
- Gestión de usuarios (CRUD)
- Control de acceso basado en roles
- Ventana de login
- Ventana principal con menú adaptado por rol

### ✅ EPIC 2: Módulo de Gestión de Clientes

- CRUD completo de clientes
- Búsqueda multi-criterio (nombre, documento, teléfono)
- Validaciones bolivianas (CI, NIT, teléfonos)
- Estadísticas de clientes
- Permisos diferenciados por rol (Vendedor: solo registrar, Admin: todas las acciones)
- Seed de 30 clientes con datos bolivianos

### ✅ EPIC 3: Módulo de Planificación de Viajes (100% COMPLETADO)

**Choferes:**
- ✅ CRUD completo de choferes
- ✅ Validación de CI y licencia de conducir
- ✅ Historial de viajes por chofer
- ✅ Verificación de disponibilidad

**Vehículos:**
- ✅ CRUD completo de vehículos
- ✅ Tipos: Normal, Semicama, Cama, Suite
- ✅ Estados: Activo, Mantenimiento, Inactivo
- ✅ Validación de placas bolivianas (1234-ABC)
- ✅ Configuración de asientos por vehículo

**Rutas:**
- ✅ CRUD completo de rutas interdepartamentales
- ✅ Configuración de origen, destino, tipo de bus
- ✅ Precio base y duración estimada
- ✅ Estados: Activa/Inactiva
- ✅ 12 rutas principales desde Oruro

**Asientos:**
- ✅ Generación automática de asientos según capacidad
- ✅ Configuración de tipo (Ventana/Pasillo)
- ✅ Soporte para pisos (buses de 1 o 2 pisos)
- ✅ Distribución en filas y columnas

**Seeds:**
- ✅ 10 choferes con licencias profesionales
- ✅ 10 vehículos de diferentes tipos y marcas
- ✅ 12 rutas desde Oruro a principales ciudades
- ✅ Asientos configurados para todos los vehículos

### ✅ EPIC 4: Módulo de Ventas (100% COMPLETADO)

**Modelos:**
- ✅ Modelo Viaje (programación de viajes)
- ✅ Modelo ViajeChofer (asignación de choferes)
- ✅ Modelo Venta (venta de pasajes)

**Controladores:**
- ✅ ViajeController (lógica de programación de viajes)
- ✅ VentaController (lógica de ventas y cancelaciones)

**Vistas:**
- ✅ ViajeView - Programación y gestión de viajes (Admin)
- ✅ VentaView - Venta de pasajes con mapa visual de asientos (Vendedor)
- ✅ CancelacionView - Búsqueda y cancelación de ventas

**Funcionalidades:**
- ✅ **Selección múltiple de asientos** - Venta de múltiples pasajes a un mismo cliente
- ✅ **Mapa visual mejorado** con iconos, etiquetas de filas y pasillo
- ✅ **Generador de comprobante PDF consolidado** - UN SOLO PDF con todos los asientos
- ✅ Comprobante incluye: lista de asientos, precio unitario, precio total, QR code
- ✅ Obtención de asientos disponibles por viaje
- ✅ Sistema de generación de número de boleto único (COP-YYYYMMDD-NNNNNN)
- ✅ Validación de disponibilidad de vehículos y choferes
- ✅ Mapa visual interactivo de asientos por piso/fila/columna
- ✅ Indicador visual de chofer y distribución del bus
- ✅ Cálculo automático de precio total por múltiples asientos
- ✅ Asignación de choferes (Principal y Acompañante opcional)
- ✅ Cancelación de ventas con control de permisos
- ✅ Apertura automática del PDF generado

**Seeds:**
- ✅ seed_viajes.py - Genera viajes para próximos 30 días con diferentes frecuencias

### ✅ EPIC 5: Módulo de Reportes y Dashboard (100% COMPLETADO)

**Controlador:**
- ✅ ReporteController - Lógica de estadísticas y reportes

**Vistas:**
- ✅ DashboardView - Dashboard con KPIs en tiempo real
- ✅ ReporteVentasView - Reporte de ventas con filtros de fecha
- ✅ ReporteVendedoresView - Reporte de rendimiento por vendedor

**Utilidades:**
- ✅ ExcelExporter - Exportador de reportes a Excel con estilos

**KPIs del Dashboard:**
- ✅ Ventas del día (cantidad y monto)
- ✅ Ventas de la semana
- ✅ Ventas del mes
- ✅ Total de clientes registrados
- ✅ Próximos viajes programados
- ✅ Asientos vendidos hoy
- ✅ Top 5 rutas más vendidas del mes
- ✅ Ventas por método de pago

**Reporte de Ventas:**
- ✅ Filtros por rango de fechas
- ✅ Filtros rápidos: Hoy, Esta Semana, Este Mes
- ✅ Tabla detallada con todas las ventas
- ✅ Resumen con totales y estadísticas
- ✅ Exportación a Excel con formato profesional
- ✅ Apertura automática del archivo generado

**Reporte de Vendedores:**
- ✅ Análisis de rendimiento por vendedor
- ✅ Filtros: Esta Semana, Este Mes, Último Trimestre
- ✅ Métricas: Total ventas, vendidos, cancelados, ingresos, ticket promedio
- ✅ Ranking de vendedores por ingresos
- ✅ Resumen general con promedios
- ✅ Exportación a Excel

**Exportación a Excel:**
- ✅ Formato profesional con estilos y colores
- ✅ Encabezados con marca Copacabana
- ✅ Tablas con bordes y alineación
- ✅ Celdas coloreadas según estado
- ✅ Totales resaltados
- ✅ Ajuste automático de columnas
- ✅ Guardado en carpeta `reportes/`

## Estado del Proyecto

**100% COMPLETADO** - Sistema completo y funcional

- ✅ EPIC 1: Módulo de Usuarios y Autenticación
- ✅ EPIC 2: Módulo de Gestión de Clientes
- ✅ EPIC 3: Módulo de Planificación de Viajes
- ✅ EPIC 4: Módulo de Ventas
- ✅ EPIC 5: Módulo de Reportes y Dashboard

## Diagramas UML

El proyecto incluye **10 diagramas UML** completos en formato PlantUML:

### 📊 Diagramas Incluidos

**Diagramas Estructurales:**
1. **Diagrama de Casos de Uso** - Todos los casos de uso organizados por módulos
2. **Diagrama de Objetos** - Instancia concreta de una venta con relaciones
9. **Diagrama de Clases Persistentes** - Modelo completo de Base de Datos (9 tablas)
10. **Diagrama de Modelo de Dominio** - Arquitectura en capas (Modelos, Controladores, Utilidades)

**Diagramas de Comportamiento:**
3. **Diagrama de Secuencia: Login** - Flujo de autenticación con bcrypt
4. **Diagrama de Secuencia: Vender Pasaje** - Caso de uso principal completo
5. **Diagrama de Secuencia: Programar Viaje** - Flujo de programación de viajes
6. **Diagrama de Secuencia: Generar Reporte** - Exportación a Excel
7. **Diagrama de Secuencia: Dashboard** - KPIs en tiempo real
8. **Diagrama de Secuencia: Cancelar Venta** - Cancelación con permisos

### 🖼️ Visualización

Los diagramas están en la carpeta `diagramas/` en formato `.puml` (PlantUML).

**Visualizar online (más rápido):**
1. Ir a: https://www.plantuml.com/plantuml/uml/
2. Copiar contenido del archivo `.puml`
3. Pegar y visualizar

**Visualizar en VS Code:**
1. Instalar extensión "PlantUML"
2. Instalar Graphviz
3. Abrir archivo `.puml`
4. Presionar `Alt+D`

Ver `diagramas/README_DIAGRAMAS.md` para guía completa de visualización y exportación.

## Tecnologías

- **Lenguaje:** Python 3.x
- **Framework GUI:** PyQt6
- **Base de Datos:** PostgreSQL 18.0.2
- **Arquitectura:** MVC (Modelo-Vista-Controlador)
- **Diagramas:** PlantUML

## Autor

Proyecto Final - Arquitectura de Software
Empresa: Copacabana
