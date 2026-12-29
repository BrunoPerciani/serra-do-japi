# Conservation of the Serra do Japi Seen from Space: NDVI 2013–2023

Research project on whether the **Serra do Japi Preservation, Restoration and Recovery Zone**
(Jundiaí, São Paulo, Brazil), one of the best-preserved remnants of the Atlantic Forest in the
state, kept its vegetation between **2013 and 2023**, compared with the urban part of the
municipality. This repository gathers the code, data, results and figures behind the paper
published in the *Revista Brasileira de Cartografia* (2025).

Bruno Zomignani Perciani · Victor Fernandez Nascimento · Vitor Vieira Vasconcelos · Márcio de Souza Werneck
Laboratório de Gestão de Riscos (LABGRIs) and Laboratório de Ecologia Quantitativa e Espacial (LEQUE),
Universidade Federal do ABC (UFABC)

[![DOI](https://img.shields.io/badge/DOI-10.14393%2Frbcv77n0a--79275-blue)](https://doi.org/10.14393/rbcv77n0a-79275)

[🇧🇷 Resumo em português](#resumo-em-português) ·
[Key findings](#key-findings) ·
[Publications](#publications-and-presentations) ·
[Reproduce](#reproduce-the-results) ·
[How to cite](#how-to-cite)

---

## In one minute

The Serra do Japi has been protected since it was listed as natural heritage in 1983, but it
sits between three fast-growing cities (São Paulo, Jundiaí and Campinas). Did the protection work?
We compared satellite images from 2013 and 2023.

- **Vegetation** was measured with **NDVI**, a satellite index that goes from −1 to 1:
  the higher the value, the more (and greener) vegetation.
- **Change** was measured as **ΔNDVI = NDVI 2023 − NDVI 2013**, pixel by pixel (30 m).

**Main message:** inside the protected zone, 94.5% of the pixels did not change and only 2.0%
show possible vegetation loss, concentrated along the southern edge, where the zone meets the
urban fabric. In the urban part of Jundiaí, possible loss is about four times higher (8.6%).

![Percentage of reclassified pixels in the Serra do Japi zone and in urban Jundiaí](figures/fig07_reclassified_pixels.png)
*Percentage of reclassified ΔNDVI pixels (2013–2023) in the Serra do Japi zone (A) and in the
urban portion of Jundiaí (B). Source: the authors (2025).*

## Key findings

1. **The vegetation of the Serra do Japi stayed high and stable.** Average annual NDVI varied
   very little in 2013–2023: sample standard deviation of 0.01 in the Serra do Japi zone and
   0.02 in the municipality of Jundiaí
   ([`results/ndvi_precipitation/summary.csv`](results/ndvi_precipitation/summary.csv)).
2. **Drought did not break this stability.** NDVI held up even during the 2014–2017 drought in
   Southeast Brazil; the lowest values in the Serra (2020–2021) coincide with the driest years.
3. **Losses are localized at the edge.** The 2% of possible loss inside the zone is concentrated
   on the southern border near Santa Gertrudes, under pressure from gated communities, highways
   and the replacement of native forest by eucalyptus. Small burned areas appear near these spots.

Share of reclassified ΔNDVI pixels by analysis unit
(reproduced by [`scripts/reclassified_histogram.py`](scripts/reclassified_histogram.py)):

| Analysis unit | Possible loss (ΔNDVI ≤ −0.125) | No significant change | Possible gain (ΔNDVI ≥ 0.125) |
|---|---:|---:|---:|
| Serra do Japi zone (A) | 2.0% | 94.5% | 3.5% |
| Urban portion of Jundiaí (B) | 8.6% | 77.5% | 13.9% |

The Serra do Japi row is computed from the 158,632 pixels in
[`data/sample_serra_do_japi.csv`](data/sample_serra_do_japi.csv). The urban row is the value
reported in the paper; its pixel sample is not yet in the repository (see [Data](#data)).

![Average NDVI and annual precipitation, 2013-2023](figures/fig05_ndvi_precipitation.png)

<details>
<summary><b>More figures: study area, NDVI, false colour, ΔNDVI and burned areas</b></summary>

![Study area](figures/fig01_study_area.png)
*Figure 1. Location of the municipality of Jundiaí and the Serra do Japi Preservation,
Restoration and Recovery Zone.*

![NDVI 2013 and 2023](figures/fig02_ndvi_2013_2023.jpg)
*Figure 2. NDVI in 2013 (A) and 2023 (B).*

![False colour composition 2013 and 2023](figures/fig03_false_color_2013_2023.jpg)
*Figure 3. False colour composition in 2013 (A) and 2023 (B). Areas without vegetation appear in hot pink.*

![NDVI difference 2013-2023](figures/fig04_delta_ndvi.png)
*Figure 4. Difference between the NDVI of 2023 and 2013; possible vegetation loss in red.*

![Burned areas 2013-2023](figures/fig06_burned_areas.png)
*Figure 6. Accumulated burned areas in Jundiaí, 2013–2023 (MapBiomas Fire Collection 3.0).*

Source of all figures: the authors (2024–2025).
</details>

## Publications and presentations

| Year | Output | Status |
|---|---|---|
| 2025 | Perciani, Nascimento, Vasconcelos & Werneck. *Geospatial Assessment of the Serra do Japi Preservation, Restoration, and Recovery Zone Conservation through NDVI-based spatiotemporal analysis, Jundiaí, São Paulo, Brazil*. Revista Brasileira de Cartografia, v. 77, special section GEOINFO 2025. [doi:10.14393/rbcv77n0a-79275](https://doi.org/10.14393/rbcv77n0a-79275) | Published |
| 2025 | Perciani et al. *Assessment of Serra do Japi Conservation Using Remote Sensing Techniques Based on Geospatial Data Processing*. XXV Brazilian Symposium on Geoinformatics (GEOINFO 2025), INPE. Full paper and oral presentation; selected for the RBC special section | Presented |
| 2025 | Perciani et al. *Avaliação da eficácia da conservação ambiental da Serra do Japi por meio de técnicas de sensoriamento remoto*. XXI Simpósio Brasileiro de Sensoriamento Remoto (SBSR 2025). Paper and poster | Presented |

Which part of the repository supports each figure of the RBC paper:

| Figure | Content | Made with |
|---|---|---|
| 1 | Study area | QGIS ([`figures/fig01_study_area.png`](figures/fig01_study_area.png)) |
| 2, 3 | NDVI and false colour, 2013 and 2023 | QGIS |
| 4 | ΔNDVI map | QGIS |
| 5 | Average NDVI and precipitation, 2013–2023 | [`scripts/ndvi_precipitation.py`](scripts/ndvi_precipitation.py) |
| 6 | Accumulated burned areas | QGIS (MapBiomas Fire) |
| 7 | Reclassified pixels by analysis unit | [`scripts/reclassified_histogram.py`](scripts/reclassified_histogram.py) |

## Data

| Data | Source | Years | Resolution |
|---|---|---|---|
| Surface reflectance, Landsat-8 OLI (Collection 2, Level 2) | [USGS EarthExplorer](https://earthexplorer.usgs.gov) | 2013, 2023 | 30 m |
| Annual average NDVI, Landsat-8 | [Climate Engine](https://climateengine.org/) | 2013–2023 | 30 m |
| Annual total precipitation, CHIRPS | [Climate Engine](https://climateengine.org/) | 2013–2023 | ~4.8 km (daily, summed per year) |
| Burned areas, MapBiomas Fire Collection 3.0 | [MapBiomas](https://brasil.mapbiomas.org/) | 2013–2023 | 30 m |
| Municipal boundary of Jundiaí | IBGE | — | Vector |
| Serra do Japi Preservation, Restoration and Recovery Zone | [GeoJundiaí](https://geojundiai.jundiai.sp.gov.br) | — | Vector |

What is in this repository ([`data/README.md`](data/README.md) describes every column):

- **Annual average NDVI and total precipitation**, 2013–2023, for Jundiaí and the Serra do Japi zone
  (the values plotted in Figure 5).
- **Reclassified ΔNDVI pixels** of the Serra do Japi zone (one row per pixel, 158,632 pixels).

The pixel sample of the urban portion of Jundiaí and the Landsat rasters are not in the repository.

## Method

1. **Images**: Landsat-8 OLI Level 2 surface reflectance (already atmospherically corrected) for
   2013 and 2023, from USGS EarthExplorer.
2. **NDVI and false colour**: NDVI = (NIR − RED) / (NIR + RED), computed in QGIS; false colour
   composition with bands 5 (NIR), 6 (SWIR 1) and 4 (red).
3. **Time series**: average annual NDVI (Landsat-8) and total annual precipitation (CHIRPS) for
   2013–2023, extracted in Climate Engine for Jundiaí and for the Serra do Japi zone.
4. **Fire**: accumulated burned areas 2013–2023 from MapBiomas Fire Collection 3.0.
5. **Change detection**: ΔNDVI = NDVI 2023 − NDVI 2013, reclassified into **possible loss**
   (−2 to −0.125), **no significant change** (−0.125 to 0.125) and **possible gain** (0.125 to 2).
6. **Zonal summary**: ΔNDVI masked to (i) the Serra do Japi zone and (ii) the urban portion of
   Jundiaí (municipality minus the zone); one point per pixel exported to CSV and summarized as
   percentages.

The full step-by-step description is in [`docs/methodology.md`](docs/methodology.md).

## Reproduce the results

Requirements: Python 3.9 or newer.

```bash
git clone https://github.com/BrunoPerciani/serra-do-japi.git
cd serra-do-japi
pip install -r requirements.txt

python scripts/ndvi_precipitation.py     # Figure 5 and NDVI summary (mean, standard deviation)
python scripts/reclassified_histogram.py # Figure 7 and class shares
```

The original Google Colab notebook used for Figure 5 is kept in
[`notebooks/ndvi_precipitation_colab.ipynb`](notebooks/ndvi_precipitation_colab.ipynb).
The maps (Figures 1–4 and 6) were made in QGIS.

## Repository structure

```
├── data/
│   ├── ndvi_precipitation_2013_2023.csv   Annual NDVI and precipitation (Figure 5)
│   ├── sample_serra_do_japi.csv           Reclassified ΔNDVI pixels, Serra do Japi zone
│   └── README.md                          Data dictionary
├── scripts/
│   ├── ndvi_precipitation.py              NDVI and precipitation time series
│   └── reclassified_histogram.py          Share of reclassified ΔNDVI pixels
├── notebooks/                             Original Colab notebook
├── results/                               Outputs of the scripts (tables and plots)
├── figures/                               RBC 2025 paper figures 1–7
├── docs/methodology.md                    Step-by-step method
├── CITATION.cff                           Citation metadata
├── LICENSE                                MIT (code)
└── LICENSE-DATA.md                        CC BY 4.0 (data, results, figures)
```

## Limitations

- ΔNDVI classes mark *possible* loss or gain; they were not validated in the field pixel by pixel.
- NDVI saturates in dense canopies and is sensitive to clouds, aerosols and sensor differences,
  so small year-to-year changes may fall within its noise.
- The Jundiaí time series covers the whole municipality, including the Serra do Japi, which
  raises its average NDVI.

## How to cite

Please cite the paper:

> Perciani, B. Z., Nascimento, V. F., Vasconcelos, V. V., & Werneck, M. S. (2025). Geospatial
> Assessment of the Serra do Japi Preservation, Restoration, and Recovery Zone Conservation through
> NDVI-based spatiotemporal analysis, Jundiaí, São Paulo, Brazil. *Revista Brasileira de Cartografia*,
> 77. https://doi.org/10.14393/rbcv77n0a-79275

```bibtex
@article{Perciani2025RBC,
  author  = {Perciani, Bruno Zomignani and Nascimento, Victor Fernandez and Vasconcelos, Vitor Vieira and Werneck, M{\'a}rcio de Souza},
  title   = {Geospatial Assessment of the {Serra do Japi} Preservation, Restoration, and Recovery Zone Conservation through {NDVI}-based spatiotemporal analysis, {Jundia{\'i}, S{\~a}o Paulo, Brazil}},
  journal = {Revista Brasileira de Cartografia},
  volume  = {77},
  year    = {2025},
  doi     = {10.14393/rbcv77n0a-79275}
}
```

GitHub also offers a ready citation through the **"Cite this repository"** button (from `CITATION.cff`).

## License

- Code (`scripts/`, `notebooks/`): [MIT](LICENSE)
- Data, results and figures: [CC BY 4.0](LICENSE-DATA.md), the same license as the paper

## Authors and contact

- **Bruno Zomignani Perciani** (corresponding author), LABGRIs, UFABC ·
  [ORCID 0009-0009-4558-6301](https://orcid.org/0009-0009-4558-6301) ·
  bruno.perciani@aluno.ufabc.edu.br
- **Victor Fernandez Nascimento** (supervisor), LABGRIs, UFABC ·
  [ORCID 0000-0002-3311-8190](https://orcid.org/0000-0002-3311-8190)
- **Vitor Vieira Vasconcelos**, LABGRIs, UFABC ·
  [ORCID 0000-0002-3063-2776](https://orcid.org/0000-0002-3063-2776)
- **Márcio de Souza Werneck**, LEQUE, UFABC ·
  [ORCID 0000-0001-7054-3295](https://orcid.org/0000-0001-7054-3295)

**Funding:** CNPq (undergraduate research grant nº 139650/2024-5). The authors thank UFABC for
institutional support.

---

## Resumo em português

Este repositório reúne o código, os dados, os resultados e as figuras do estudo sobre a
**conservação da Zona de Preservação, Restauração e Recuperação da Serra do Japi** (Jundiaí, SP)
entre 2013 e 2023, publicado na **Revista Brasileira de Cartografia** (v. 77, 2025, seção
especial GEOINFO 2025, [doi:10.14393/rbcv77n0a-79275](https://doi.org/10.14393/rbcv77n0a-79275)).

Principais resultados:

- o NDVI médio anual da Serra do Japi se manteve alto e estável (desvio padrão amostral de 0,01),
  inclusive durante a seca de 2014–2017 no Sudeste;
- dentro da zona protegida, 94,5% dos pixels não tiveram mudança significativa e só 2,0% indicam
  possível perda de vegetação, concentrada na borda sul, perto da malha urbana;
- na porção urbana de Jundiaí, a possível perda chega a 8,6%, cerca de quatro vezes a da Serra.

Para reproduzir: `pip install -r requirements.txt` e depois `python scripts/ndvi_precipitation.py`
e `python scripts/reclassified_histogram.py`. O passo a passo do método está em
[`docs/methodology.md`](docs/methodology.md) e a descrição dos dados em
[`data/README.md`](data/README.md).
