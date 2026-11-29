# Datos abiertos para Vaca Muerta Build

Datos públicos de la industria del petróleo y el gas, recortados a la zona de Vaca Muerta, para los equipos del hackathon de [Vaca Muerta Build](https://vacamuertabuild.com.ar) (miércoles 9 de diciembre de 2026, Polo Científico Tecnológico de Neuquén).

La idea es que nadie pierda la mañana buscando datos: acá están las fuentes oficiales, ya bajadas y recortadas a la cuenca, con la lista de columnas de cada archivo.

## Qué hay

| Carpeta | Qué tiene |
|---|---|
| [`datos/`](datos/) | Los archivos listos para usar, en CSV y GeoJSON. El [índice](datos/INDICE.md) dice qué es cada uno, cuántos registros tiene, sus columnas y cuándo se bajó. |
| [`ejes/`](ejes/) | Una guía por desafío: [Energía](ejes/energia.md), [Logística](ejes/logistica.md) y [HSE](ejes/hse.md), con los datos que sirven para cada uno. |
| [`catalogo.md`](catalogo.md) | Todas las fuentes, incluidas las que no se bajan acá (imágenes satelitales, mapas, reservas, precios). |
| [`scripts/`](scripts/) | El script que baja y recorta todo, para actualizar los datos o cambiar el recorte. |

## Cómo usarlo

Bajá el repo (o solo el archivo que necesites desde GitHub) y abrilo con lo que uses: Python, una planilla, QGIS, una herramienta sin código o un asistente de IA.

```bash
git clone https://github.com/rodrigoarias12/vaca-muerta-build-datos.git
```

```python
import pandas as pd
prod = pd.read_csv("datos/energia/produccion-vaca-muerta.csv")
```

Los archivos `.geojson` se abren directo en QGIS, en [geojson.io](https://geojson.io) o con `geopandas.read_file()`. Si un archivo terminó en `.csv.gz` es porque pesaba demasiado para GitHub: pandas lo lee igual.

## Actualizar los datos

El script solo usa Python 3, sin instalar nada:

```bash
python3 scripts/descargar.py            # todo
python3 scripts/descargar.py --eje hse  # un eje
python3 scripts/descargar.py --listar   # qué fuentes hay
```

Las fuentes y los recortes están en [`scripts/fuentes.json`](scripts/fuentes.json). Para sumar una fuente, agregá una entrada ahí y corré el script.

## Si tu problema no tiene datos públicos

Muchos problemas reales de la industria no tienen datos abiertos. No hace falta conseguir datos privados de ninguna empresa ni de personas: armá datos de prueba verosímiles. Describí cómo es el proceso de verdad, qué campos registraría una empresa y pedile a un asistente de IA un historial que respete esas reglas. Dejá claro en tu proyecto que son datos de prueba.

## Licencias y atribución

- **Secretaría de Energía de la Nación**: datos publicados en [datos.gob.ar](https://datos.gob.ar) bajo licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Los archivos de este repo son recortes a la Cuenca Neuquina de los originales, con menos columnas en algunos casos.
- **Instituto Geográfico Nacional (IGN)**: capas descargadas tal como las entrega su servicio, sin cambios. Uso libre y gratuito citando «FUENTE: Instituto Geográfico Nacional de la República Argentina». El uso comercial solo se permite en obras derivadas que usen la información como insumo para un producto nuevo.
- **El código** de `scripts/` es libre bajo licencia [MIT](LICENSE).

Si usás estos datos en tu proyecto, citá la fuente original que figura en el [índice](datos/INDICE.md). Los datos son los que publican los organismos; ante cualquier duda, manda el original.
