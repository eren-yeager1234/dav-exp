data(mtcars)
plot(mtcars$hp, mtcars$mpg,
main = "MPG vs Horsepower (Base R)",
xlab = "Horsepower",
ylab = "Miles Per Gallon",
col = "blue",
pch = 19)
# GGPLOT2:
library(ggplot2)
p <- ggplot(mtcars, aes(x = hp, y = mpg)) +
geom_point(color = "darkred") +
labs(title = "MPG vs Horsepower (ggplot2)",
x = "Horsepower",
y = "Miles Per Gallon") +
theme_minimal()
ggsave("r2.png", plot = p, width = 6, height = 4)
# PLOTLY:
library(plotly)
p <- plotly::plot_ly(mtcars,
x = ~hp,
y = ~mpg,
type = "scatter",
mode = "markers") %>%
plotly::layout(title = "MPG vs Horsepower (Plotly)",
xaxis = list(title = "Horsepower"),
yaxis = list(title = "Miles Per Gallon"))
print(p)
# LATTICE:
library(lattice)
print(xyplot(mpg ~ hp,
data = mtcars,
main = "MPG vs Horsepower (Lattice)",
xlab = "Horsepower",
ylab = "Miles Per Gallon",
col = "purple"))
# HIGHCHARTER:
library(highcharter)
data_scatter <- data.frame(x = mtcars$hp, y = mtcars$mpg)
hc <- highchart() %>%
hc_chart(type = "scatter") %>%
hc_title(text = "MPG vs Horsepower (Highcharter)") %>%
hc_xAxis(title = list(text = "Horsepower")) %>%
hc_yAxis(title = list(text = "Miles Per Gallon")) %>%
hc_add_series(data = data_scatter,
type = "scatter",
hcaes(x = x, y = y))
print(hc)