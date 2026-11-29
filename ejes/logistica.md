# IA para la Logística

**Qué cubre:** todo lo que mueve materiales, equipos y personas hasta la locación: compras, stock, transporte y coordinación.

Cada equipo elige su problema dentro del eje. Estos son los datos públicos que pueden servir.

## Datos en este repo

| Archivo | Qué tiene |
|---|---|
| `datos/logistica/rutas-nacionales.geojson` | Las rutas nacionales de la zona, con su número. |
| `datos/logistica/rutas-provinciales.geojson` | Las rutas provinciales de la zona. |
| `datos/comun/localidades.geojson` | Localidades y parajes de la zona, con su ubicación. |
| `datos/energia/fracturas.csv` | Por pozo: etapas de fractura, toneladas de arena y m³ de agua, que dan una idea del volumen que hay que mover a cada locación. |
| `datos/energia/pozos-neuquina.csv` | La ubicación de cada pozo, para calcular distancias desde las rutas y las localidades. |
| `datos/energia/pozos-en-perforacion.csv` | Cuántos pozos hay en perforación cada mes, como medida del nivel de actividad. |

Las columnas exactas de cada archivo están en el [índice](../datos/INDICE.md).

## Otras fuentes

- [Tránsito medio diario en rutas nacionales](https://datos.gob.ar/dataset/tmda) (Vialidad Nacional, año 2017).
- [Estaciones meteorológicas del SMN](https://datos.gob.ar/dataset/listado-de-estaciones-meteorologicas-del-smn) y sus [datos horarios](https://datos.gob.ar/dataset/datos-meteorologicos-horarios) de temperatura, viento y humedad.

El resto está en el [catálogo](../catalogo.md).

## Qué no hace falta

Datos reales de una operación ni de un sistema de gestión. La mayoría de los problemas de logística no tienen datos públicos: armá un historial de prueba verosímil y aclaralo en el proyecto.
