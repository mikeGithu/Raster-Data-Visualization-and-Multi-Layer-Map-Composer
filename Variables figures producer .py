#!/usr/bin/env python
# coding: utf-8

# In[1]:


import os
import string
import rasterio
import numpy as np
import matplotlib.pyplot as plt
from rasterio.plot import show
from matplotlib.colors import ListedColormap
from matplotlib_scalebar.scalebar import ScaleBar
from matplotlib import rcParams
from matplotlib.patches import FancyArrowPatch, Circle
import matplotlib.patches as mpatches


# In[6]:


#  CONFIGURATION
data_path = r'D:\PAU document\Thesis\Analysis\Raster Datas\Maps'

raster_files = [
    'DEM.tif',
    'SPI9_tana.tif',
    'dis_tana_road.tif',
    'dis_tana_river.tif',
    'LULC.tif',
    'LST_pro.tif',
    'NDVI_2.tif',
    'Soil.tif',
    'Hillshade.tif',
    'Aspect.tif',
    'Curvature.tif',
    'Slope.tif',
    "ENCT_pcp_Pro_tana.tif"
]

custom_titles = {
    'DEM.tif': 'Digital Elevation Model',
    'SPI9_tana.tif': 'Standardized Precipitation Index (9 months)',
    'dis_tana_road.tif': 'Distance from Road',
    'dis_tana_river.tif': 'Distance from River',
    'LULC.tif': 'Land Use / Land Cover',
    'LST_pro.tif': 'Land Surface Temperature (°C)',
    'NDVI_2.tif': 'Normalized Difference Vegetation Index',
    'Soil.tif': 'Soil Type',
    'Hillshade.tif': 'Hillshade Map',
    'Aspect.tif': 'Aspect Map',
    'Curvature.tif': 'Surface Curvature',
    'Slope.tif':'Slope',
    "ENCT_pcp_Pro_tana.tif": "Observed Rainfall (mm)"
}


# In[7]:


output_folder = os.path.join(data_path, "Plots")
os.makedirs(output_folder, exist_ok=True)

# FONT CONFIG 
rcParams['font.family'] = 'serif'
rcParams['font.serif'] = ['Times New Roman']
rcParams['axes.titlesize'] = 11
rcParams['axes.titleweight'] = 'bold'
rcParams['legend.fontsize'] = 8
rcParams['axes.labelsize'] = 9
plt.style.use('seaborn-v0_8-whitegrid')


# In[8]:


# LEGENDS AND COLOR MAPS
lulc_classes = {
    0: "Water",
    1: "Settlement",
    2: "Forest",
    3: "Cultivated",
    4: "Grass Land",
    5: "Bare Land"
}

soil_classes = {
    2:"Chromic Luvisols", 5:"Eutric Fluvisols", 6:"Eutric Gleysols",
    7:"Eutric Leptosols", 8:"Eutric Regosols", 9:"Eutric Vertisols",
    10:"Haplic Acrisols", 11:"Haplic Alisols", 12:"Haplic Luvisols",
    13:"Haplic Nitosols", 15:"Lithic Leptosols", 16:"Luvic Calcisols",
    17:"Mollic Andosols", 18:"Rock and Waterbody", 19:"Umbric Andosols",
    20:"Umbric Leptosols", 21:"Vertic Cambisols", 22:"Vertic_Leptosol",
    23:"Leptic_Cambisol", 26:"Hyperskeletic_Lepto", 27:"Mollic_Leptosol",
    29:"Leptic_Regosol", 30:"Lithic_Leptosol", 33:"Vertic_Luvisol",
    37:"Takyric_Regosol", 39:"Andic_Luvisol", 40:"Calcaric_Vertisol",
    46:"Pellic_Vertisol"
}

lulc_cmap = ListedColormap([
    "#1f78b4",  # Water
    "#e31a1c",  # Settlement
    "#33a02c",  # Forest
    "#ffcc00",  # Cultivated
    "#b2df8a",  # Grass Land
    "#a67c52"   # Bare Land
])

soil_cmap = ListedColormap([
    "#d2b48c", "#a0522d", "#c2b280", "#deb887", "#f4a460", "#8b4513",
    "#cd853f", "#e6be8a", "#bdb76b", "#c68642", "#9c661f", "#eedc82",
    "#bc8f8f", "#4682b4", "#a9745b", "#c19a6b", "#a67b5b", "#d2a679",
    "#b87333", "#e1a95f", "#deb887", "#f5deb3", "#daa520", "#c8ad7f",
    "#d2b48c", "#a0522d", "#8b7355", "#6b4226"
])

def choose_cmap(file_name):
    if 'DEM' in file_name:
        return 'terrain'
    elif 'NDVI' in file_name:
        return 'YlGn'
    elif 'LST' in file_name:
        return 'plasma'
    elif 'Hillshade' in file_name:
        return 'gray'
    elif 'LULC' in file_name:
        return lulc_cmap
    elif 'Soil' in file_name:
        return soil_cmap
    else:
        return 'viridis'


# In[9]:


def add_north_arrow(ax, size=0.08, loc=(0.9, 0.88)):
    """Simple 'North Arrow_11' style arrow (black triangle + N label)."""
    x, y = loc
    w = size / 2
    h = size
    arrow = mpatches.Polygon(
        [(x, y + h / 2), (x - w / 2, y - h / 2), (x + w / 2, y - h / 2)],
        closed=True, transform=ax.transAxes,
        facecolor='black', edgecolor='black', zorder=10
    )
    ax.add_patch(arrow)
    ax.text(x, y + h * 0.9, 'N',
            transform=ax.transAxes,
            ha='center', va='top',
            fontsize=12, fontweight='bold',
            family='Times New Roman', color='black', zorder=11)


# === MULTI-PLOT ===
n = len(raster_files)
ncols = 3
nrows = int(np.ceil(n / ncols))
fig, axes = plt.subplots(nrows=nrows, ncols=ncols, figsize=(15, nrows * 6))
axes = axes.flatten()

for idx, file_name in enumerate(sorted(raster_files)):
    ax = axes[idx]
    file_path = os.path.join(data_path, file_name)
    cmap = choose_cmap(file_name)

    with rasterio.open(file_path) as src:
        data = src.read(1, masked=True)
        im = show(data, transform=src.transform, ax=ax, cmap=cmap)

        # === Add visible line-style scale bar ===
        try:
            scale = ScaleBar(
                dx=src.res[0],
                units='m',
                color='black',
                box_alpha=0,
                length_fraction=0.25,   # shorten for visibility
                location='upper left',
                width_fraction=0.008,   # thin line
                scale_loc='bottom',
                font_properties={'family': 'Times New Roman', 'size': 11},
            )
            ax.add_artist(scale)
        except Exception as e:
            print(f"Scale bar skipped for {file_name}: {e}")


    # === Add North Arrow ===
    add_north_arrow(ax)

    # === Alphabetical label + title ===
    label = string.ascii_uppercase[idx]
    title = f"({label}) {custom_titles.get(file_name, file_name.replace('.tif', ''))}"
    ax.set_title(title, fontsize=13, fontweight='bold', family='Times New Roman', pad=10)

    # === Gridlines ===
    ax.grid(True, linestyle='--', color='gray', alpha=0.6, zorder=10)
    ax.set_xticks([]); ax.set_yticks([])

    # === Colorbar ===
    cbar = plt.colorbar(im.get_images()[0], ax=ax, fraction=0.035, pad=0.02)
    cbar.ax.tick_params(labelsize=8)
    cbar.ax.set_ylabel('Value', fontsize=11, family='Times New Roman')

    # === Legends ===
    if 'LULC' in file_name:
        handles = [
            plt.Line2D([0], [0], marker='s', color='w',
                       label=v, markerfacecolor=lulc_cmap.colors[i],
                       markersize=11)
            for i, v in enumerate(lulc_classes.values())
        ]
        ax.legend(handles=handles, loc='lower right', frameon=True,
                  fontsize=9, title="LULC Classes", title_fontsize=10,
                  prop={'family': 'Times New Roman', 'weight': 'bold'})

    elif 'Soil' in file_name:
        handles = [
            plt.Line2D([0], [0], marker='s', color='w',
                       label=v, markerfacecolor=soil_cmap.colors[i % len(soil_cmap.colors)],
                       markersize=7)
            for i, v in enumerate(soil_classes.values())
        ]
        ax.legend(handles=handles, loc='upper center', bbox_to_anchor=(0.5, -0.18),
                  frameon=True, fontsize=8, ncol=4,
                  title="Soil Classes", title_fontsize=10,
                  prop={'family': 'Times New Roman', 'weight': 'bold'})


# In[26]:


# Remove unused subplots
for j in range(idx + 1, len(axes)):
    fig.delaxes(axes[j])

plt.tight_layout()
plt.subplots_adjust(top=0.92, bottom=0.08)
fig.suptitle("Raster Maps Overview", fontsize=16, fontweight='bold')


# In[27]:


# === SHOW BEFORE SAVE ===
plt.show()


# In[28]:


# === SAVE HIGH-QUALITY OUTPUT ===
output_file = os.path.join(output_folder, "All_Rasters_Overview.png")
fig.savefig(output_file, dpi=300, bbox_inches='tight')
print(f"✅ Combined plot saved as: {output_file}")


# In[ ]:




