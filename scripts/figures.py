# scripts/figures.py
# Makes every figure used on the site and saves it in visuals/
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px
import folium

GREY, MID, INK, ACCENT = "#c8c8c8", "#8c8c8c", "#222222", "#c0392b"
PAGE = "#f3f4f6"  # same background as the website, so the charts sit on the page without a white box
SOURCE = "Source: USGS Earthquake Catalog and NOAA NCEI Significant Earthquake Database, 1970-2025"
plt.rcParams.update({"font.size": 11, "axes.grid": False, "figure.facecolor": PAGE,
                     "axes.facecolor": PAGE, "savefig.facecolor": PAGE})
os.makedirs("visuals", exist_ok=True)

usgs = pd.read_csv(os.path.join("data", "usgs_clean.csv"))
eq = pd.read_csv(os.path.join("data", "earthquakes_merged.csv"))
known = eq.dropna(subset=["deaths"]).copy()
known["depth_group"] = pd.cut(known["depth_km"], bins=[-1, 30, 70, 700],
                              labels=["Shallow (≤ 30 km)", "Intermediate (30-70 km)", "Deep (> 70 km)"])


def clean_axes(ax, sides=("top", "right")):
    for side in sides:
        ax.spines[side].set_visible(False)


def save(fig, name):
    fig.savefig(os.path.join("visuals", name), dpi=200, bbox_inches="tight")
    plt.close(fig)


# Figure 1 (relationship): deaths versus magnitude, the 6 February 2023 earthquake highlighted
rho = known["magnitude"].corr(known["deaths"], method="spearman")
turkey = known[(known["year"] == 2023) & (known["deaths"] == known.loc[known["year"] == 2023, "deaths"].max())]
fig, ax = plt.subplots(figsize=(9, 5.5))
ax.scatter(known["magnitude"], known["deaths"], s=14, alpha=0.6, color=MID)
ax.scatter(turkey["magnitude"], turkey["deaths"], s=60, color=ACCENT, zorder=3)
ax.annotate("Türkiye and Syria, 6 Feb 2023\nM 7.8, 56,697 deaths", (turkey["magnitude"].iloc[0], turkey["deaths"].iloc[0]),
            xytext=(-130, 10), textcoords="offset points", color=ACCENT, fontsize=10,
            arrowprops=dict(arrowstyle="-", color=ACCENT))
ax.set_yscale("log")
ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
ax.set_xlabel("Magnitude")
ax.set_ylabel("Deaths (log scale)")
clean_axes(ax)
ax.set_title("A stronger earthquake is not always a deadlier one", loc="left", fontweight="bold", pad=40)
ax.text(0, 1.03, f"Deaths per earthquake that killed at least one person, magnitude 6+, 1970-2025\n"
        f"{len(known)} earthquakes; Spearman's ρ = {rho:.2f}", transform=ax.transAxes, color=INK, fontsize=10)
ax.text(0, -0.15, SOURCE, transform=ax.transAxes, fontsize=8, color="grey")
save(fig, "fig1_deaths_vs_magnitude.png")

# Figure 2 (category comparison): similar magnitude, median deaths by depth
similar = known[(known["magnitude"] >= 6.5) & (known["magnitude"] < 7.0)]
tab = similar.groupby("depth_group", observed=False)["deaths"].agg(["median", "count"])
labels = [s.replace(" (", "\n(") for s in tab.index.astype(str)]
colors = [ACCENT if i == 0 else GREY for i in range(len(tab))]
fig, ax = plt.subplots(figsize=(8, 3.6))
bars = ax.bar(labels, tab["median"], color=colors, width=0.55)
ax.bar_label(bars, labels=[f"{m:g}  (n = {n})" for m, n in zip(tab["median"], tab["count"])],
             padding=3, color=INK)
clean_axes(ax, ("top", "right", "left"))
ax.set_yticks([])
ax.set_ylim(0, tab["median"].max() * 1.2)
ax.set_title("Among similar earthquakes, shallow ones kill the most", loc="left", fontweight="bold", pad=28)
ax.text(0, 1.03, "Median deaths per earthquake, magnitude 6.5 to 6.9, by depth, 1970-2025",
        transform=ax.transAxes, color=INK, fontsize=10)
ax.text(0, -0.36, SOURCE, transform=ax.transAxes, fontsize=8, color="grey")
save(fig, "fig2_deaths_by_depth.png")

# Figure 3 (distribution): magnitude histogram, the rare magnitude 8+ earthquakes highlighted
bins = np.round(np.arange(6.0, 9.3, 0.1), 1)
counts, edges = np.histogram(usgs["magnitude"], bins=bins)
big = (usgs["magnitude"] >= 8).sum()
fig, ax = plt.subplots(figsize=(9, 5))
ax.bar(edges[:-1], counts, width=0.09, align="edge",
       color=[ACCENT if e >= 7.95 else GREY for e in edges[:-1]])
ax.annotate(f"Magnitude 8 or more:\nonly {big} earthquakes ({big / len(usgs):.1%})", xy=(8.3, 15), xytext=(8.0, 250),
            color=ACCENT, fontsize=10, arrowprops=dict(arrowstyle="-", color=ACCENT))
ax.set_xlabel("Magnitude")
ax.set_ylabel("Number of earthquakes")
clean_axes(ax)
ax.set_title("Big earthquakes are rare", loc="left", fontweight="bold", pad=28)
ax.text(0, 1.03, f"Number of magnitude 6+ earthquakes by magnitude (bins of 0.1), 1970-2025, {len(usgs):,} earthquakes",
        transform=ax.transAxes, color=INK, fontsize=10)
ax.text(0, -0.17, "Source: USGS Earthquake Catalog, 1970-2025", transform=ax.transAxes, fontsize=8, color="grey")
save(fig, "fig3_magnitude_distribution.png")

# Figure 4 (trend over time): magnitude 6+ earthquakes per year, the old-scale years marked
per_year = usgs.groupby("year").size()
typical = per_year.loc[1983:].median()
fig, ax = plt.subplots(figsize=(9, 5))
ax.axvspan(1972.5, 1982.5, color="#f2f2f2")
ax.plot(per_year.index, per_year.values, color=INK, linewidth=1.5)
ax.axhline(typical, color=ACCENT, linewidth=1, linestyle="--")
ax.text(1973, typical + 4, f"median since 1983:\n{typical:.0f} per year", color=ACCENT, va="bottom", fontsize=9)
ax.text(1973, 15, "1973-1982: most magnitudes were\nmeasured on older scales (mb, Ms),\nso these years count fewer events",
        fontsize=9, color="grey")
ax.set_ylim(0, per_year.max() * 1.15)
ax.set_xlabel("Year")
ax.set_ylabel("Earthquakes of magnitude 6+")
clean_axes(ax)
ax.set_title(f"About {round(typical, -1):.0f} magnitude 6+ earthquakes strike every year", loc="left", fontweight="bold", pad=28)
ax.text(0, 1.03, "Number of magnitude 6+ earthquakes per year, 1970-2025", transform=ax.transAxes, color=INK, fontsize=10)
ax.text(0, -0.17, "Source: USGS Earthquake Catalog, 1970-2025", transform=ax.transAxes, fontsize=8, color="grey")
save(fig, "fig4_earthquakes_per_year.png")

# Figure 7 (question 2): share of shallow, intermediate and deep earthquakes in each magnitude band
usgs["depth_group"] = pd.cut(usgs["depth_km"], bins=[-1, 30, 70, 700], labels=["Shallow", "Intermediate", "Deep"])
usgs["band"] = pd.cut(usgs["magnitude"], bins=[6, 6.5, 7, 7.5, 8, 10], right=False,
                      labels=["6.0-6.4", "6.5-6.9", "7.0-7.4", "7.5-7.9", "8.0+"])
share = pd.crosstab(usgs["band"], usgs["depth_group"], normalize="index") * 100
n_band = usgs["band"].value_counts().reindex(share.index)
rho_md = usgs["magnitude"].corr(usgs["depth_km"], method="spearman")
fig, ax = plt.subplots(figsize=(9, 4.6))
left = np.zeros(len(share))
for group, color in zip(share.columns, [ACCENT, MID, GREY]):
    ax.barh(share.index.astype(str), share[group], left=left, color=color, height=0.6, edgecolor=PAGE)
    for y, (x0, w) in enumerate(zip(left, share[group])):
        if w >= 8:
            ax.text(x0 + w / 2, y, f"{w:.0f}%", ha="center", va="center", fontsize=9,
                    color="white" if group == "Shallow" else INK)
    left += share[group].values
for y, n in enumerate(n_band):
    ax.text(101, y, f"n = {n:,}", va="center", fontsize=9, color="grey")
first = share.iloc[0].cumsum() - share.iloc[0] / 2
for x, group, color in zip(first, share.columns, [ACCENT, "#6e6e6e", "#9a9a9a"]):
    ax.text(x, -0.5, group, color=color, fontsize=10, fontweight="bold", ha="center", va="bottom")
ax.invert_yaxis()
ax.set_xlim(0, 100)
ax.set_xticks([])
ax.set_ylabel("Magnitude")
clean_axes(ax, ("top", "right", "bottom"))
ax.set_title("About half of strong earthquakes are shallow, whatever their magnitude", loc="left",
             fontweight="bold", pad=56)
ax.text(0, 1.04, f"Share of magnitude 6+ earthquakes by depth group, 1970-2025, {len(usgs):,} earthquakes\n"
        f"Magnitude and depth are almost unrelated: Spearman's ρ = {rho_md:.2f}",
        transform=ax.transAxes, color=INK, fontsize=10, va="bottom")
ax.text(0, -0.1, "Source: USGS Earthquake Catalog, 1970-2025. Shallow ≤ 30 km, intermediate 30-70 km, deep > 70 km.",
        transform=ax.transAxes, fontsize=8, color="grey")
save(fig, "fig7_depth_by_magnitude.png")

# Figure 5 (interactive): deaths versus magnitude, one panel per depth group, hover for details
top20 = known.nlargest(20, "deaths")
n_shallow = (top20["depth_km"] <= 30).sum()
plot_df = known.assign(location=known["locationName"].str.title(), country=known["country"].str.title())
fig = px.scatter(plot_df, x="magnitude", y="deaths", color="depth_group", facet_col="depth_group", log_y=True,
                 color_discrete_map={"Shallow (≤ 30 km)": ACCENT, "Intermediate (30-70 km)": MID,
                                     "Deep (> 70 km)": MID},
                 category_orders={"depth_group": list(known["depth_group"].cat.categories)},
                 hover_name="location",
                 hover_data={"country": True, "year": True, "magnitude": ":.1f", "depth_km": ":.0f",
                             "deaths": ":,.0f", "depth_group": False},
                 labels={"magnitude": "Magnitude", "deaths": "Deaths (log scale)", "depth_km": "Depth (km)",
                         "country": "Country", "year": "Year", "depth_group": "Depth"},
                 title=f"{n_shallow} of the 20 deadliest earthquakes were shallow (hover over a point for details)")
fig.for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1], font=dict(size=13)))
fig.update_traces(marker=dict(size=7, opacity=0.7))
fig.update_layout(template="simple_white", showlegend=False, height=480, paper_bgcolor=PAGE, plot_bgcolor=PAGE)
fig.update_yaxes(dtick=1, tickformat=",")
fig.write_html(os.path.join("visuals", "fig5_interactive.html"), include_plotlyjs="cdn",
               config={"displayModeBar": False})

# Figure 6 (advanced): world map of every magnitude 6+ earthquake, deadly ones highlighted
m = folium.Map(location=[10, 0], zoom_start=2, zoom_snap=0.1, tiles=None,
               max_bounds=True, min_lat=-85, max_lat=85, min_lon=-180, max_lon=180)
folium.TileLayer(
    tiles="https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
    attr="Tiles &copy; Esri", no_wrap=True, min_zoom=1).add_to(m)
for lat, lon in zip(usgs["latitude"], usgs["longitude"]):
    folium.CircleMarker([lat, lon], radius=1.5, color="#9a9a9a", weight=0, fill=True, fill_opacity=0.5).add_to(m)
for _, r in known.sort_values("deaths").iterrows():
    folium.CircleMarker(
        [r["latitude"], r["longitude"]], radius=2 + 2.5 * np.log10(r["deaths"]),
        color=ACCENT, weight=1, fill=True, fill_opacity=0.6,
        tooltip=f"{str(r['locationName']).title()}: {r['deaths']:,.0f} deaths",
        popup=folium.Popup(f"<b>{str(r['locationName']).title()}</b><br>Year: {r['year']}<br>"
                           f"Magnitude: {r['magnitude']:.1f}<br>Depth: {r['depth_km']:.0f} km<br>"
                           f"Deaths: {r['deaths']:,.0f}", max_width=250),
    ).add_to(m)
m.get_root().html.add_child(folium.Element(
    '<div style="position:fixed;bottom:20px;left:20px;z-index:9999;background:white;padding:8px 12px;'
    'border:1px solid #ccc;font:13px sans-serif">'
    '<span style="color:#9a9a9a">&#9679;</span> every magnitude 6+ earthquake, 1970-2025<br>'
    '<span style="color:#c0392b">&#9679;</span> killed at least one person (circle size grows with the log of deaths)<br>'
    '<span style="color:#777;font-size:11px">Source: USGS Earthquake Catalog and NOAA NCEI, 1970-2025</span></div>'))
m.save(os.path.join("visuals", "fig6_map.html"))

print("Saved 5 PNG figures, 1 interactive chart and 1 map in visuals/")
