"""Inserta curvas_VW1.json en plantilla_dashboard.html -> dashboard_VW1.html (un solo archivo, sin dependencias)."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
tpl = open(os.path.join(HERE, "plantilla_dashboard.html"), encoding="utf-8").read()
data = open(os.path.join(HERE, "curvas_VW1.json"), encoding="utf-8").read().replace("</", "<\\/")
open(os.path.join(HERE, "dashboard_VW1.html"), "w", encoding="utf-8").write(tpl.replace("__DATA__", data))
print("escrito dashboard_VW1.html")
