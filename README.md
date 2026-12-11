
# MercaBox - Examen Final Transversal

## 1. Descripción del proyecto

MercaBox es un proyecto de gestión y análisis de datos comerciales desarrollado en el contexto de la asignatura Bases de Datos No Relacionales.

El proyecto tiene como finalidad implementar una solución que permita almacenar, consultar, transformar y visualizar información comercial correspondiente al primer semestre del año 2025.

La solución utiliza MongoDB Atlas como base de datos NoSQL, Python para el procesamiento de información, Pandas para la transformación de datos, Flask para la implementación de una API REST y MongoDB Charts para la visualización de indicadores comerciales.

## 2. Objetivos

- Implementar una base de datos NoSQL en la nube.
- Realizar consultas mediante MongoDB y PyMongo.
- Implementar operaciones CRUD.
- Desarrollar un proceso ETL para mejorar la calidad de los datos.
- Generar colecciones orientadas al análisis comercial.
- Implementar una API REST para consultar indicadores.
- Construir un dashboard interactivo.
- Validar el procesamiento de nuevos registros.

## 3. Tecnologías utilizadas

| Tecnología | Función |
|---|---|
| MongoDB Atlas | Almacenamiento de datos en la nube |
| MongoDB Query Language | Consultas y agregaciones |
| Python | Desarrollo y procesamiento de datos |
| PyMongo | Comunicación entre Python y MongoDB |
| Pandas | Limpieza y transformación de datos |
| Flask | Implementación de la API REST |
| MongoDB Charts | Visualización de información comercial |
| Git | Control de versiones |
| GitHub | Repositorio del proyecto |
| Visual Studio Code | Entorno de desarrollo |
| JSON | Formato del dataset original |

## 4. Arquitectura de la solución

La arquitectura del proyecto se divide en diferentes etapas, comenzando con la carga de los archivos JSON en MongoDB Atlas.

Posteriormente, mediante un proceso ETL, los datos son extraídos, limpiados, transformados y almacenados en una base de datos analítica.

Finalmente, la información procesada es utilizada por la API REST y el dashboard comercial.

[Arquitectura general](evidencias/Evidencia_23_Arquitectura_General.png)

## 5. Estructura del repositorio

```text
MercaBox_EFT/

datos/
│   ── clientes.json
│   ── productos.json
│   ── pedidos.json
│   ── cargar.py
│   ── agregar_pedidos.py
│   ── requirements.txt
│
── docs/
│   ── Diagramas_MercaBox.docx
│
── evidencias/
│
── consultas.py
── crud.py
── etl.py
── api.py
── .gitignore
── README.md
```

## 6. Instalación y configuración

### 6.1. Clonar el repositorio

```bash
git clone https://github.com/BastianI97/MercaBox_EFT.git
cd MercaBox_EFT
```

### 6.2. Crear un entorno virtual

```bash
python -m venv .venv
```

### 6.3. Activar el entorno virtual

En Windows utilizando Git Bash:

```bash
source .venv/Scripts/activate
```

### 6.4. Instalar las dependencias

```bash
pip install -r datos/requirements.txt
```

### 6.5. Configurar MongoDB Atlas

Para ejecutar el proyecto se requiere:

- Una cuenta en MongoDB Atlas.
- Un clúster disponible.
- Un usuario de base de datos autorizado.
- Una dirección IP habilitada para acceder al clúster.
- Una cadena de conexión válida.

Las credenciales de acceso no se incluyen en el repositorio por motivos de seguridad.

## 7. Carga inicial de datos

El dataset original contiene información de clientes, productos y pedidos.

Para realizar la carga inicial:

```bash
cd datos
python cargar.py
cd ..
```

Los registros iniciales corresponden a:

| Colección | Cantidad de documentos |

| clientes | 200 |
| productos | 60 |
| pedidos | 1525 |

Los documentos son almacenados en la base de datos `mercabox`.

![Carga inicial](evidencias/Evidencia_02_Carga_Dataset.png)

## 8. Consultas MongoDB

El archivo `consultas.py` contiene cuatro consultas destinadas a obtener información comercial desde las colecciones originales.

```bash
python consultas.py
```

| Consulta | Descripción |

| Q1 | Pedidos completados de un cliente |
| Q2 | Top 5 productos por unidades vendidas |
| Q3 | Ventas agrupadas por mes |
| Q4 | Cantidad de pedidos agrupados por región |

Estas consultas permiten obtener información comercial e identificar inconsistencias presentes en los datos originales.

Por ejemplo, la consulta Q4 permite identificar 17 variantes de nombres regionales que posteriormente son normalizadas a siete regiones.

[Consultas Q1 y Q2](evidencias/Evidencia_04_Consultas_Q1_Q2.png)

[Consultas Q3 y Q4](evidencias/Evidencia_05_Consultas_Q3_Q4.png)

Las capturas de estas consultas corresponden a una ejecución posterior a la incorporación de los nuevos pedidos.

## 9. Operaciones CRUD

El archivo `crud.py` permite demostrar las operaciones fundamentales de manipulación de documentos en MongoDB.

| Operación | Descripción |

| Create | Creación de documentos |
| Read | Lectura de documentos |
| Update | Actualización de documentos |
| Delete | Eliminación de documentos |

Para ejecutar las operaciones:

```bash
python crud.py
```

![Operaciones CRUD](evidencias/Evidencia_06_Operaciones_CRUD.png)

## 10. Proceso ETL

El proceso ETL fue desarrollado utilizando Python, Pandas y PyMongo.

Su finalidad es extraer los documentos originales, corregir inconsistencias y generar información estructurada para el análisis comercial.

ETL corresponde a las etapas de extracción, transformación y carga.

![Proceso ETL](evidencias/Evidencia_24_Diagrama_ETL.png)

### 10.1. Extracción

Se obtiene la información almacenada en las colecciones:

- clientes
- productos
- pedidos

### 10.2. Transformación

| Transformación | Descripción |
| T1 | Eliminación de pedidos duplicados |
| T2 | Normalización de nombres de regiones |
| T3 | Conversión de precios almacenados como texto a valores numéricos |
| T4 | Conversión de fechas a un formato adecuado para su procesamiento |
| T5 | Desanidamiento de productos y unión de información de clientes y productos |
| T6 | Cálculo de montos e indicadores comerciales |

### 10.3. Carga

La información procesada es almacenada en la base de datos `mercabox_analitica`, mediante las siguientes colecciones:

- `pedidos_limpios`
- `detalle_ventas`

Para ejecutar el proceso:

```bash
python etl.py
```

### 10.4. Resultados iniciales del ETL

| Indicador | Resultado |
| Pedidos originales | 1525 |
| Pedidos duplicados eliminados | 25 |
| Pedidos limpios | 1500 |
| Variantes regionales originales | 17 |
| Regiones normalizadas | 7 |
| Precios convertidos desde texto | 270 |
| Detalles de productos procesados | 2601 |
| Pedidos completados | 1219 |
| Pedidos de clientes nuevos | 325 |
| Documentos en detalle_ventas | 2103 |

No se detectaron registros sin correspondencia con las colecciones de clientes y productos durante las uniones realizadas.

![Ejecución del ETL](evidencias/Evidencia_07_ETL_Completo.png)

![Colecciones analíticas](evidencias/Evidencia_08_Colecciones_Analiticas.png)

## 11. API REST

La API REST fue desarrollada utilizando Flask y permite consultar información procesada desde la base de datos analítica.

Para iniciar el servidor:

```bash
python api.py
```

Dirección local:

```text
http://127.0.0.1:5000
```

### Endpoints disponibles

| Método | Endpoint | Descripción |
|---|---|---|
| GET | /kpis | Obtiene los indicadores comerciales |
| GET | /top-productos | Obtiene los productos con mayores ingresos por ventas |

### Consulta de indicadores

```text
http://127.0.0.1:5000/kpis
```

![API KPI](evidencias/Evidencia_10_API_KPIs.png)

### Consulta de productos

```text
http://127.0.0.1:5000/top-productos
```

![API Top Productos](evidencias/Evidencia_11_API_Top_Productos.png)

Ambos endpoints fueron ejecutados correctamente, obteniendo respuestas HTTP 200.

## 12. Dashboard comercial

El dashboard fue desarrollado utilizando MongoDB Charts y permite visualizar información comercial correspondiente al primer semestre de 2025.

### 12.1. Indicadores KPI iniciales

| Indicador | Meta | Resultado | Cumplimiento |
|---|---:|---:|---|
| Ventas totales | > $110.000.000 | $117.482.100 | Cumple |
| Ticket promedio | > $100.000 | $96.375,80 | No cumple |
| Tasa de conversión | >= 80% | 81,27% | Cumple |
| Pedidos de clientes nuevos | >= 25% | 21,67% | No cumple |

La tasa de conversión corresponde a la proporción de pedidos completados respecto del total de pedidos limpios.

![Dashboard comercial](evidencias/Evidencia_12_Dashboard_KPIs.png)

### 12.2. Visualizaciones

El dashboard contiene cinco visualizaciones adicionales.

#### Ventas por mes

Permite identificar la evolución mensual de las ventas.

![Ventas por mes](evidencias/Evidencia_13_Ventas_Por_Mes.png)

#### Ventas por categoría

Permite comparar los ingresos generados por las diferentes categorías de productos.

![Ventas por categoría](evidencias/Evidencia_14_Ventas_Por_Categoria.png)

#### Ventas por región

Permite identificar la distribución geográfica de las ventas.

![Ventas por región](evidencias/Evidencia_15_Ventas_Por_Region.png)

#### Ventas por campaña

Permite comparar las ventas asociadas a las distintas campañas comerciales.

![Ventas por campaña](evidencias/Evidencia_16_Ventas_Por_Campana.png)

#### Top 10 clientes

Permite identificar los clientes que generan mayores ingresos por ventas.

![Top 10 clientes](evidencias/Evidencia_17_Top_10_Clientes.png)

### 12.3. Filtros regionales

Se incorporaron filtros regionales asociados a las colecciones analíticas y se comprobó la interacción entre visualizaciones mediante la selección de una región.

[Filtro regional](evidencias/Evidencia_18_Filtro_Por_Region.png)

## 13. Prueba de actualización de datos

Para comprobar la capacidad del sistema de procesar nuevos registros, se incorporaron diez pedidos adicionales.

```bash
python datos/agregar_pedidos.py
```

[Nuevos pedidos](evidencias/Evidencia_20_Incorporacion_Nuevos_Pedidos.png)

Posteriormente, se ejecutó nuevamente el proceso ETL.

```bash
python etl.py
```

[ETL actualizado](evidencias/Evidencia_21_ETL_Actualizado.png)

### 13.1. Comparación de registros

| Indicador | Antes | Después |
| Pedidos originales | 1525 | 1535 |
| Pedidos limpios | 1500 | 1510 |
| Pedidos completados | 1219 | 1229 |
| Pedidos de clientes nuevos | 325 | 328 |
| Detalles de productos procesados | 2601 | 2611 |
| Documentos en detalle_ventas | 2103 | 2113 |

### 13.2. Comparación de indicadores

| Indicador | Antes | Después |
| Ventas totales | $117.482.100 | $119.065.900 |
| Ticket promedio | $96.375,80 | $96.880,31 |
| Tasa de conversión | 81,27% | 81,39% |
| Pedidos de clientes nuevos | 21,67% | 21,72% |

La incorporación de los diez pedidos generó un aumento de $1.583.800 en las ventas totales.

Los resultados actualizados fueron comprobados mediante la API REST.

[API actualizada](evidencias/Evidencia_22_API_KPI_Actualizados.png)

## 14. Limitaciones del entorno

El proyecto fue desarrollado utilizando el plan gratuito de MongoDB Atlas.

Durante la implementación se identificó una restricción relacionada con la frecuencia de actualización de MongoDB Charts, cuyo intervalo puede aumentar a cuatro horas en este tipo de clúster.

Esta limitación no impide la incorporación de nuevos pedidos, la ejecución del proceso ETL ni la consulta de los indicadores actualizados mediante la API REST.

La actualización de los indicadores directamente en el dashboard permanece pendiente de validación.

## 15. Seguridad

Durante el desarrollo se consideraron las siguientes medidas:

- Exclusión de credenciales del repositorio.
- Uso de un usuario autorizado de MongoDB Atlas.
- Restricción de acceso mediante direcciones IP autorizadas.
- Uso de un entorno virtual para las dependencias.
- Utilización de Git para el control de versiones.

## 16. Conclusión

El proyecto MercaBox permitió implementar una solución integral de almacenamiento, procesamiento y análisis de datos utilizando tecnologías NoSQL.

Mediante el proceso ETL fue posible eliminar registros duplicados, normalizar información, corregir tipos de datos y generar colecciones destinadas al análisis comercial.

La implementación de una API REST y un dashboard permitió consultar y visualizar indicadores relevantes para la toma de decisiones.

Finalmente, la incorporación de nuevos pedidos permitió comprobar que el proceso ETL y la API REST son capaces de procesar información adicional y entregar indicadores actualizados.

