# Índice de datos

Lo genera `scripts/descargar.py`; no editar a mano.

Zona: Cuenca Neuquina, zona de Vaca Muerta (rectángulo -70.9, -40.6, -67.3, -35.4).

## Energía

| Archivo | Qué tiene | Registros | Fuente | Bajado |
|---|---|---|---|---|
| `datos/energia/produccion-vaca-muerta.csv` | Producción mensual por pozo de Vaca Muerta (Capítulo IV, no convencional) | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo) | todavía no |
| `datos/energia/pozos-neuquina.csv` | Pozos de la Cuenca Neuquina con ubicación (Capítulo IV) | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo) | todavía no |
| `datos/energia/padron-pozos-neuquina.csv` | Padrón de pozos con fecha de primera producción, Cuenca Neuquina | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/produccion-de-petroleo-y-gas-por-pozo) | todavía no |
| `datos/energia/fracturas.csv` | Datos de fractura por pozo (Adjunto IV): etapas, rama horizontal, arena y agua | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/datos-de-fractura-de-pozos-adjunto-iv) | todavía no |
| `datos/energia/trayectorias-vaca-muerta.csv` | Trayectorias de pozos con objetivo Vaca Muerta y niveles de navegación | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/trayectoria-de-pozos) | todavía no |
| `datos/energia/pozos-en-perforacion.csv` | Pozos en perforación por mes | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/perforacion-de-pozos-de-petroleo-y-gas) | todavía no |
| `datos/energia/concesiones-neuquina.csv` | Concesiones de explotación de hidrocarburos con su polígono | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/produccion-hidrocarburos-concesiones-de-explotacion) | todavía no |
| `datos/energia/gasoductos-transporte.csv` | Gasoductos de transporte (ENARGAS) | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/transporte-hidrocarburos-ductos-troncales-gasoductos) | todavía no |

## Logística

| Archivo | Qué tiene | Registros | Fuente | Bajado |
|---|---|---|---|---|
| [`datos/logistica/rutas-nacionales.geojson`](logistica/rutas-nacionales.geojson) | Rutas nacionales de la zona | 133 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |
| [`datos/logistica/rutas-provinciales.geojson`](logistica/rutas-provinciales.geojson) | Rutas provinciales de la zona | 392 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |

## Común a los tres ejes

| Archivo | Qué tiene | Registros | Fuente | Bajado |
|---|---|---|---|---|
| [`datos/comun/localidades.geojson`](comun/localidades.geojson) | Localidades y parajes de la zona (BAHRA) | 113 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |

## HSE

| Archivo | Qué tiene | Registros | Fuente | Bajado |
|---|---|---|---|---|
| `datos/hse/ductos-res319-neuquina.csv` | Ductos de hidrocarburos y agua declarados por las empresas (Res. 319/93) | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/instalaciones-hidrocarburos-ductos-res-319-93) | todavía no |
| [`datos/hse/ductos-ign.geojson`](hse/ductos-ign.geojson) | Ductos de la cartografía nacional (gasoductos, oleoductos y líneas de conducción) | 10.684 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |
| [`datos/hse/cursos-de-agua.geojson`](hse/cursos-de-agua.geojson) | Ríos y arroyos permanentes de la zona | 10.164 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |
| [`datos/hse/espejos-de-agua.geojson`](hse/espejos-de-agua.geojson) | Lagos, embalses y lagunas permanentes de la zona | 675 | [Instituto Geográfico Nacional](https://www.ign.gob.ar/NuestrasActividades/InformacionGeoespacial/CapasSIG) | 2026-11-29 |
| `datos/hse/estudios-ambientales.csv` | Estudios ambientales presentados por las empresas | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/actividad-ambiental-petroleo-y-gas) | todavía no |
| `datos/hse/estudios-ambientales-ductos.csv` | Estudios ambientales de ductos | pendiente | [Secretaría de Energía](https://datos.gob.ar/dataset/actividad-ambiental-petroleo-y-gas) | todavía no |

## Columnas de cada archivo

**datos/logistica/rutas-nacionales.geojson**: `gid`, `rtn`, `typ`, `rst`, `hct`, `fdc`, `sag`

**datos/logistica/rutas-provinciales.geojson**: `gid`, `rtn`, `typ`, `rst`, `hct`, `fdc`, `sag`

**datos/comun/localidades.geojson**: `gid`, `cod_pcia`, `nom_pcia`, `cod_depto`, `nom_depto`, `cod_ase`, `fna`, `tipo_asent`, `cod_aglo`, `nom_aglo`, `cod_agl`, `nom_agl`, `lat_gd`, `long_gd`, `lat_gs`, `long_gs`, `fdc`

**datos/hse/ductos-ign.geojson**: `gid`, `entidad`, `objeto`, `fna`, `gna`, `nam`, `sag`, `fun`, `tdu`, `fdc`

**datos/hse/cursos-de-agua.geojson**: `gid`, `entidad`, `objeto`, `fna`, `gna`, `nam`, `sag`

**datos/hse/espejos-de-agua.geojson**: `gid`, `entidad`, `objeto`, `fna`, `gna`, `nam`, `sag`
