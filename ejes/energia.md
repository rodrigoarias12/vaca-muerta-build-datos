# IA para la Energía

**Qué cubre:** subsuelo, perforación, completación, producción, equipos y mantenimiento.

Cada equipo elige su problema dentro del eje. Estos son los datos públicos que pueden servir.

## Datos en este repo

| Archivo | Qué tiene |
|---|---|
| `datos/energia/produccion-vaca-muerta.csv` | Producción mensual de cada pozo de Vaca Muerta: petróleo y agua en m³ y gas en miles de m³, con la empresa, el área y la ubicación. |
| `datos/energia/pozos-neuquina.csv` | Los pozos de la Cuenca Neuquina con su ubicación. |
| `datos/energia/padron-pozos-neuquina.csv` | Padrón de pozos con la fecha de primera producción, útil para comparar pozos por antigüedad. |
| `datos/energia/fracturas.csv` | Por pozo: largo de la rama horizontal, cantidad de etapas de fractura, tipo de terminación, toneladas de arena y m³ de agua. |
| `datos/energia/trayectorias-vaca-muerta.csv` | Trayectorias de pozos con objetivo Vaca Muerta y su nivel de navegación dentro de la formación. |
| `datos/energia/pozos-en-perforacion.csv` | Cuántos pozos hay en perforación cada mes. |
| `datos/energia/concesiones-neuquina.csv` | Las concesiones de explotación con su polígono. |
| `datos/energia/gasoductos-transporte.csv` | Gasoductos de transporte. |

Las columnas exactas de cada archivo están en el [índice](../datos/INDICE.md). En general, los archivos de pozos, producción y fractura se pueden cruzar por el identificador de pozo (`idpozo`); revisá en el índice que la columna esté en los dos archivos antes de cruzarlos.

## Otras fuentes

- [Producción por pozo de todos los años](https://datos.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo), convencional y no convencional, de todo el país.
- [Reservas de petróleo y gas](https://datos.gob.ar/dataset/reservas-de-petroleo-y-gas) por cuenca, provincia y yacimiento.
- [Mapa de Vaca Muerta](https://datos.gob.ar/dataset/mapa-de-vaca-muerta) de la Secretaría de Energía, en PDF.
- [Tableros de estadísticas de energía](https://estadisticas.energia.gob.ar/) de la Secretaría de Energía.

El resto está en el [catálogo](../catalogo.md).

## Qué no hace falta

Datos privados de ninguna operadora. Si tu problema necesita datos que no son públicos, armá datos de prueba verosímiles y aclaralo en el proyecto.
