import matplotlib.pyplot as plt
import seaborn as sns
tips = sns.load_dataset("tips")
plt.figure(figsize=(8,5))
plt.scatter(tips["total_bill"], tips["tip"], alpha=0.6)
plt.title("Total Bill vs Tip (Matplotlib)")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()
# SEABORN:
import seaborn as sns
import matplotlib.pyplot as plt
tips = sns.load_dataset("tips")
plt.figure(figsize=(8,5))
sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time")
plt.title("Total Bill vs Tip (Seaborn)")
plt.show()
# PLOTLY EXPRESS:
import plotly.express as px
import seaborn as sns
tips = sns.load_dataset("tips")
fig = px.scatter(tips,
x="total_bill",
y="tip",
color="time",
title="Total Bill vs Tip (Plotly)")
fig.show()
# BOKEH:
from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource
import seaborn as sns
tips = sns.load_dataset("tips")
source = ColumnDataSource(tips)
p = figure(title="Total Bill vs Tip (Bokeh)",
x_axis_label="Total Bill",
y_axis_label="Tip")
p.circle("total_bill", "tip", source=source, size=8, alpha=0.6)
show(p)
# ALTAIR:
import altair as alt
import seaborn as sns
alt.renderers.enable("browser")
tips = sns.load_dataset("tips")
chart = alt.Chart(tips).mark_circle(size=60).encode(
x="total_bill",
y="tip",
color="time",
tooltip=["total_bill", "tip", "time"]
).interactive()
chart.show()