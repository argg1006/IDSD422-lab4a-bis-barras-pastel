# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** ___/___/2026

## Resumen ejecutivo

Se compararon dos formas de contar las ventas: por **días** registrados y por **dólares** vendidos. Sierra tiene más días (168 frente a 112) y más ventas totales (US$ 266,792 frente a US$ 247,784), pero **Costa vende más por día** (US$ 2,212.4 frente a US$ 1,588.0). Para comparar regiones conviene usar la venta media por día, no los días ni el total.

## 1. Tablas de frecuencia

### Por región

| Región | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Sierra | 168 | 0.600 |
| Costa | 112 | 0.400 |
| **Total** | **280** | **1.000** |

### Por sucursal

| Sucursal | Frecuencia absoluta | Frecuencia relativa |
|---|---:|---:|
| Quito Norte | 56 | 0.200 |
| Quito Sur | 56 | 0.200 |
| Guayaquil Centro | 56 | 0.200 |
| Guayaquil Norte | 56 | 0.200 |
| Cuenca | 56 | 0.200 |
| **Total** | **280** | **1.000** |

Las absolutas suman 280 y las relativas 1.0. La frecuencia de días mide cuántos registros hay en cada categoría (base: días). No mide cuánto se vendió: un día de venta alta y uno de venta baja cuentan igual.

## 2. Barras de días

![Figura 1. Días de venta registrados por región](figuras/barras_dias_region.png)

Sierra registra 168 días (60.0 %) y Costa 112 (40.0 %); la diferencia se ve de un vistazo. Tiene título, eje con unidades ("Días registrados") y escala desde cero.

![Figura 2. Días de venta registrados por sucursal](figuras/barras_dias_sucursal.png)

Las cinco sucursales tienen 56 días (20.0 % cada una): la cobertura es pareja. Barras horizontales, con título, eje con unidades y escala desde cero.

## 3. Días vs. volumen

| Región | Días | % días | Ventas (USD) | % volumen | Venta media por día |
|---|---:|---:|---:|---:|---:|
| Sierra | 168 | 60.0 | 266,792 | 51.8 | 1,588.0 |
| Costa | 112 | 40.0 | 247,784 | 48.2 | 2,212.4 |
| **Total** | **280** | **100.0** | **514,576** | **100.0** | **1,837.8** |

Sierra tiene más días (168 frente a 112; base: días). Costa vende más por día (US$ 2,212.4 frente a US$ 1,588.0, 39.3 % más; base: dólares). No coincide porque el total es días × venta media: Sierra tiene 3 sucursales y Costa 2, así que Sierra compensa su menor venta media con más días.

## 4. Barras de volumen

![Figura 3. Ventas totales por región (USD)](figuras/barras_volumen_region.png)

Sierra suma US$ 266,792 (51.8 %) y Costa US$ 247,784 (48.2 %); Sierra vende US$ 19,008 más en total. Tiene título, eje "Ventas (USD)" con separador de miles y escala desde cero.

![Figura 4. Ventas totales por sucursal (USD)](figuras/barras_volumen_sucursal.png)

Guayaquil Centro lidera con US$ 130,917 (25.4 %) y Cuenca es la menor con US$ 72,471 (14.1 %). Las sucursales están ordenadas por magnitud para ver quién vende más, y son horizontales porque los nombres son largos.

## 5. Pasteles

![Figura 5. Proporción de días por región](figuras/pastel_dias_region.png)

- **Pastel por región:** muestra 60.0 % Sierra y 40.0 % Costa (base: días). Con solo 2 categorías se lee bien, pero es el mismo dato de la Figura 1 en otro formato: no aporta nada nuevo frente a las barras.

![Figura 6. Participación en ventas por sucursal (USD)](figuras/pastel_volumen_sucursal.png)

- **Pastel por sucursal:** con 5 categorías no permite comparar bien (base: dólares). Guayaquil Centro (25.4 %) y Guayaquil Norte (22.7 %) difieren solo 2.7 puntos y sus porciones casi se ven iguales. En su lugar usaría las barras horizontales ordenadas de la Figura 4.

## 6. Interpretación para gerencia

**Costa vende más por día** (US$ 2,212.4 frente a US$ 1,588.0; base: dólares por día), pero **Sierra tiene más días** (168 frente a 112; base: días) y por eso también más ventas totales. No coinciden porque Sierra tiene 3 sucursales y Costa 2. Gerencia debería comparar las regiones con la venta media por día y revisar las sucursales de menor venta diaria: Cuenca (US$ 1,294.1) y Quito Sur (US$ 1,531.9).