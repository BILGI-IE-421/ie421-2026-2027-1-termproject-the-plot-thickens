# AI usage statement

List every use of an AI assistant (ChatGPT, Claude, Copilot, Gemini, etc.) in this project. Every member must be able to explain all submitted code and figures.

| Date | Tool | Task (what you asked) | Where it is used (file/section) | What you verified and how |
|---|---|---|---|---|
| 2026-11-18 | Claude | We asked for help deciding which earthquakes and years to include in our datasets. | `scripts/download_data.py` | We downloaded the data in Colab and checked the number of rows and columns. |
| 2026-11-18 | Claude | We asked how to clean the datasets, organize the dates, remove non-earthquake events and handle missing death values. | `scripts/preprocess.py` | We ran the code and checked the data after cleaning. USGS decreased from 7,823 to 7,753 records. |
| 2026-11-18 | Claude | We asked how to combine USGS and NOAA because the datasets have different IDs. | `scripts/preprocess.py` | We checked the matching process and investigated why some NOAA earthquakes had no match. |
| 2026-11-18 | Claude | We asked for help checking the matching code and removing repeated earthquake records. | `scripts/preprocess.py` | We ran the updated code and checked that the final 1,322 matched records had no duplicate IDs. |
| 2026-11-18 | Claude | We asked for ideas to analyze magnitude, depth and deaths, including which statistical methods to use. | `scripts/eda.ipynb` | We ran the notebook and checked the results, tables and graphs. |
| 2026-11-18 | Claude | We asked whether the default depth values in USGS could affect our results. | `scripts/eda.ipynb` | We repeated the analysis without the default depths of 10 and 33 km and compared the results. |
| 2026-11-18 | Claude | We asked for help creating the first two graphs and choosing suitable titles and labels. | `scripts/figures.py`, `visuals/` | We compared the values shown in the graphs with our EDA results. |
| 2026-11-18 | Claude | We asked for help preparing the data card and writing the first explanations for our website. | `data/README.md`, `index.html` | We reviewed the text and checked the numbers using our analysis results. |
| 2026-12-01 | Claude | We asked for help creating four more visualizations and improving the colors and appearance of the first two graphs. | `scripts/figures.py`, `visuals/` | We ran the code in Colab and compared the graphs with our data. |
| 2026-12-01 | Claude | We asked how to fix the background and display problems in our interactive world map. | `visuals/fig6_map.html` | We opened the map and checked the earthquake locations and pop-up information. |
| 2026-12-01 | Claude | We asked for suggestions to organize our website and connect the graphs into one clear story. | `index.html` | We reviewed the order of the sections and checked that the explanations matched our findings. |
| 2026-12-01 | Claude | We asked for help improving our conclusion and limitations. | `index.html` | We revised the text and checked that our conclusions were supported by the analysis. |
| 2026-12-06 | Claude | We asked for help improving the website layout based on our instructor's feedback and presenting the project as one connected story. | `index.html` | We reviewed the updated layout and checked that the sections followed a clear order. |
| 2026-12-06 | Claude | We asked for help updating the colors and making the charts and tables easier to read. | `index.html`, `scripts/figures.py`, `visuals/` | We checked the updated colors, chart labels and overall readability. |
| 2026-12-06 | ChatGPT | We asked for help making our AI usage statement clearer and easier to understand in English. | `AI_USAGE.md` | We compared the rewritten explanations with our previous records and reviewed the wording. |
