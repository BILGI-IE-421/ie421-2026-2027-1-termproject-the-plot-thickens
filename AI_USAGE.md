# AI usage statement

List every use of an AI assistant (ChatGPT, Claude, Copilot, Gemini, etc.) in this project. Every member must be able to explain all submitted code and figures.

| Date | Tool | Task (what you asked) | Where it is used (file/section) | What you verified and how |
|---|---|---|---|---|
| 2026-11-18 | Claude | Helped us choose the years and magnitude range for our earthquake data. | `scripts/download_data.py` | We downloaded both datasets in Colab and checked their sizes. |
| 2026-11-18 | Claude | Helped with cleaning the datasets, organizing dates and handling missing values. | `scripts/preprocess.py` | We ran the code and checked the results. USGS went from 7,823 to 7,753 records. |
| 2026-11-18 | Claude | Suggested matching the USGS and NOAA datasets using time and location since they have no common ID. | `scripts/preprocess.py` | We checked the matches and looked at why some NOAA records were not matched. |
| 2026-11-18 | Claude | Reviewed the matching code and suggested removing duplicate earthquake records. | `scripts/preprocess.py` | We ran the code again and checked that the 1,322 matched records had no duplicate IDs. |
| 2026-11-18 | Claude | Suggested methods for comparing earthquake magnitude, depth and deaths. | `scripts/eda.ipynb` | We ran the notebook and checked the tables and results. |
| 2026-11-18 | Claude | Suggested checking whether default depth values could affect our findings. | `scripts/eda.ipynb` | We repeated the analysis without the 10 km and 33 km default depths and compared the results. |
| 2026-11-18 | Claude | Helped create the first two figures and improve their titles and labels. | `scripts/figures.py`, `visuals/` | We compared the figures with our EDA results. |
| 2026-11-18 | Claude | Helped with the first version of our data card and website explanations. | `data/README.md`, `index.html` | We edited the text and checked the numbers against our analysis. |
| 2026-12-01 | Claude | Helped create four additional figures and improve the appearance of the existing ones. | `scripts/figures.py`, `visuals/` | We ran the code in Colab and checked the graphs against our data. |
| 2026-12-01 | Claude | Suggested a solution for the map background and display problems. | `visuals/fig6_map.html` | We opened the map and checked the locations and pop-ups. |
| 2026-12-01 | Claude | Gave suggestions for organizing the website and connecting the figures into a clearer story. | `index.html` | We chose the order of the sections and checked the explanations. |
| 2026-12-01 | Claude | Helped review the conclusion and limitations. | `index.html` | We edited the text and checked that it matched our findings. |
| 2026-12-06 | Claude | Suggested layout changes based on our instructor's feedback. | `index.html` | We reviewed the page and checked the order of the sections. |
| 2026-12-06 | Claude | Helped adjust the colors and improve the readability of charts and tables. | `index.html`, `scripts/figures.py`, `visuals/` | We checked the colors, labels and overall appearance. |
| 2026-12-06 | ChatGPT | Helped us simplify the wording of our AI usage table. | `AI_USAGE.md` | We compared the revised text with our earlier records. |
| 2026-12-08 | Claude | Helped apply the final feedback to our figures, including a new depth chart, depth panels, red highlights and map improvements. | `scripts/figures.py`, `visuals/`, `README.md` | We regenerated all seven figures and compared the counts, percentages and medians with our EDA results. |
| 2026-12-08 | Claude | Suggested a new website layout, section headings and which findings to include. It also helped us check the text against the data. | `index.html` | We wrote the explanations, takeaways, EDA table and limitations ourselves, then reviewed the wording and numbers. |
