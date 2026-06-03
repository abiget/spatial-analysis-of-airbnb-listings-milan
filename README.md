# Spatial Analysis of Airbnb Listings in Milan

This project conducts a comprehensive spatial analysis of Airbnb listings in Milan to understand the key determinants of pricing. It investigates how short-term rental prices vary with geographic location, whether neighborhood-level socio-environmental characteristics affect pricing, and if spatial dependence (i.e., "peer contagion") exists in the market. Using spatial econometrics, the analysis moves beyond standard regression to demonstrate that price formation in Milan is a fundamentally spatial phenomenon, shaped by a listing’s position, its neighborhood context, and the competitive pricing of surrounding hosts.

## Key Findings

The analysis, conducted through a series of data processing, exploratory, and modeling steps, revealed several key insights into Milan's Airbnb market:

1.  **Geographic Centrality is Paramount (but Spatially Transmitted)**: Proximity to the historic core (Duomo) and modern business hubs (CityLife, Gae Aulenti) is a primary driver of price. However, the Spatial Autoregressive (SAR) model reveals that standard OLS regression overstates the direct effect of centrality. The price premium is largely transmitted through neighbor prices (a spatial lag) rather than being a direct function of distance alone. The total market-wide price reduction is about 8% per kilometer from the Duomo.

2.  **Socio-Environmental Factors and Spatial Inequality**:
    *   **The "Urban Vitality Paradox"**: Listings in severe "heat island" areas—which correlate with dense, vibrant districts like Navigli—command a significant price premium (+14.1% total market impact). This suggests tourists prioritize urban vibrancy and amenity access over environmental microclimate comfort, a finding that contradicts traditional residential real estate models.
    *   **Socio-Economic Fabric**: A highly significant negative correlation exists between listing prices and the density of specific non-Italian resident populations. The SAR model indicates that for every 1% increase in this density, the total market-wide price discount is approximately 0.93%. This powerful spatial discounting mechanism can be large enough to erode or completely negate the value of key property features.

3.  **Peer Contagion and Strategic Pricing**: The analysis provides definitive evidence of "peer contagion." The spatial autoregressive parameter (ρ) is strong and highly significant (ρ = 0.6670), confirming that hosts do not price in isolation. A 1% increase in the price of neighboring listings leads to a 0.67% increase in a focal listing's price. This creates a powerful spatial multiplier effect (≈ 3.00), where the indirect spillover effects of any price change are systematically double the direct effects.

4.  **The "Free Parking" Paradox**: Free parking is negatively correlated with price in simple models. However, this is a classic case of spatial confounding. The SAR model, after controlling for location, reveals that free parking actually commands a small but statistically significant premium. It is not an undesirable feature but one that is more common in cheaper, peripheral areas.

5.  **Host Professionalism**: Commercial hosts (managing 6+ listings) command a price premium of approximately 10.5%, an effect that persists after controlling for location and property features. This indicates that professional management and pricing strategies have an independent effect on rental prices. In contrast, the premium for smaller hosts (2-5 listings) disappears once spatial factors are controlled for, suggesting their advantage is tied to property location rather than operational scale.

## How to Replicate the Analysis

Follow these steps to reproduce the project's findings.

### 1. Requirements

This project uses Python 3. Key dependencies include `geopandas`, `libpysal`, `spreg`, and `folium`. For a full list of packages and versions, see the `requirements.txt` file.

### 2. Setup Environment

First, create a Python virtual environment and install the required dependencies.

```bash
# Create a virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Data Used

The analysis relies on publicly available data that is downloaded and processed automatically by the notebooks. No manual data download is required. The primary data sources are:

-   **Inside Airbnb**
    -   **Milan Listings**: Comprehensive data for Airbnb listings in Milan (URL: `https://data.insideairbnb.com/italy/lombardy/milan/2025-09-22/data/listings.csv.gz`).
    -   **Neighborhood Boundaries**: Geospatial data for Milan's neighborhoods (URL: `https://data.insideairbnb.com/italy/lombardy/milan/2025-09-22/visualisations/neighbourhoods.geojson`).

-   **Comune di Milano Open Data Portal**
    -   **Metro Stations**: Locations of all metro stations in Milan, including the new M4 line (URL: `https://dati.comune.milano.it/dataset/b7344a8f-0ef5-424b-a902-f7f06e32dd67/resource/dd6a770a-b321-44f0-b58c-9725d84409bb/download/tpl_metrofermate.geojson`).
    -   **Population by Citizenship**: Historical and current resident data by neighborhood and citizenship (URL: `https://dati.comune.milano.it/dataset/36ee65f6-c1a2-4734-84e9-50135bf63b34/resource/6fd7172e-4c9a-48ee-b866-2c74c401c214/download/ds27_pop_sto_quartiere.zip`).
    -   **Neighborhood Heat Exposure**: Urban heat island data at the neighborhood level (URL: `https://dati.comune.milano.it/dataset/e74f6267-a6b5-4e61-8de6-c11f50f7990f/resource/d57873db-49e5-41d9-b044-65e12960bd02/download/ds2811_spotted-milan-urbanheatexposure-nil-01072024_31072024.geojson`).
    -   **Official Neighborhood Map (NIL)**: Geospatial boundaries for Milan's "Nuclei di Identità Locale" (NIL) (URL: `https://dati.comune.milano.it/dataset/e8e765fc-d882-40b8-95d8-16ff3d39eb7c/resource/9c4e0776-56fc-4f3d-8a90-f4992a3be426/download/ds964_nil_wm.geojson`).

### 4. Run the Analysis Notebooks

Execute the Jupyter notebooks in sequential order. They are designed to be run one after the other, as each notebook's output is the input for the next.

1.  **[src/01.data-loading-cleaning-processing.ipynb](src/01.data-loading-cleaning-processing.ipynb)**: This notebook downloads the raw Airbnb listings, cleans the data, classifies amenities using a zero-shot NLP model, and performs outlier detection. It generates `data/listings_final_clean.csv`.

2.  **[src/02.data-explorations.ipynb](src/02.data-explorations.ipynb)**: This notebook conducts exploratory data analysis (EDA), loads external geospatial datasets (metro stations, population, heat maps), engineers distance-based and socio-environmental features, and visualizes spatial patterns. It outputs the enriched dataset to `data/listings_enriched.gpkg`.

3.  **[src/03.spatial-analysis.ipynb](src/03.spatial-analysis.ipynb)**: This notebook runs the core spatial econometric analysis. It builds and compares OLS, Spatial Lag (SAR), and Spatial Error (SEM) models to test the research hypotheses and quantify the determinants of Airbnb prices.

4.  **[src/04.interactive-maps.ipynb](src/04.interactive-maps.ipynb)**: This notebook generates the final interactive Folium maps to visualize the key spatial patterns, including price distribution, socio-environmental factors, and LISA (Local Indicators of Spatial Association) clusters. The maps are saved in the `maps/` directory.

The final models and key findings are derived from the third notebook, and the visualizations are created in the fourth.

## Project Structure

The project is organized as follows:

```
.
├── data/                  # Processed data files for analysis
├── figures/               # Saved plots and figures from the analysis
├── maps/                  # Interactive maps generated by the notebooks
├── src/                   # Source code and notebooks
│   ├── 01.data-loading-cleaning-processing.ipynb
│   ├── 02.data-explorations.ipynb
│   ├── 03.spatial-analysis.ipynb
│   ├── 04.interactive-maps.ipynb
│   └── helpers/           # Helper scripts for styling and utilities
├── requirements.txt       # Python package dependencies
└── README.md              # This file
```
## Interactive Maps

Explore the spatial results:
   * https://abiget.github.io/spatial-analysis-of-airbnb-listings-milan
     
- 📍 [Price Distribution Map](https://abiget.github.io/spatial-analysis-of-airbnb-listings-milan/maps/map_price_distribution.html)
- 🌡️ [Socio-Environmental Factors Map](https://abiget.github.io/spatial-analysis-of-airbnb-listings-milan/maps/map_socio_environmental.html)
- 🧠 [Peer Contagion (LISA Clusters)](https://abiget.github.io/spatial-analysis-of-airbnb-listings-milan/maps/map_peer_contagion_lisa.html)

## Conclusion

This study demonstrates that Airbnb pricing in Milan is a fundamentally spatial phenomenon. The findings confirm that price formation follows a multidimensional spatial decay consistent with a polycentric urban structure, where modern business hubs create secondary price clusters alongside the historic core. The analysis also reveals profound spatial inequalities, where neighborhood demographic composition exerts an independent downward pressure on prices, while an "Urban Vitality Paradox" shows that tourists prioritize vibrancy over environmental comfort.

Most importantly, the research provides definitive evidence of "peer contagion" in the rental market. The strong spatial autoregressive parameter confirms that hosts price strategically in response to their neighbors, creating a powerful feedback loop. This central insight implies that non-spatial models not only fail to capture these dynamics but actively misattribute their mechanisms, underscoring the necessity of spatial econometric approaches for platform market research.

## Limitations

This study is subject to several limitations:
-   **Distance Metrics**: Distances are calculated using the Euclidean method, which may not perfectly reflect true travel times and infrastructural accessibility. Network-based distances could provide a more accurate measure.
-   **Temporal Scope**: The analysis is based on a single market snapshot from September 2025 and does not capture temporal dynamics or seasonality.
-   **Proxy Variables**: `Target_Citizenship_Density` is used as a proxy for socio-economic vulnerability, not a direct measure of income. Causal interpretations should therefore be made with caution.

Future research could address these limitations by using spatial panel data, incorporating network-based routing measures, and replicating the study across other metropolitan areas to test the generalizability of these findings.

## License

This project is licensed under the MIT License.

