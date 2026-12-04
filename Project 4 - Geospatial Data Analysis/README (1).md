# Geospatial Data Analysis -- Indian Regional Market Analysis

A Python-based data analytics project that explores regional market
indicators across Indian cities and visualizes potential business
expansion opportunities on an interactive map.

## Project Overview

This project analyzes regional market data to identify areas that may be
attractive for business expansion. It examines monthly search demand,
existing competitors, median annual income, lead conversion rate,
estimated customer acquisition cost, and geographical coordinates.

A weighted **Regional Opportunity Score** is calculated for each
regional record. The highest-scoring records are then shortlisted for
further investigation.

> **Important:** The opportunity score is a project-defined analytical
> indicator based on the selected dataset and weights. It is not a
> verified market forecast or a guarantee of business success.

## Objectives

-   Explore regional market indicators across Indian cities and states.
-   Clean and validate the supplied dataset.
-   Compare demand and competition across locations.
-   Examine income, lead conversion, and acquisition-cost patterns.
-   Calculate and rank regional opportunity scores.
-   Identify the three highest-scoring regional records.
-   Create an interactive map using Folium.
-   Communicate findings through charts, tables, and business
    recommendations.

## Dataset

**Input file:** `india_regional_market_v2.csv`

The supplied dataset contains **400 records and 11 columns**, covering
**10 cities across 9 states**. The initial inspection showed no missing
values and no duplicate rows.

  Column                          Description
  ------------------------------- -----------------------------------
  `RegionID`                      Regional record identifier
  `City`                          City name
  `State`                         State name
  `Latitude`                      Geographic latitude
  `Longitude`                     Geographic longitude
  `PopulationSegment`             Population segment/category
  `MonthlySearchDemand`           Monthly search-demand indicator
  `ExistingCompetitors`           Existing competitor count
  `MedianAnnualIncomeINR`         Median annual income in INR
  `LeadConversionRate`            Lead conversion rate
  `EstimatedAcquisitionCostINR`   Estimated acquisition cost in INR

The dataset's demand and income fields are used as indicators in the
analysis. The project does not directly measure actual sales revenue or
total population.

## Technology Stack

-   Python
-   Pandas
-   NumPy
-   Matplotlib
-   Seaborn
-   Folium
-   Google Colab or Jupyter Notebook

## Project Workflow

1.  **Data loading and inspection** -- load the CSV and inspect its
    dimensions, columns, data types, descriptive statistics, missing
    values, and duplicates.
2.  **Data cleaning and preprocessing** -- standardize column names,
    remove duplicate or incomplete rows if present, and validate
    coordinate ranges.
3.  **Exploratory Data Analysis (EDA)** -- analyze city-wise and
    state-wise demand, competition, income distribution, conversion
    rates, and acquisition costs.
4.  **Opportunity scoring** -- normalize the five scoring indicators and
    calculate a weighted score for each regional record.
5.  **Geospatial visualization** -- plot the records on an interactive
    India map with marker popups and opportunity categories.
6.  **Business insights** -- compare locations and shortlist the three
    highest-scoring records for further assessment.
7.  **Documentation and reporting** -- export analysis tables and
    summarize the findings.

## Regional Opportunity Score

The project uses Min-Max normalization to scale each scoring variable
between 0 and 1.

For a variable (x):

\[ x\_{norm} = `\frac{x - x_{min}}{x_{max} - x_{min}}`{=tex} \]

The score is calculated as:

\[
```{=tex}
\begin{aligned}
OpportunityScore = 100 \times (&0.30 \times Demand_{norm} \\
&+ 0.25 \times (1 - Competitors_{norm}) \\
&+ 0.15 \times Income_{norm} \\
&+ 0.20 \times Conversion_{norm} \\
&+ 0.10 \times (1 - AcquisitionCost_{norm}))
\end{aligned}
```
\]

  Indicator                      Weight Preferred direction
  ---------------------------- -------- ---------------------
  Monthly search demand             30% Higher
  Existing competitors              25% Lower
  Median annual income              15% Higher
  Lead conversion rate              20% Higher
  Estimated acquisition cost        10% Lower

The weights and score thresholds are assumptions selected for this
project. They can be adjusted based on a business's strategy and
validated market knowledge.

The map categories used in the notebook are:

-   **High opportunity:** score ≥ 70
-   **Medium opportunity:** score from 40 to below 70
-   **Low opportunity:** score \< 40

The top three records are selected by descending `OpportunityScore`.
They should be interpreted as the top-scoring records in this model, not
automatically as city-wide rankings.

## Visualizations and Outputs

The analysis notebook creates visualizations such as:

-   Top cities by total monthly search demand
-   State-wise monthly search demand
-   Average competitors by city
-   Median annual income distribution
-   Lead conversion rate distribution
-   Average acquisition cost by city
-   Top regional opportunity scores
-   State-wise average opportunity scores

The notebook can export the following files, depending on which cells
have been executed:

  --------------------------------------------------------------------------
  Output file                            Description
  -------------------------------------- -----------------------------------
  `cleaned_regional_market.csv`          Cleaned dataset

  `regional_opportunity_analysis.csv`    Dataset with opportunity scores and
                                         ranks

  `top_3_underserved_regions.csv`        Three highest-scoring regional
                                         records

  `final_business_analysis.csv`          Business analysis dataset

  `top_3_business_recommendations.csv`   Top-three recommendation records

  `India_Regional_Market_Map.html`       Interactive Folium map
  --------------------------------------------------------------------------

## How to Run the Project

### Option 1: Google Colab

1.  Open [Google Colab](https://colab.research.google.com/).

2.  Create a new notebook and name it `Geospatial_Data_Analysis.ipynb`.

3.  Upload `india_regional_market_v2.csv` using the Files panel.

4.  Install the required libraries:

    ``` python
    !pip install pandas numpy matplotlib seaborn folium
    ```

5.  Import the libraries:

    ``` python
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    import folium
    from folium.plugins import MarkerCluster
    ```

6.  Load the uploaded dataset. Use the exact filename shown in the Colab
    Files panel:

    ``` python
    df = pd.read_csv('/content/india_regional_market_v2.csv')
    ```

7.  Execute the notebook cells in order: inspection, cleaning, EDA,
    opportunity scoring, mapping, and business insights.

8.  Download the generated CSV and HTML outputs from the Colab Files
    panel.

If Colab renames an uploaded file (for example, by adding `(1)`), update
the path to match the exact displayed filename.

### Option 2: Run Locally

1.  Install Python 3.

2.  Clone or download this repository.

3.  Place `india_regional_market_v2.csv` in the project directory or
    update the notebook's dataset path.

4.  Install dependencies:

    ``` bash
    pip install pandas numpy matplotlib seaborn folium jupyter
    ```

5.  Start Jupyter:

    ``` bash
    jupyter notebook
    ```

6.  Open `Geospatial_Data_Analysis.ipynb` and run the cells in order.

## Suggested Repository Structure

``` text
Geospatial-Data-Analysis/
├── Dataset/
│   └── india_regional_market_v2.csv
├── Notebook/
│   └── Geospatial_Data_Analysis.ipynb
├── Output/
│   ├── cleaned_regional_market.csv
│   ├── regional_opportunity_analysis.csv
│   ├── top_3_underserved_regions.csv
│   ├── final_business_analysis.csv
│   ├── top_3_business_recommendations.csv
│   └── India_Regional_Market_Map.html
├── Visualizations/
└── README.md
```

Only include output files that you have actually generated. Add exported
charts or screenshots to `Visualizations/` if you want to showcase them.

## Interpreting the Results

The highest-scoring regional records are candidates for further market
research. Before making an actual expansion decision, validate the
dataset's assumptions and investigate factors not represented here, such
as operating costs, local regulations, logistics, customer interviews,
competitor quality, and current market conditions.

## Future Improvements

-   Add interactive filters for city, state, and population segment.
-   Compare alternative opportunity-score weights.
-   Add sensitivity analysis to see whether rankings change when weights
    change.
-   Include verified external demographic and economic data.
-   Build a dashboard using Streamlit or Power BI.
-   Add automated data validation and reproducible report generation.

## Author

**Shreyash Desai**\
B.Tech -- Information Technology

## License

Add a license file if you intend to make this repository reusable by
others. If the dataset has usage restrictions, follow the dataset
provider's terms and do not assume it is open for redistribution.
