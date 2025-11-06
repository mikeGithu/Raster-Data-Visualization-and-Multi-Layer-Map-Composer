# Raster-Data-Visualization-and-Multi-Layer-Map-Composer
This repository includes Python scripts for generating multi-layer raster map visualizations for environmental and spatial analysis. The workflow loads multiple thematic raster datasets (elevation, land cover, NDVI, rainfall, soil type, terrain derivatives, etc.) and displays them together in a single organized figure layout. Each raster is drawn with an appropriate color scheme, scale bar, grid, title, and annotation, making the output suitable for scientific reports, thesis chapters, and spatial analysis presentations.

Key Features
Reads multiple GeoTIFF raster layers using rasterio.

Automatically assigns context-appropriate color maps (terrain, NDVI, temperature, categorical classes, etc.).

Adds:

Map titles with automatic alphabetical subplot labeling (A), (B), (C) …

North Arrow

Scale bar derived from raster spatial resolution

Gridlines for spatial readability

Supports categorical legend rendering for:

Land Use / Land Cover (LULC)

Soil classification layers

Generates a multi-panel figure layout using a flexible grid (e.g., 3×N).

Exports the final map composition as:

Copy code
All_Rasters_Overview.png
in high-resolution publication quality.

Use Case
This script is particularly useful for:

Watershed and catchment characterization

Environmental impact assessment (EIA)

Hydrological and climate modeling input preparation

Thesis map figure preparation

Land use change and landscape dynamics analysis

Remote sensing interpretation workflows

By automating map layouts, it ensures visual consistency across different spatial layers in your study area.

Supported Raster Layers (Example)
Layer File Name	Description
DEM.tif	Digital Elevation Model
Slope.tif	Terrain Slope
Aspect.tif	Terrain Aspect Orientation
Curvature.tif	Surface curvature index
Hillshade.tif	Shaded relief enhancement
LULC.tif	Land Use and Land Cover classes
Soil.tif	Soil classification map
NDVI_2.tif	Normalized Difference Vegetation Index
LST_pro.tif	Land Surface Temperature (°C)
SPI9_tana.tif	9-month Standardized Precipitation Index
ENCT_pcp_Pro_tana.tif	Observed precipitation (mm)
dis_tana_river.tif	Distance to rivers
dis_tana_road.tif	Distance to roads

Dependencies
rasterio

numpy

matplotlib

matplotlib_scalebar

seaborn
