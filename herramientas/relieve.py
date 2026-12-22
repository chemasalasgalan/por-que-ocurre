"""Descarga el relieve del planeta (tierra y fondo del mar) a 0,25° y lo guarda comprimido.

Fuente: ETOPO1, NOAA (dominio público), por el servidor ERDDAP de NOAA CoastWatch.
Uso: python herramientas/relieve.py --salida out
"""
import argparse
import urllib.request
from pathlib import Path

import numpy as np
from scipy.io import netcdf_file

URL = ("https://coastwatch.pfeg.noaa.gov/erddap/griddap/etopo180.nc"
       "?altitude%5B(-90.0):15:(90.0)%5D%5B(-180.0):15:(180.0)%5D")

ap = argparse.ArgumentParser()
ap.add_argument("--salida", default="out")
a = ap.parse_args()
out = Path(a.salida)
out.mkdir(parents=True, exist_ok=True)
pet = urllib.request.Request(URL, headers={"User-Agent": "por-que-ocurre (github.com/chemasalasgalan/por-que-ocurre)"})
(out / "e.nc").write_bytes(urllib.request.urlopen(pet, timeout=300).read())
f = netcdf_file(str(out / "e.nc"), "r", mmap=False)
z = np.array(f.variables["altitude"][:], dtype=np.int16)
lat = np.array(f.variables["latitude"][:])
assert z.shape == (721, 1441) and lat[0] < lat[-1], z.shape
np.savez_compressed(out / "relieve-025.npz", z=z[::-1])      # fila 0 = polo norte
(out / "e.nc").unlink()
print(z.min(), z.max(), z[360 + 162, 720 + 0])
