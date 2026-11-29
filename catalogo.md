# Catálogo de fuentes

Todas las fuentes públicas que pueden servir en el hackathon. Las que tienen archivo en [`datos/`](datos/INDICE.md) se bajan con `scripts/descargar.py`; las demás se consultan en su sitio.

Antes de usar una fuente, revisá en su página la fecha de la última actualización.

## Secretaría de Energía (en datos.gob.ar)

| Fuente | Qué tiene | En este repo |
|---|---|---|
| [Producción de petróleo y gas por pozo (Capítulo IV)](https://datos.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo) | Producción mensual por pozo, yacimiento, concesión y provincia desde 2006; padrón de pozos y ubicación | Vaca Muerta y Cuenca Neuquina |
| [Datos de fractura de pozos (Adjunto IV)](https://datos.gob.ar/dataset/datos-de-fractura-de-pozos-adjunto-iv) | Por pozo: rama horizontal, etapas de fractura, terminación, arena y agua inyectada | Completo |
| [Trayectorias de pozo Vaca Muerta](https://datos.gob.ar/dataset/trayectoria-de-pozos) | Trayectorias de pozos con objetivo Vaca Muerta y niveles de navegación | Completo |
| [Perforación de pozos de petróleo y gas](https://datos.gob.ar/dataset/perforacion-de-pozos-de-petroleo-y-gas) | Pozos en perforación, pozos terminados y metros perforados por mes, empresa y cuenca | Pozos en perforación |
| [Concesiones de explotación](https://datos.gob.ar/dataset/produccion-hidrocarburos-concesiones-de-explotacion) | Ubicación y polígono de cada concesión | Provincias de la cuenca |
| [Ductos de hidrocarburos y agua (Res. 319/93)](https://datos.gob.ar/dataset/instalaciones-hidrocarburos-ductos-res-319-93) | Ductos declarados cada año por las empresas | Provincias de la cuenca |
| [Gasoductos (ENARGAS)](https://datos.gob.ar/dataset/transporte-hidrocarburos-ductos-troncales-gasoductos) | Gasoductos de transporte y de distribución, ductos proyectados y plantas compresoras | Gasoductos de transporte |
| [Actividad ambiental de petróleo y gas](https://datos.gob.ar/dataset/actividad-ambiental-petroleo-y-gas) | Estudios ambientales presentados por las empresas, también los de ductos | Completo |
| [Reservas de petróleo y gas](https://datos.gob.ar/dataset/reservas-de-petroleo-y-gas) | Reservas comprobadas, probables y posibles por cuenca, provincia y yacimiento | No |
| [Regalías de petróleo, gas, GLP y gasolina](https://datos.gob.ar/dataset/regalias-de-petroleo-crudo-gas-natural-glp-gasolina-y-condensado) | Regalías y precios | No |
| [Precios de gas natural](https://datos.gob.ar/dataset/precios-de-gas-natural) | Precios del gas natural | No |
| [Mediciones de petróleo y gas](https://datos.gob.ar/dataset/producciones) | Exportaciones e importaciones de crudo y gas | No |
| [Mapa de Vaca Muerta](https://datos.gob.ar/dataset/mapa-de-vaca-muerta) | Mapa temático de la formación, en PDF | No |
| [Tableros de estadísticas](https://estadisticas.energia.gob.ar/) | Tableros interactivos de la Secretaría | No |

## Instituto Geográfico Nacional

Capas del [servicio de datos geográficos del IGN](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG). Las del repo se bajan solo para el rectángulo de la zona y sin cambios.

| Capa | En este repo |
|---|---|
| Rutas nacionales y provinciales | Sí |
| Localidades y parajes (BAHRA) | Sí |
| Ductos | Sí |
| Ríos y arroyos permanentes | Sí |
| Lagos, embalses y lagunas permanentes | Sí |
| Ríos y arroyos intermitentes | No: pesan más de 100 MB para la zona. Se piden al mismo servicio con la capa `ign:lineas_de_aguas_continentales_intermitentes` |
| Líneas de transmisión eléctrica y centrales | No: capas `ign:lineas_de_energia_AT030` y `ign:puntos_de_energia_AD010` |

## Otras

| Fuente | Qué tiene |
|---|---|
| [Copernicus Browser](https://browser.dataspace.copernicus.eu/) | Imágenes satelitales Sentinel-2 gratuitas, 10 m por píxel, cada pocos días. Requiere una cuenta gratuita |
| [Tránsito medio diario (Vialidad Nacional)](https://datos.gob.ar/dataset/tmda) | Tránsito en rutas nacionales, año 2017 |
| [Estaciones meteorológicas del SMN](https://datos.gob.ar/dataset/listado-de-estaciones-meteorologicas-del-smn) | Nombre, provincia y ubicación de cada estación |
| [Datos meteorológicos horarios del SMN](https://datos.gob.ar/dataset/datos-meteorologicos-horarios) | Temperatura, presión, viento y humedad por estación |
