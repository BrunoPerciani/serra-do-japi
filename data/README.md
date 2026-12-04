# Data

## Annual NDVI and precipitation (`ndvi_precipitation_2013_2023.csv`)

Annual values for 2013–2023 extracted in [Climate Engine](https://climateengine.org/) for two
polygons: the municipality of Jundiaí (IBGE boundary, which includes the Serra do Japi) and the
Serra do Japi Preservation, Restoration and Recovery Zone (GeoJundiaí boundary).
These are the values plotted in Figure 5 of the paper.

| Column | Description |
|---|---|
| `year` | Year |
| `ndvi_jundiai` | Average annual NDVI over the municipality of Jundiaí (Landsat-8, 30 m) |
| `precip_mm_jundiai` | Total annual precipitation over Jundiaí, in mm (CHIRPS daily data summed per year, ~4.8 km) |
| `ndvi_serra_do_japi` | Average annual NDVI over the Serra do Japi zone |
| `precip_mm_serra_do_japi` | Total annual precipitation over the Serra do Japi zone, in mm |

## Reclassified ΔNDVI pixels (`sample_serra_do_japi.csv`)

One row per 30 m pixel of the Serra do Japi Preservation, Restoration and Recovery Zone
(158,632 pixels). Built in QGIS: the ΔNDVI raster (NDVI 2023 − NDVI 2013, Landsat-8 OLI Level 2)
was reclassified, masked to the zone, converted to one point per pixel and its attribute table
exported to CSV.

| Column | Description |
|---|---|
| `VALUE` | ΔNDVI class: **1** = possible vegetation loss (ΔNDVI ≤ −0.125), **2** = no significant change (−0.125 < ΔNDVI < 0.125), **3** = possible vegetation gain (ΔNDVI ≥ 0.125) |

`scripts/reclassified_histogram.py` also accepts the older QGIS coding (100000, 200000, 300000).

### Urban portion of Jundiaí

The same sample for the urban portion of Jundiaí (the municipality minus the Serra do Japi zone)
is not in the repository yet. When it is added as `sample_urban_jundiai.csv`, with the same
`VALUE` column, the script computes its shares from it; until then it uses the shares reported in
the paper (8.6% possible loss, 77.5% no significant change, 13.9% possible gain).

## Rasters and vectors

The Landsat-8 scenes, the NDVI and ΔNDVI rasters, the MapBiomas Fire layers and the boundary
vectors are not in the repository. The original sources are:

- Landsat-8 OLI Collection 2 Level 2: [USGS EarthExplorer](https://earthexplorer.usgs.gov)
- NDVI and CHIRPS time series: [Climate Engine](https://climateengine.org/)
- Burned areas: [MapBiomas Fire](https://brasil.mapbiomas.org/) Collection 3.0
- Municipal boundary: [IBGE](https://www.ibge.gov.br/)
- Serra do Japi zone: [GeoJundiaí](https://geojundiai.jundiai.sp.gov.br)
