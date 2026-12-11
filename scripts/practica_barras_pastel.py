import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
from matplotlib.ticker import FuncFormatter
from pathlib import Path

Path("figuras").mkdir(exist_ok=True)

ventas=pd.read_csv('data/ventas_diarias.csv')
#sacar frecuencias absolutas de region y sucursal
dias_region=ventas["region"].value_counts()
dias_sucursal=ventas["sucursal"].value_counts()
print("--Dias por region")
print(
    pd.DataFrame({
        "dias":dias_region,
        "proporcion":(dias_region/dias_region.sum()).round(3)
    }))
print("--Dias por sucursal--")
print(
    pd.DataFrame({
        "dias":dias_sucursal,
        "proporcion":(dias_sucursal/dias_sucursal.sum()).round(3)
    }))
print(dias_region.sum(), dias_sucursal.sum())  #deben dar 280

#barras de dias por region
fig, ax =plt.subplots(figsize=(6,3.8))
dias_region.plot(kind="bar",color="#205000",edgecolor="yellow",ax=ax)
ax.set_title("Dias de venta por region")
ax.set_xlabel("Region")
ax.set_ylabel("Dias registrados")
ax.set_ylim(0,200)
ax.tick_params(axis="x",rotation=45)
fig.tight_layout()
fig.savefig("figuras/barras_dias_region.png",dpi=150,bbox_inches="tight",facecolor="white")

#barras de dias por sucursal (horizontales)
fig, ax =plt.subplots(figsize=(6,3.8))
dias_sucursal.sort_values().plot(kind="barh",color="#205000",edgecolor="yellow",ax=ax)
ax.set_title("Dias de venta por sucursal")
ax.set_xlabel("Dias registrados")
ax.set_ylabel("Sucursal")
ax.set_xlim(0,60)
fig.tight_layout()
fig.savefig("figuras/barras_dias_sucursal.png",dpi=150,bbox_inches="tight",facecolor="white")

#volumen por region y sucursal
vol_region=ventas.groupby("region")["ventas"].sum()
vol_sucursal=ventas.groupby("sucursal")["ventas"].sum()
media_region=vol_region/dias_region
media_sucursal=vol_sucursal/dias_sucursal

#separador de miles
miles=FuncFormatter(lambda x,pos: f"{x:,.0f}")

#barras de volumen por region
fig, ax =plt.subplots(figsize=(6,3.8))
vol_region.plot(kind="bar",color="#205000",edgecolor="yellow",ax=ax)
ax.set_title("Ventas totales por region")
ax.set_xlabel("Region")
ax.set_ylabel("Ventas (USD)")
ax.set_ylim(bottom=0)
ax.yaxis.set_major_formatter(miles)
ax.tick_params(axis="x",rotation=45)
fig.tight_layout()
fig.savefig("figuras/barras_volumen_region.png",dpi=150,bbox_inches="tight",facecolor="white")

#barras de volumen por sucursal (horizontales y ordenadas)
fig, ax =plt.subplots(figsize=(6,3.8))
vol_sucursal.sort_values().plot(kind="barh",color="#205000",edgecolor="yellow",ax=ax)
ax.set_title("Ventas totales por sucursal")
ax.set_xlabel("Ventas (USD)")
ax.set_ylabel("Sucursal")
ax.set_xlim(left=0)
ax.xaxis.set_major_formatter(miles)
fig.tight_layout()
fig.savefig("figuras/barras_volumen_sucursal.png",dpi=150,bbox_inches="tight",facecolor="white")

#pastel de region
fig, ax =plt.subplots(figsize=(5,4))
dias_region.plot(kind="pie",autopct="%.1f%%",startangle=90,ax=ax)
ax.set_ylabel("")
ax.set_title("Proporcion de dias por region")
fig.tight_layout()
fig.savefig("figuras/pastel_dias_region.png",dpi=150,bbox_inches="tight",facecolor="white")

#pastel de sucursal (por volumen)
fig, ax =plt.subplots(figsize=(5,4))
vol_sucursal.plot(kind="pie",autopct="%.1f%%",startangle=90,ax=ax)
ax.set_ylabel("")
ax.set_title("Participacion en ventas por sucursal")
fig.tight_layout()
fig.savefig("figuras/pastel_volumen_sucursal.png",dpi=150,bbox_inches="tight",facecolor="white")

#tablas de referencia
print(pd.DataFrame({"dias":dias_region,"ventas":vol_region,"media_dia":media_region}))
print(pd.DataFrame({"dias":dias_sucursal,"ventas":vol_sucursal,"media_dia":media_sucursal}))
print("Listo: revisa los graficos en figuras/")