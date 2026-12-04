# Methodology: step by step

This document describes the processing chain, from the source data to the figures of the paper.
Steps 1 to 5 were done in **QGIS**, **Climate Engine** and the **MapBiomas** platform; steps 6
and 7 can be reproduced with the Python scripts in [`../scripts`](../scripts).
The approach follows the remote sensing framework of Ponzoni et al. (2012).

## 1. Study area

- **Municipality of Jundiaí** (São Paulo State), boundary from IBGE.
- **Serra do Japi Preservation, Restoration and Recovery Zone**, boundary from GeoJundiaí.
  It contains the Serra do Japi Municipal Biological Reserve.
- Two analysis units are used for the change statistics:
  (i) the Serra do Japi zone and (ii) the **urban portion of Jundiaí**, defined as the municipal
  area excluding the zone.

## 2. Landsat-8 images (2013 and 2023)

1. Landsat-8 OLI **Collection 2 Level 2** surface reflectance scenes (30 m) for 2013 and 2023
   were downloaded from USGS EarthExplorer. Level 2 already includes atmospheric correction,
   which reduces scattering and absorption effects.
2. Dry-season images were used, to limit cloud cover and phenological differences.

## 3. NDVI and false colour composition

1. NDVI was computed per pixel in QGIS:

   NDVI = (NIR − RED) / (NIR + RED)

   with Landsat-8 band 5 (NIR, 0.845–0.885 µm) and band 4 (red, 0.630–0.680 µm).
2. A false colour composition with bands **5 (NIR), 6 (SWIR 1, 1.560–1.660 µm) and 4 (red)**
   was made to compare the two dates; areas without vegetation appear in hot pink (Figure 3).

## 4. NDVI and precipitation time series (2013–2023)

Climate Engine only extracts values inside a polygon, so the Jundiaí and Serra do Japi boundaries
were uploaded and, for each year:

- **average annual NDVI** from Landsat-8 (30 m);
- **total annual precipitation** from CHIRPS (daily, ~4.8 km, summed per year, in mm).

Annual values reduce seasonal effects (phenology, rainy and dry seasons). The values are in
[`../data/ndvi_precipitation_2013_2023.csv`](../data/ndvi_precipitation_2013_2023.csv) and
plotted by [`../scripts/ndvi_precipitation.py`](../scripts/ndvi_precipitation.py) (Figure 5).
Precipitation was included to check whether NDVI changes follow rainfall, for example during the
2014–2017 drought in Southeast Brazil.

## 5. Burned areas

Accumulated burned areas in Jundiaí for 2013–2023 were obtained from **MapBiomas Fire
Collection 3.0** (30 m, annual) and mapped in QGIS (Figure 6), to compare fire scars with the
places of possible vegetation removal.

## 6. Change detection (ΔNDVI)

1. Image differencing (Lu et al., 2004):

   ΔNDVI = NDVI 2023 − NDVI 2013

2. Reclassification into three conservative classes:

   | Class | ΔNDVI range | Code |
   |---|---|---|
   | Possible vegetation loss | −2 to −0.125 | 1 |
   | No significant change | −0.125 to 0.125 | 2 |
   | Possible vegetation gain | 0.125 to 2 | 3 |

3. The reclassified raster was masked to each analysis unit; one point per pixel was extracted
   and the attribute table exported to CSV
   ([`../data/sample_serra_do_japi.csv`](../data/sample_serra_do_japi.csv)).
4. The ΔNDVI map (Figure 4) shows possible loss in red.

## 7. Share of pixels per class

[`../scripts/reclassified_histogram.py`](../scripts/reclassified_histogram.py) counts the pixels of
each class in each analysis unit and plots the percentages side by side (Figure 7).

| Analysis unit | Possible loss | No significant change | Possible gain |
|---|---:|---:|---:|
| Serra do Japi zone (A) | 2.0% | 94.5% | 3.5% |
| Urban portion of Jundiaí (B) | 8.6% | 77.5% | 13.9% |

## Software

- QGIS: NDVI, false colour, ΔNDVI, masks, maps.
- Climate Engine (Google Earth Engine): NDVI and CHIRPS time series.
- Python (pandas, NumPy, Matplotlib), in Google Colab and VS Code: Figures 5 and 7.

## References

- Lu, D., Mausel, P., Brondízio, E., & Moran, E. (2004). Change detection techniques.
  *International Journal of Remote Sensing*, 25(12), 2365–2401.
- Ponzoni, F. J., Shimabukuro, Y. E., & Kuplich, T. M. (2012). *Sensoriamento remoto da vegetação*
  (2nd ed.). Oficina de Textos.

The full reference list is in the paper
([doi:10.14393/rbcv77n0a-79275](https://doi.org/10.14393/rbcv77n0a-79275)).
