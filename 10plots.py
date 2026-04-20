import seaborn as sns
tips = sns.load_dataset("tips")
tips['total_bill'] = tips['total_bill'].astype(float)
tips['tip'] = tips['tip'].astype(float)
# Matplotlib Scatter Plot
import matplotlib.pyplot as plt
plt.figure(figsize=(6,4))
plt.scatter(tips['total_bill'], tips['tip'], color='red', alpha=0.6)
plt.title("Matplotlib Scatter")
plt.xlabel("Total Bill")
plt.ylabel("Tip")
plt.show()
# Matplotlib Histogram
plt.figure(figsize=(6,4))
plt.hist(tips['total_bill'], bins=15, color='purple', alpha=0.7)
plt.title("Matplotlib Histogram")
plt.xlabel("Total Bill")
plt.ylabel("Count")
plt.show()
# Seaborn Scatter Plot
plt.figure(figsize=(6,4))
sns.scatterplot(data=tips, x='total_bill', y='tip', hue='time')
plt.title("Seaborn Scatter")
plt.show()
# Seaborn Boxplot
plt.figure(figsize=(6,4))
sns.boxplot(data=tips, x='day', y='total_bill', hue='sex')
plt.title("Seaborn Boxplot")
plt.show()
# Seaborn Heatmap
numeric_cols = tips.select_dtypes(include='number')
corr = numeric_cols.corr()
plt.figure(figsize=(6,4))
sns.heatmap(corr, annot=True, cmap='coolwarm')
plt.title("Seaborn Heatmap")
plt.show()
# Plotly Express Scatter
import plotly.express as px
fig = px.scatter(
tips,
x='total_bill',
y='tip',
color='time',
title="Plotly Scatter"
)
fig.write_html("plotly_scatter.html")
print("Plot saved as plotly_scatter.html")
# Plotly Express Histogram
fig = px.histogram(
tips,
x='total_bill',
nbins=20,
color='sex',
title="Plotly Histogram"
)
fig.show()
# Bokeh Scatter
from bokeh.plotting import figure, show
from bokeh.models import ColumnDataSource
from bokeh.transform import factor_cmap
from bokeh.palettes import Spectral6
source = ColumnDataSource(tips)
p = figure(
title="Bokeh Scatter",
x_axis_label="Total Bill",
y_axis_label="Tip",
width=600,
height=400
)
p.scatter(
'total_bill',
'tip',
source=source,
size=8,
alpha=0.6,
color=factor_cmap('time', palette=Spectral6, factors=tips['time'].unique())
)
show(p)
# Altair Scatter with Tooltip
import altair as alt
chart = alt.Chart(tips).mark_circle(size=60).encode(
x='total_bill',
y='tip',
color='time',
tooltip=['total_bill', 'tip', 'time']
).interactive()
chart.save("altair_scatter.html")
print("Altair plot saved! Open altair_scatter.html")
# Holoviews violin plot
import holoviews as hv
import seaborn as sns
hv.extension('bokeh')
tips = sns.load_dataset("tips")
violin_male = hv.Violin(tips[tips['sex']=='Male'], kdims=['day'], vdims=['total_bill']).opts(
box_color='blue',
violin_width=0.4,
violin_alpha=0.6
)
violin_female = hv.Violin(tips[tips['sex']=='Female'], kdims=['day'], vdims=['total_bill']).opts(
box_color='pink',
violin_width=0.4,
violin_alpha=0.6
)
final_violin = (violin_male * violin_female).opts(
title="Violin Plot of Total Bill by Day",
width=600
)
hv.save(final_violin, 'holoviews_violin.html')
print("Violin plot saved! Open holoviews_violin.html in your browser.")
# Matplotlib Pie Chart
import matplotlib.pyplot as plt
time_counts = tips['time'].value_counts()
plt.figure(figsize=(6,6))
plt.pie(time_counts, labels=time_counts.index, autopct='%1.1f%%', startangle=90,
colors=['#ff9999','#66b3ff'])
plt.title("Distribution of Meals (Lunch vs Dinner)")
plt.show()
# Matplotlib Line Plot
import matplotlib.pyplot as plt
avg_tip_day = tips.groupby('day')['tip'].mean()
plt.figure(figsize=(8,5))
plt.plot(avg_tip_day.index, avg_tip_day.values, marker='o', linestyle='-', color='green')
plt.title("Average Tip by Day")
plt.xlabel("Day")
plt.ylabel("Average Tip")
plt.grid(True)
plt.show()
# Seaborn Bar Plot
import seaborn as sns
import matplotlib.pyplot as plt
plt.figure(figsize=(8,5))
sns.barplot(x='day', y='total_bill', hue='sex', data=tips, ci=None, palette='pastel')
plt.title("Average Total Bill by Day and Gender")
plt.xlabel("Day")
plt.ylabel("Total Bill")
plt.show()
# plotly express bubble chart
import plotly.express as px
fig = px.scatter(
tips,
x='total_bill',
y='tip',
size='size',
color='time',
hover_name='day',
size_max=40,
title="Bubble Chart: Total Bill vs Tip"
)
fig.write_html("bubble_chart.html")
print("Bubble chart saved as bubble_chart.html! Open in your browser")
# plotly express donut chart
import plotly.graph_objects as go
sex_counts = tips['sex'].value_counts()
fig = go.Figure(data=[go.Pie(
labels=sex_counts.index,
values=sex_counts.values,
hole=0.4,
hoverinfo='label+percent+value',
textinfo='percent'
)])
fig.update_layout(
title_text='Donut Chart of Customers by Gender',
)
fig.write_html("donut_chart.html")
print("Donut chart saved as donut_chart.html! Open in your browser")