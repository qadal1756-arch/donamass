from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

CLABE = "722969011953861322"
CAUSAS = [  # (archivo_original, clave, título, texto)
    ("CAUSAS.png",             "salud",     "Salud",            "Medicamentos y consultas para quien no puede pagarlos."),
    ("Alimentos.png",          "alimentos", "Alimentos",        "Despensas para familias que pasan momentos difíciles."),
    ("Útiles escolares.png",   "utiles",    "Útiles escolares", "Material para que niñas y niños sigan estudiando."),
]
BASE = Path(__file__).parent

def generar():
    publico = BASE / "publico"
    (publico / "fotos").mkdir(parents=True, exist_ok=True)

    # Copia portada
    for ext in ("png", "jpg", "jpeg", "svg"):
        portada_src = BASE / "fotos" / f"portada.{ext}"
        if portada_src.exists():
            (publico / "fotos" / f"portada.{ext}").write_bytes(portada_src.read_bytes())
            portada_dst = f"fotos/portada.{ext}"
            break

    # Copia cada imagen con nombre limpio (sin espacios ni paréntesis)
    tarjetas = ""
    for archivo, clave, titulo, desc in CAUSAS:
        src = BASE / "fotos" / archivo
        ext = Path(archivo).suffix
        dst_name = f"{clave}{ext}"
        (publico / "fotos" / dst_name).write_bytes(src.read_bytes())
        tarjetas += (f'<article><img src="fotos/{dst_name}" alt="{titulo}">'
                     f'<div><h3>{titulo}</h3><p>{desc}</p>'
                     f'<a href="#donar">Apoyar esta causa</a></div></article>')

    html = (BASE / "plantilla.html").read_text(encoding="utf-8")
    html = html.replace("{{causas}}", tarjetas).replace("{{clabe}}", CLABE).replace("{{portada}}", portada_dst)
    (publico / "index.html").write_text(html, encoding="utf-8")
    return publico

if __name__ == "__main__":
    servidor = partial(SimpleHTTPRequestHandler, directory=str(generar()))
    print("Abre http://localhost:8000  (Ctrl+C para detener)")
    ThreadingHTTPServer(("127.0.0.1", 8000), servidor).serve_forever()
