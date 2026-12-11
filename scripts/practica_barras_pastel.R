%load_ext rpy2.ipython
%%R
install.packages(c("ggplot2","dplyr"),repos="https://cloud.r-project.org")
library(ggplot2)
library(dplyr)

dir.create("figuras", showWarnings=FALSE)

ventas <- read.csv("data/ventas_diarias.csv")

#frecuencia
dias_region <- ventas |> count(region)
dias_sucursal <- ventas |> count(sucursal)

print(dias_region |> mutate(prop=round(n/sum(n),3)))
print(dias_sucursal |> mutate(prop=round(n/sum(n),3)))
print(c(sum(dias_region$n), sum(dias_sucursal$n)))  #deben dar 280

#barras de dias por region
ggplot(dias_region, aes(x=region, y=n)) +
  geom_col(fill="#205000", color="yellow") +
  labs(title="Dias de venta por region", x="Region", y="Dias registrados") +
  ylim(0,200)
ggsave("figuras/barras_dias_region.png", width=6, height=3.8, dpi=150, bg="white")

#barras de dias por sucursal (horizontales y ordenadas)
ggplot(dias_sucursal, aes(x=n, y=reorder(sucursal, n))) +
  geom_col(fill="#205000", color="yellow") +
  labs(title="Dias de venta por sucursal", x="Dias registrados", y="Sucursal") +
  xlim(0,60)
ggsave("figuras/barras_dias_sucursal.png", width=6, height=3.8, dpi=150, bg="white")

#volumen y venta media por dia
vol_region <- ventas |> group_by(region) |> summarise(total=sum(ventas))
vol_sucursal <- ventas |> group_by(sucursal) |> summarise(total=sum(ventas))

media_region <- vol_region |> left_join(dias_region, by="region") |> mutate(media_dia=total/n)
media_sucursal <- vol_sucursal |> left_join(dias_sucursal, by="sucursal") |> mutate(media_dia=total/n)

#barras de volumen por region
ggplot(vol_region, aes(x=region, y=total)) +
  geom_col(fill="#205000", color="yellow") +
  labs(title="Ventas totales por region", x="Region", y="Ventas (USD)") +
  scale_y_continuous(labels=scales::comma, limits=c(0,NA))
ggsave("figuras/barras_volumen_region.png", width=6, height=3.8, dpi=150, bg="white")

#barras de volumen por sucursal (horizontales y ordenadas)
ggplot(vol_sucursal, aes(x=total, y=reorder(sucursal, total))) +
  geom_col(fill="#205000", color="yellow") +
  labs(title="Ventas totales por sucursal", x="Ventas (USD)", y="Sucursal") +
  scale_x_continuous(labels=scales::comma, limits=c(0,NA))
ggsave("figuras/barras_volumen_sucursal.png", width=6, height=3.8, dpi=150, bg="white")

#pastel de region (dias)
ggplot(dias_region, aes(x="", y=n, fill=region)) +
  geom_col(width=1) +
  coord_polar("y", start=0) +
  geom_text(aes(label=scales::percent(n/sum(n), accuracy=0.1)),
            position=position_stack(vjust=0.5)) +
  labs(title="Proporcion de dias por region", fill="Region") +
  theme_void()
ggsave("figuras/pastel_dias_region.png", width=5, height=4, dpi=150, bg="white")

#pastel de sucursal (volumen)
ggplot(vol_sucursal, aes(x="", y=total, fill=sucursal)) +
  geom_col(width=1) +
  coord_polar("y", start=0) +
  geom_text(aes(label=scales::percent(total/sum(total), accuracy=0.1)),
            position=position_stack(vjust=0.5)) +
  labs(title="Participacion en ventas por sucursal", fill="Sucursal") +
  theme_void()
ggsave("figuras/pastel_volumen_sucursal.png", width=5, height=4, dpi=150, bg="white")

#tablas de referencia
print(media_region)
print(media_sucursal)
print("Listo: revisa los graficos en figuras/")