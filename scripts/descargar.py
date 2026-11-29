#!/usr/bin/env python3
"""Baja los datos abiertos de scripts/fuentes.json y los recorta a la zona de Vaca Muerta.

Uso:
    python3 scripts/descargar.py                 # todas las fuentes
    python3 scripts/descargar.py --eje hse       # solo un eje (energia, logistica, hse, comun)
    python3 scripts/descargar.py --solo fracturas,ductos-ign
    python3 scripts/descargar.py --sin-descargar # reprocesa lo que ya está en .cache/
    python3 scripts/descargar.py --listar

Solo usa la biblioteca estándar de Python 3.8 o posterior. Los archivos originales
quedan en .cache/ (no se suben al repo); los recortes van a datos/ y el resumen a
datos/INDICE.md.
"""

import argparse
import csv
import gzip
import io
import json
import shutil
import sys
import time
import unicodedata
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
FUENTES = RAIZ / "scripts" / "fuentes.json"
CACHE = RAIZ / ".cache"
MANIFIESTO = RAIZ / "datos" / "manifiesto.json"
INDICE = RAIZ / "datos" / "INDICE.md"
LIMITE_MB = 45  # GitHub avisa desde 50 MB y rechaza desde 100 MB
AGENTE = "vaca-muerta-build-datos/1.0"
EJES = {"energia": "Energía", "logistica": "Logística", "hse": "HSE", "comun": "Común a los tres ejes"}

csv.field_size_limit(2**31 - 1)


def normalizar(texto):
    """Mayúsculas y sin tildes, para comparar «Neuquén» con «NEUQUEN»."""
    sin_tildes = unicodedata.normalize("NFKD", str(texto))
    return "".join(c for c in sin_tildes if not unicodedata.combining(c)).upper()


def log(msg):
    print(msg, flush=True)


# ---------------------------------------------------------------- descarga

def descargar(url, destino, intentos=3):
    destino.parent.mkdir(parents=True, exist_ok=True)
    temporal = destino.with_suffix(destino.suffix + ".parcial")
    ultimo_error = None
    for intento in range(1, intentos + 1):
        try:
            pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE})
            with urllib.request.urlopen(pedido, timeout=180) as resp, open(temporal, "wb") as out:
                total = int(resp.headers.get("Content-Length") or 0)
                bajado, ultimo_aviso = 0, 0
                while True:
                    bloque = resp.read(1 << 20)
                    if not bloque:
                        break
                    out.write(bloque)
                    bajado += len(bloque)
                    if bajado - ultimo_aviso >= 25 << 20:
                        ultimo_aviso = bajado
                        extra = f" de {total / 1e6:.0f} MB" if total else ""
                        log(f"    … {bajado / 1e6:.0f} MB{extra}")
            temporal.replace(destino)
            return
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            ultimo_error = e
            if intento < intentos:
                espera = 5 * intento
                log(f"    intento {intento} falló ({e}); reintento en {espera} s")
                time.sleep(espera)
    if temporal.exists():
        temporal.unlink()
    raise RuntimeError(f"no se pudo bajar: {ultimo_error}")


# ---------------------------------------------------------------- CSV

def detectar_separador(linea):
    return max([",", ";", "\t", "|"], key=linea.count)


def procesar_csv(fuente, original, salida):
    with open(original, "r", encoding="utf-8-sig", errors="replace", newline="") as f:
        primera = f.readline()
        f.seek(0)
        lector = csv.reader(f, delimiter=detectar_separador(primera))
        encabezado = next(lector)
        claves = [normalizar(c).strip().lower() for c in encabezado]
        indice = {c: i for i, c in enumerate(claves)}
        avisos = []

        filtros = []
        for filtro in fuente.get("filtros", []):
            cols = [indice[c] for c in filtro["columnas"] if c in indice]
            if not cols:
                avisos.append(f"sin columnas {filtro['columnas']} para filtrar; se deja todo")
                continue
            filtros.append((cols, [normalizar(v) for v in filtro["contiene"]]))

        if fuente.get("columnas"):
            quedan = [c for c in fuente["columnas"] if c in indice]
            faltan = [c for c in fuente["columnas"] if c not in indice]
            if faltan:
                avisos.append(f"columnas que no vinieron: {', '.join(faltan)}")
            if not quedan:
                avisos.append("ninguna columna pedida vino; se dejan todas")
                quedan = claves
        else:
            quedan = claves
        posiciones = [indice[c] for c in quedan]

        filas_in = filas_out = 0
        with open(salida, "w", encoding="utf-8", newline="") as out:
            escritor = csv.writer(out)
            escritor.writerow([encabezado[i] for i in posiciones])
            for fila in lector:
                filas_in += 1
                if any(
                    not any(v in normalizar(fila[i]) for i in cols if i < len(fila) for v in valores)
                    for cols, valores in filtros
                ):
                    continue
                escritor.writerow([fila[i] if i < len(fila) else "" for i in posiciones])
                filas_out += 1

    return {
        "filas": filas_out,
        "filas_original": filas_in,
        "columnas": [encabezado[i] for i in posiciones],
        "columnas_original": encabezado,
        "avisos": avisos,
    }


# ---------------------------------------------------------------- GeoJSON

def redondear(coords, decimales):
    if isinstance(coords, (int, float)):
        return round(coords, decimales)
    return [redondear(c, decimales) for c in coords]


def procesar_geojson(fuente, original, salida):
    with open(original, "r", encoding="utf-8") as f:
        datos = json.load(f)
    if datos.get("type") != "FeatureCollection":
        raise RuntimeError("la respuesta no es un GeoJSON (¿el servicio devolvió un error?)")
    decimales = fuente.get("decimales")
    if decimales is None:
        # Sin cambios: algunas fuentes (el IGN, por ejemplo) piden no alterar la información.
        shutil.copyfile(original, salida)
    else:
        for feat in datos.get("features", []):
            geom = feat.get("geometry")
            if geom and "coordinates" in geom:
                geom["coordinates"] = redondear(geom["coordinates"], decimales)
        with open(salida, "w", encoding="utf-8") as out:
            json.dump(datos, out, ensure_ascii=False, separators=(",", ":"))
    feats = datos.get("features", [])
    props = list(feats[0].get("properties", {}).keys()) if feats else []
    return {"filas": len(feats), "columnas": props, "avisos": []}


# ---------------------------------------------------------------- tamaño

def controlar_tamano(salida):
    mb = salida.stat().st_size / 1e6
    if mb <= LIMITE_MB:
        return salida, []
    comprimido = salida.with_name(salida.name + ".gz")
    with open(salida, "rb") as src, gzip.open(comprimido, "wb", compresslevel=9) as dst:
        shutil.copyfileobj(src, dst)
    salida.unlink()
    mb_gz = comprimido.stat().st_size / 1e6
    if mb_gz > 95:
        comprimido.unlink()
        raise RuntimeError(f"queda en {mb_gz:.0f} MB aun comprimido; ajustar el filtro en fuentes.json")
    return comprimido, [f"pesaba {mb:.0f} MB; quedó comprimido en .gz ({mb_gz:.0f} MB)"]


# ---------------------------------------------------------------- índice

def escribir_indice(config, manifiesto):
    zona = config["zona"]
    lineas = [
        "# Índice de datos",
        "",
        "Lo genera `scripts/descargar.py`; no editar a mano.",
        "",
        f"Zona: {zona['nombre']} (rectángulo {', '.join(str(x) for x in zona['bbox'])}).",
        "",
    ]
    por_eje = {}
    for fuente in config["fuentes"]:
        por_eje.setdefault(fuente["eje"], []).append(fuente)
    for eje, fuentes in por_eje.items():
        lineas += [f"## {EJES.get(eje, eje)}", "", "| Archivo | Qué tiene | Registros | Fuente | Bajado |", "|---|---|---|---|---|"]
        for fuente in fuentes:
            m = manifiesto.get(fuente["id"], {})
            if m.get("estado") == "ok":
                archivo = f"[`{m['archivo']}`]({Path(m['archivo']).relative_to('datos').as_posix()})"
                registros = f"{m['filas']:,}".replace(",", ".")
                bajado = m["descargado"][:10]
            else:
                archivo = f"`{fuente['salida']}`"
                registros = "pendiente"
                bajado = "todavía no"
            lineas.append(
                f"| {archivo} | {fuente['titulo']} | {registros} | [{fuente['organismo']}]({fuente['dataset']}) | {bajado} |"
            )
        lineas.append("")
    lineas += ["## Columnas de cada archivo", ""]
    for fuente in config["fuentes"]:
        m = manifiesto.get(fuente["id"], {})
        if m.get("estado") != "ok":
            continue
        lineas.append(f"**{m['archivo']}**: " + ", ".join(f"`{c}`" for c in m["columnas"]))
        if fuente.get("unidades"):
            lineas.append(f"Unidades: {fuente['unidades']}")
        lineas.append("")
    INDICE.write_text("\n".join(lineas), encoding="utf-8")


# ---------------------------------------------------------------- principal

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--solo", help="ids separados por coma")
    p.add_argument("--eje", choices=sorted(EJES))
    p.add_argument("--sin-descargar", action="store_true", help="usa lo que ya está en .cache/")
    p.add_argument("--listar", action="store_true")
    args = p.parse_args()

    config = json.loads(FUENTES.read_text(encoding="utf-8"))
    bbox = ",".join(str(x) for x in config["zona"]["bbox"])
    fuentes = config["fuentes"]
    if args.solo:
        pedidos = {s.strip() for s in args.solo.split(",")}
        desconocidos = pedidos - {f["id"] for f in fuentes}
        if desconocidos:
            sys.exit(f"ids desconocidos: {', '.join(sorted(desconocidos))}")
        fuentes = [f for f in fuentes if f["id"] in pedidos]
    if args.eje:
        fuentes = [f for f in fuentes if f["eje"] == args.eje]

    if args.listar:
        for f in fuentes:
            print(f"{f['id']:<28} {f['eje']:<10} {f['titulo']}")
        return 0

    manifiesto = json.loads(MANIFIESTO.read_text(encoding="utf-8")) if MANIFIESTO.exists() else {}
    fallas = []
    for fuente in fuentes:
        log(f"\n▸ {fuente['id']}: {fuente['titulo']}")
        url = fuente["url"].replace("{bbox}", bbox)
        extension = ".json" if fuente["tipo"] == "geojson" else ".csv"
        original = CACHE / f"{fuente['id']}{extension}"
        salida = RAIZ / fuente["salida"]
        salida.parent.mkdir(parents=True, exist_ok=True)
        try:
            if not args.sin_descargar or not original.exists():
                log(f"  bajando {url}")
                descargar(url, original)
            procesar = procesar_geojson if fuente["tipo"] == "geojson" else procesar_csv
            for viejo in (salida, salida.with_name(salida.name + ".gz")):
                if viejo.exists():
                    viejo.unlink()
            info = procesar(fuente, original, salida)
            final, avisos_tamano = controlar_tamano(salida)
            info["avisos"] += avisos_tamano
            manifiesto[fuente["id"]] = {
                "estado": "ok",
                "archivo": final.relative_to(RAIZ).as_posix(),
                "url": url,
                "dataset": fuente["dataset"],
                "organismo": fuente["organismo"],
                "licencia": fuente["licencia"],
                "descargado": datetime.now(timezone.utc).isoformat(timespec="seconds"),
                "bytes": final.stat().st_size,
                **info,
            }
            extra = f" de {info['filas_original']:,}" if "filas_original" in info else ""
            log(f"  ✓ {final.relative_to(RAIZ)}: {info['filas']:,}{extra} registros, {final.stat().st_size / 1e6:.1f} MB")
            for aviso in info["avisos"]:
                log(f"  ! {aviso}")
        except Exception as e:  # una fuente caída no frena a las demás
            fallas.append(fuente["id"])
            previo = manifiesto.get(fuente["id"], {})
            if previo.get("estado") == "ok" and (RAIZ / previo["archivo"]).exists():
                log(f"  ✗ {e} (queda la versión del {previo['descargado'][:10]})")
            else:
                manifiesto[fuente["id"]] = {"estado": "error", "error": str(e), "url": url}
                log(f"  ✗ {e}")

    MANIFIESTO.write_text(json.dumps(manifiesto, ensure_ascii=False, indent=2), encoding="utf-8")
    escribir_indice(config, manifiesto)
    log(f"\nListo. {len(fuentes) - len(fallas)} de {len(fuentes)} fuentes ok. Índice en datos/INDICE.md")
    if fallas:
        log("Fallaron: " + ", ".join(fallas) + ". Volvé a correr con --solo " + ",".join(fallas))
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
