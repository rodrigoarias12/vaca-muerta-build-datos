# IA para HSE (Seguridad, Salud y Ambiente)

**Qué cubre:** la seguridad y la salud de las personas y el cuidado del ambiente en cada operación.

Cada equipo elige su problema dentro del eje. Estos son los datos públicos que pueden servir.

## Datos en este repo

| Archivo | Qué tiene |
|---|---|
| `datos/hse/ductos-res319-neuquina.csv` | Ductos de hidrocarburos y agua que declaran las empresas ante la Secretaría de Energía (Res. 319/93), en las provincias de la cuenca. |
| `datos/hse/ductos-ign.geojson` | Ductos de la cartografía nacional del IGN en la zona: gasoductos, oleoductos y líneas de conducción. |
| `datos/hse/cursos-de-agua.geojson` | Ríos y arroyos permanentes de la zona. |
| `datos/hse/espejos-de-agua.geojson` | Lagos, embalses y lagunas permanentes de la zona. |
| `datos/hse/estudios-ambientales.csv` | Estudios ambientales que presentan las empresas ante la Secretaría de Energía. |
| `datos/hse/estudios-ambientales-ductos.csv` | Estudios ambientales de ductos. |
| `datos/energia/pozos-neuquina.csv` | La ubicación de cada pozo. |

Las columnas exactas de cada archivo están en el [índice](../datos/INDICE.md).

## Imágenes satelitales

Las imágenes **Sentinel-2** del programa Copernicus son gratuitas y cubren toda la zona cada pocos días, con una resolución de 10 metros por píxel. Se ven y se bajan desde el [Copernicus Browser](https://browser.dataspace.copernicus.eu/), con una cuenta gratuita. Con esa resolución se ven cambios de suelo y de vegetación, pero no objetos chicos.

## Otras fuentes

- [Estaciones meteorológicas del SMN](https://datos.gob.ar/dataset/listado-de-estaciones-meteorologicas-del-smn) y sus [datos horarios](https://datos.gob.ar/dataset/datos-meteorologicos-horarios) de temperatura, viento y humedad.

El resto está en el [catálogo](../catalogo.md).

## Qué no hace falta

Datos reales de personas ni de una empresa. Si tu problema usa documentos que no son públicos, armá ejemplos de prueba verosímiles y aclaralo en el proyecto.
