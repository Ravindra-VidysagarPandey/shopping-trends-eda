# Shopping Trends: Exploratory Analysis
Exploratory analysis of a 3,900+ row shopping dataset, looking at spending and purchase patterns across customer demographics, product categories, seasonality, discounts, and subscriptions.
## Questions explored
- How does purchase amount vary across age groups and genders?
- Which product categories contribute most to sales?
- How do season, discounts, promo codes, and subscription status relate to purchase behavior?
## Current observations
The notebook reports broadly similar average spending across age groups and genders, concentration of revenue in a few categories, and seasonal differences in purchase behavior. Treat these as descriptive patterns: the dataset and analysis do not establish causal effects.
## Repository contents
- `main.ipynb` — analysis and visualizations
- `data/` — dataset files
- `visuals/` — exported charts
- `requirements.txt` — Python dependencies
- `env_check.py` — environment check helper
## Run locally
```bash
git clone https://github.com/ravindra-vs-pandey/shopping-trends-eda.git
cd shopping-trends-eda
python -m pip install -r requirements.txt
jupyter notebook main.ipynb
```
Review the notebook for the exact preprocessing and chart definitions before relying on individual results.
