# Homepage asset provenance

Sprint 02 uses the portrait already published in this repository. The site owner is the portrait subject. Photographer credit and any reuse terms beyond this site are unrecorded. Quarto serves the original JPEG at its existing path and scales it proportionally.

| Filename | Source | Alt text | Pixel dimensions | Bytes |
| --- | --- | --- | --- | ---: |
| `assets/portrait.jpg` | Existing repository portrait, originally added in `0053f5c` | Portrait of Wojciech A. Hellwing | 488 × 529 | 70,471 |

The navy hero uses CSS gradients. The research cards and selected contributions use typography without scientific imagery. The prototype's illustrative imagery was excluded.

The public paths for the legacy figures are retained. Their repository history contains screenshots without documented image-specific reuse terms. The Drozda file shows the counts-in-ellipsoids diagram and distributions described by [Figure 1 of the preprint](https://arxiv.org/html/2506.01762v1). The exact source version and reuse terms for the repository screenshot are unconfirmed. The Hellwing file shows a cosmic-web map without its surrounding annotations. The Jaber file shows an upper portion of a pairwise-velocity plot. The latter two files require matching to the source figures and locating complete copies before prominent reuse.

A group-owned COCO density rendering is the preferred future hero. A complete, cleared figure for each research strand remains optional. Candidates include the [COCO paper](https://doi.org/10.1093/mnras/stw214), the [Naidoo et al. Local-Universe paper](https://doi.org/10.1103/PhysRevD.107.043533), the [DiRAC COCO feature](https://dirac.ac.uk/virgo-constraining-the-nature-of-dark-matter-using-the-coco-simulations/), [COWS](https://doi.org/10.1093/mnras/stac1382), and the [V-web classification paper](https://doi.org/10.1051/0004-6361/202453376). Before adding an asset, confirm the version, panel, credit and reuse terms with the source or rights holder. Preserve axes, scale annotations and legends.

# Sprint 03 research assets

## COWS simulation example

Simon Pfeifer's repository includes a worked example that applies COsmic Web Skeleton (COWS) to a 64 × 64 × 64 V-web data cube cut from a periodic simulation. The notebook records the original Matplotlib PNGs. The two files below are direct extractions of the complete embedded outputs, with no rerun, crop, resampling or colour changes. The panels retain all plotted tick marks, and the website caption identifies the grid axes and the difference between the two slices. [COWS example notebook at commit `4c492af`](https://github.com/SimonPfeifer/cows/blob/4c492af95522c8d668ea7aa6dc57b7843c9de929/docs/example.ipynb)

| Local file | Source panel | Pixel dimensions | Bytes |
| --- | --- | --- | ---: |
| `assets/science/cows-v-web.png` | Notebook cell headed “Plot a slice of the V-web centred of a big knot”, at grid depth 11 | 251 × 248 | 5,575 |
| `assets/science/cows-filament-spines.png` | Notebook cell headed “Remove cells that are knots in the V-web”, projecting the separated spines across a 10-cell-thick slice | 251 × 248 | 4,973 |

Copyright © 2022 Simon Pfeifer. The upstream BSD 3-Clause terms cover redistribution of the notebook outputs, which have no separate credit or third-party notice in the notebook. The upstream licence is included verbatim at `assets/science/cows-license.txt` and linked from the caption. The original licence file also contains an acknowledgment for the scikit-image implementation used in the code. [Upstream licence at the same commit](https://github.com/SimonPfeifer/cows/blob/4c492af95522c8d668ea7aa6dc57b7843c9de929/LICENSE.txt)

The method is described in Simon Pfeifer, Noam I. Libeskind, Yehuda Hoffman, Wojciech A. Hellwing, Maciej Bilicki and Krishna Naidoo, “COWS: a filament finder for Hessian cosmic web identifiers”, *Monthly Notices of the Royal Astronomical Society* **514**, 470–479 (2022). The notebook panels are distinct from the journal figures. [Published paper, DOI 10.1093/mnras/stac1382](https://doi.org/10.1093/mnras/stac1382)

## Figure candidates for review

| Candidate | Reuse evidence and acquisition | File or evidence still needed |
| --- | --- | --- |
| COCO dark matter density rendering for the homepage | No group-supplied original was present. Reuse terms for the journal and DiRAC renderings are unconfirmed. The homepage retains its gradient. [COCO paper](https://doi.org/10.1093/mnras/stw214), [DiRAC feature](https://dirac.ac.uk/virgo-constraining-the-nature-of-dark-matter-using-the-coco-simulations/) | PI-approved original rendering with creator credit, reuse terms and any scale information. |
| Wang et al. (2023), Fig. 2, COCO merger-tree mass histories | Durham identifies the published article's original content as CC BY 4.0. The arXiv version also identifies CC BY 4.0. Its Fig. 2 caption describes original COCO analysis. The managed environment denied source downloads, so a complete panel from either version could not be acquired. [Durham repository record](https://durham-repository.worktribe.com/output/2287108/ghostly-galaxies-accretion-dominated-stellar-systems-in-low-mass-dark-matter-halos), [arXiv article](https://arxiv.org/html/2306.17454) | Complete panel or source PDF from a licensed version. Confirm the figure credit and preserve the mass and redshift axes and cooling-threshold annotation. |
| Olex et al. (2025), V-web classification, arXiv v1 Fig. 7 | UWA lists CC BY alongside a general publisher copyright note. The exact arXiv v1 separately lists CC BY 4.0, and Fig. 7 shows the authors' classification at the constant-volume threshold. A journal-version panel and its terms were unconfirmed. Source downloads were denied. [UWA record](https://research-repository.uwa.edu.au/en/publications/a-universal-physically-motivated-threshold-for-hessian-based-cosm/), [arXiv v1](https://arxiv.org/html/2412.09531v1) | Complete Fig. 7 with legend from the licensed arXiv version or exact journal-version rights and file. |
| Naidoo et al. (2023), constrained local simulations, arXiv v2 Fig. 5 | The exact arXiv v2 identifies CC BY 4.0. Fig. 5 and its caption describe the authors' density maps and displacement arrows. Source downloads were denied. No rights determination was made for the APS figure. [arXiv v2](https://arxiv.org/html/2209.14386v2), [APS article](https://doi.org/10.1103/PhysRevD.107.043533) | Complete Fig. 5 from arXiv v2 with shared colour scale and coordinate units, or a cleared original file from the authors. |
| Drozda et al. (2025), counts-in-ellipsoids diagram and distributions | The arXiv anisotropic counts-in-cells record identifies CC BY 4.0. The exact journal figure terms and the source version of the existing screenshot are unconfirmed. No full panel was acquired. [arXiv preprint](https://arxiv.org/html/2506.01762), [APS paper](https://doi.org/10.1103/71cc-223l) | Complete Fig. 1 from the licensed preprint or a cleared original file. |
| COWS journal Fig. 1 or 2 | The institutional record provides an article copy. Journal-figure reuse terms and a standalone figure were unconfirmed. The first-party repository outputs above were acquired and licensed independently. [UCL record](https://discovery.ucl.ac.uk/id/eprint/10165841/) | Optional journal panel with version-specific reuse terms. |

## Sprint 05 review captures — 16 December 2026

The three PNGs in `_review/sprint-05/` are Chromium screenshots of this branch’s local Quarto render, excluded from the published site. The preview clock straddles midnight in Warsaw after the stated deadline. No scientific figures or third-party media were added.

| File | View | Capture dimensions |
| --- | --- | --- |
| `home-open.png` | Homepage links on the closing day | 650 × 167 |
| `home-closed.png` | The same links after expiry | 650 × 167 |
| `people-mobile.png` | Working with us and the vacancy at a 390 px viewport width | 390 × 462 |

## Public CV · 16 December 2026

- `assets/W_Hellwing_CV.pdf` is the two-page public edition generated from the Quarto rendering of `cv.qmd` and the shared award records. The local generator uses Chromium with Liberation Sans and Liberation Serif. See [maintenance instructions](CONTRIBUTING.md) and [public records](EDITORIAL_SOURCES.md).
- `assets/Hellwing_CV_04_2024.pdf` remains the unmodified historical edition. The two URLs served identical files before this update. The historical SHA-256 is `16f4582cc7775c5a4e8e710fd177624ddc1b2ab6b823cb8cf4f00686cfd0d51b`.

## Sprint 07 review captures · 17 December 2026

Chromium captures of the local Quarto build in `_review/sprint-07/`. These images are for review on GitHub and stay outside the published site. No scientific figures or image rights changed.

| File | View | Capture dimensions |
| --- | --- | --- |
| `publications-desktop.png` | Entry points into the three research strands | 1366 × 920 |
| `filter-mobile.png` | Search for Drozda 2025, filtered to articles | 390 × 844 |
| `research-mobile.png` | Halo environments and the predicted annihilation boost | 390 × 844 |

## Sprint 08 · 17 December 2026

The original 1200 × 630 sharing image at `assets/share-card.png` uses the site colours, WH monogram and text in Liberation Serif and Liberation Sans. It contains no photograph, third-party illustration or simulation data. To regenerate it, render `scripts/share-card.html` in Chromium with the Liberation fonts installed, a 1200 × 630 CSS pixel viewport and device scale factor 1. Capture the viewport as a PNG. The image is referenced by metadata only.

Chromium captures of the local Quarto render in `_review/sprint-08/` are for review on GitHub and excluded from Pages.

| File | View | Capture dimensions |
| --- | --- | --- |
| `teaching-desktop.png` | Course descriptions and syllabus links | 1366 × 920 |
| `contact-mobile.png` | Academic email, research and press routes | 390 × 844 |
| `outreach-mobile.png` | Podcast listings on a narrow phone | 390 × 844 |

## Home and the COCO resolution diagram · 17 December 2026

- Home reuses the same 488 × 529 pixel, 70,471-byte `assets/portrait.jpg` as Profile. The original framing, aspect ratio and colours are retained. The existing credit and reuse limits at the start of this register still apply.
- `assets/science/coco-resolution.svg` is an original 600 × 240 vector counting diagram for this site. Its two regular arrays represent rounded particle counts at a common mass of 10⁸ h⁻¹ M☉. The amber array contains 4 × 4 marks and the mint array contains 29 × 30 + 11. The positions and colours carry no spatial or density information. Adjacent labels, image alternative text and a caption give the comparison in words.
- Numerical inputs and calculation are documented in [editorial sources](EDITORIAL_SOURCES.md#group-research-and-coco-resolution--17-december-2026). The [Virgo density maps](https://virgo.dur.ac.uk/2016/02/25/COCO/) are linked at source. The two simulation images below come from a different source.

### COCO density and velocity maps

Jessi Cisewski-Kehe, Brittany Terese Fasy, Wojciech Hellwing, Mark R. Lovell, Paweł Drozda and Mike Wu (2022), *Differentiating small-scale subhalo distributions in CDM and WDM models using persistent homology*. [Figure 1, page 3 of arXiv:2204.00443v1](https://arxiv.org/pdf/2204.00443v1#page=3). The [preprint](https://arxiv.org/html/2204.00443v1) identifies the [Creative Commons Attribution 4.0 International licence](https://creativecommons.org/licenses/by/4.0/). The figure has no separate credit or exception. The source is the licensed preprint.

| File in `assets/science/` | Panel | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| `coco-cdm.jpg` | 1a · COCO-CDM | 918,731 | `c1492238d87d0e8fafc30eadfd6a01ddc6c5d298f40aaf040929ee33d0e43266` |
| `coco-wdm.jpg` | 1b · COCO-WDM | 775,928 | `b6cc13d76c5d7d260db8f729c5c6c58b4d42d3251e97b37e5554fb6dd7189ca5` |

Both 1080 × 1080 JPEGs are unmodified embedded images extracted with `pdfimages -all -f 3 -l 3` (objects 138 and 139). The source PDF has SHA-256 `1daad290f97ba8dfed6c0ecd21c9103c85354a61b39c9ac1754a42676412cc48`. The website supplies new labels, alternative text and a caption. It preserves the full field, colours and circles at every display size. The single-panel views use an identical scale. Links open the original images.

## Sprint 09 review captures · 17 December 2026

The seven WebP files in [`_review/sprint-09/`](_review/sprint-09/) show the [Quarto render reviewed in Chromium](https://github.com/HellWing/hellwing.github.io/actions/runs/50025669743/job/154210092870) at [a6008e8](https://github.com/HellWing/hellwing.github.io/commit/a6008e855a0fa71d14ea9b0819de2716e928c2ac). The Home, People and COCO pairs use 1366 × 900 and 390 × 900 viewports. The COCO particle diagram uses 1200 × 900. These are review images for GitHub, excluded from Pages.

The portrait credit and use on this site remain as recorded above. The COCO screenshots show the [Cisewski-Kehe et al. (2022) maps](https://arxiv.org/pdf/2204.00443v1#page=3) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), scaled and recompressed within the browser captures. The particle diagram is the schematic documented above.

## Photography review · 17 December 2026

Wojciech A. Hellwing supplied these eleven photographs from his collection and approved their publication on this site on 17 December 2026. Individual photographer credits were not supplied. No general reuse licence is implied. WebP derivatives preserve framing, omit EXIF and XMP, and use the stem below with `.webp` and `-small.webp` in `assets/photos/`. The original files stay private.

| Stem | Caption | Date and place | Full and small dimensions |
| --- | --- | --- | --- |
| jungfrau | Crossing the glacier | Jungfrau region, Switzerland · July 2026 | 1800x1354 / 820x617 |
| fleischbank | At the belay | Fleischbank, Austria · August 2022 | 1200x1600 / 615x820 |
| tatra-ropes | Looking down the pitch | Tatras · February 2024 | 901x1600 / 462x820 |
| tatra-frost | “Full Scottish conditions” | Tatras · March 2025 | 1201x1600 / 616x820 |
| rock | On the rock | July 2023 | 901x1600 / 462x820 |
| annapurna | On the Annapurna Circuit | Nepal · April 2024 | 1800x457 / 820x208 |
| group-dinner | Group dinner during Adi Nusser’s visit | Warsaw · 6 June 2024 | 1800x1012 / 820x461 |
| olex-eas | Edward Olex presenting his work on baryon acoustic oscillations | EAS Annual Meeting, Lausanne · 3 July 2026 | 1800x1354 / 820x617 |
| hunde-defence | Feven Markos Hunde’s doctoral defence | CFT PAN, Warsaw · 23 October 2026 | 716x1600 / 367x820 |
| krakow-school | Cosmological simulations | 3rd Cosmology School, Kraków · 12 July 2017 | 901x1600 / 462x820 |
| swieradow | From black holes to dark energy | Świeradów-Zdrój · 2 October 2020 | 1800x1012 / 820x461 |

## Research plots and video links · 17 December 2026

The original SVG plots in `assets/halo-environment.js` evaluate published fits from [Hellwing et al. (2021), Tables I and II](https://arxiv.org/pdf/2011.08840v3#page=8). With x equal to the selected mass divided by the break mass, the relations below apply for x ≤ 1. The lines show fitted trends. Neither individual halo measurements nor uncertainties on the parameters are inferred.

| Quantity | Filaments | Voids |
| --- | --- | --- |
| Median c₂₀₀ against M₂₀₀ | 9.97 × x^(-0.076) | 9.72 × x^(-0.046) |
| Mean half-mass redshift against friends-of-friends mass | 2.54 × x^(-0.09) − 1 | 2.37 × x^(-0.032) − 1 |

The [Local Volume film](https://www.clues-project.org/cms/images-and-movies/local-volume/) credits Peter Creasey, Cecilia Scannapieco and the CLUES team. [Cosmic web stripping, film 4](https://www.clues-project.org/cms/images-and-movies/cosmic-web-stripping/) credits Alejandro Benítez-Llambay, Mario Abadi, Julio Navarro and the CLUES team. The [lecture](https://www.youtube.com/watch?v=avNSpOe1UsA) is hosted by Cosmology School. All three are external links. The site stores no video, poster or player.

### COCO and COLOR maps

Original PNGs from [Hellwing et al. (2021), Figs. 1–2](https://arxiv.org/pdf/2011.08840v3#page=3), obtained from the [v3 author source archive](https://arxiv.org/src/2011.08840v3). Each file is identical to the corresponding author original. The names have changed for the website. The site owner authorised these five files on 17 December 2026 with credit to Hellwing et al. (2021), Figs. 1–2. No general reuse licence is implied.

| Website file | Paper | Pixels | SHA-256 |
| --- | --- | --- | --- |
| `assets/science/web-density.png` | 1, left | 898 × 899 | `74a2a63c492277fccdb9c2fe99f8dbf1826dd258056a5134446ac301d3442d0a` |
| `assets/science/web-nexus.png` | 1, right | 714 × 714 | `45ebf3bf3fb04920ab6c34b4775ca823b8d7acbcedc79008bfdf26b365bac40d` |
| `assets/science/web-filaments.png` | 2, upper right | 714 × 714 | `379da870f776a83c534a5cca9761edb55f676e0e6f04f029476e6a23e3d8425e` |
| `assets/science/web-walls.png` | 2, lower | 714 × 714 | `fc0dbe800b0244b537fc25bab996c7d9a4798310bc2c6af3db070bdee8e6e92c` |
| `assets/science/web-nodes.png` | 2, upper left | 637 × 632 | `ff1fb3f12865373ee84eec2e6552d2d2a55017a8435021999ddb6e20f7a81df7` |

## LUCID and the COLOR simulation

Checked 19 December 2026. Feven Markos Hunde, Oliver Newton, Wojciech A. Hellwing, Maciej Bilicki and Krishna Naidoo (2025), [Caught in the cosmic web](https://doi.org/10.1051/0004-6361/202452246), A&A 700, A65. The [published PDF](https://inspirehep.net/files/99f96869bf69b5ab5c0ebc3a3f3b4910) specifies [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) on p. 1. PDF SHA-256 `9cf294e5d3403e5e04e96d391de1cb9279f6b09fc038f491e0ad056d2686dce4`.

- `assets/science/color-haloes.png` is the RGB image extracted with Poppler pdfimages from Fig. 1, p. 4. Original framing, labels, scale bar and colours retained. 2379 × 1937 px, SHA-256 `fe03b0efcbb7333e3790f66c08380159162228d3c802ad2668232f3d79c175f4`. The three individual examples differ in mass and illustrate the environments only.
- `_lucid-haloes.md` tabulates approximate readings of the published Fig. 2(b), p. 6, upper panel. The plotted samples are the orange diamonds, blue circles and dark red squares. The alternative [arXiv v2 PDF](https://arxiv.org/pdf/2409.09226v2#page=5) has different pagination. The slider follows the cumulative counts in the figure. Table 4 uses a separate threshold.
- To reproduce the readings, use PDF coordinates in points from the top left. The 1% and 10% ticks lie at x = 274.3719 and 355.7252. The 1 and 0.1 per host ticks lie at y = 129.9735 and 168.2305. For each resolved marker use `10^((x − 274.3719) / 81.3533)` percent and `100 × 10^((129.9735 − y) / 38.2570)` subhaloes per 100 hosts. Convert both error bar endpoints before taking half the difference for the bootstrap standard deviation. Check each transformed mean against the midpoint of the transformed endpoints before rounding.
- `assets/lucid-haloes.js` reads the displayed table. It changes the bar scale with the threshold and retains a common zero across environments. No extrapolation or interpolation is applied.

## Cosmic web in the LUCID introduction · 19 December 2026

[CLUES dark matter gallery](https://www.clues-project.org/cms/images-and-movies/dark-matter/) · [Box 64-186592, labelled map](https://www.clues-project.org/misc/images/darkmatter/slice_box64-medium-labels.png). Image by S. Gottlöber, G. Yepes, A. Klypin and A. Khalatyan, CLUES project. The site owner, a member of CLUES, approved use on this site with attribution on 19 December 2026. No general reuse licence is implied.

`assets/science/clues-box64.png` is the original 800 × 800 PNG, unchanged apart from its filename. SHA-256 `da5f127434c5beba1db8bf9f75096cf35e0a2888efaa90bde4713c1c73e6dab8`. The Local Group and Virgo labels belong to the simulation. The inline and full-size views use the same file. The separate HESTIA link opens Fig. 1 of the paper.

## COLAB and HESTIA · 20 December 2026

Oliver Newton et al. (2023), [The Undiscovered Ultradiffuse Galaxies of the Local Group](https://doi.org/10.3847/2041-8213/acc2bb), ApJL 946, L37, Fig. 2, p. 3. © 2023 the authors, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) as stated on p. 1 of the [journal PDF](https://iopscience.iop.org/article/10.3847/2041-8213/acc2bb/pdf). PDF SHA-256 `6d422407ae6163a87d058c564aae82ddc3d9ba7b2d80a06e49d7e40aba1339a5`.

- `assets/science/colab-hestia.jpg` is the original JPEG stream extracted using `pdfimages -j` (object 137, 1000 × 1000 px). No recropping, resampling or recolouring. SHA-256 `2f4efc0df57b25b32e632732a747c5fc76b5b8cb5cb3383413e1f6b37c9b4588`.
- `_colab-hestia.md` reproduces the separate vector scale bar and the centres of all 15 cyan circles from Fig. 2. In page coordinates measured in points from the top left, subtract the image origin (48.414, 398.964) from each circle centre and multiply by 1000 / 240.072. Round to 0.01 image pixels. The scale label is reset and the marker strokes are brighter and slightly thicker for small screens. Readers can switch the circles on or off without scripting.
- These are the projected positions in the single 17_11 simulation. Some circles overlap. They do not indicate survey detections or the normalised counts in Table 2.

## VErTIGO and the ELEPHANT simulations · 20 December 2026

Mariana Jaber, Wojciech A. Hellwing, Jorge E. García-Farieta, Suhani Gupta and Maciej Bilicki, [Dynamics of pairwise motions in the fully nonlinear regime in LCDM and modified gravity cosmologies](https://doi.org/10.1103/PhysRevD.109.123528), Phys. Rev. D 109, 123528 (2024). The interactive chart is a redraw of the simulation measurements from [arXiv:2312.00472v2, Fig. 4, upper panel, p. 7](https://arxiv.org/pdf/2312.00472v2#page=7). [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) applies to the [preprint](https://arxiv.org/abs/2312.00472v2). PDF SHA-256 `2474deb53a8592d0ee8221605f80786c08f215011673b7ebb7209a5bab5bd7cb`.

- `_vertigo-infall.md` presents approximate peak mean infall speeds and one standard deviation across five realisations per model. The markers and error bars are read from the plotted simulation points. The dotted analytic solutions and the lower panel are excluded.
- To reproduce the values, read the vector error bars at x = 348.1002, 459.3146 and 533.4576 points (z = 0, 0.3, 0.5). In points measured down from the top of the page, y = 166.9773 and 75.2301 correspond to 250 and 400 km/s. Set k = 150 / (166.9773 − 75.2301). For each bar, convert its midpoint y to 250 + (166.9773 − y) × k and multiply its half-height by k. Check the midpoint against the marker. Round both values independently to the nearest km/s.
- The display uses the same 250–400 km/s axis at each snapshot. Values are approximate readings of a published graphic. The percentages in the prose come from the authors’ text, independent of display rounding.

## LUSTRE density maps · 20 December 2026

Krishna Naidoo, Wojciech A. Hellwing, Maciej Bilicki, Noam Libeskind, Simon Pfeifer and Yehuda Hoffman, [Constrained simulations of the local Universe with Modified Gravity](https://doi.org/10.1103/PhysRevD.107.043533), Phys. Rev. D 107, 043533 (2023). The three panels in `_lustre-maps.md` are crops of [Fig. 5, p. 9](https://arxiv.org/pdf/2209.14386v2#page=9) from the [arXiv:2209.14386v2 preprint](https://arxiv.org/abs/2209.14386v2), licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). PDF SHA-256 `609db5bbce537081404e86de8606f8b33abd86c4767cbf9cc4b9f656fcde9fb0`.

Each PNG is a 467 × 467 pixel crop rendered directly with pdftocairo at 288 dpi. Coordinates start at the upper left of page 9. Cropping excludes the surrounding axes, colour scale and other panels. The embedded labels, observer cross, colours and arrows are retained. The projection at redshift zero spans 100 h⁻¹ Mpc and includes particles within 10 h⁻¹ Mpc of SGZ = 0 in the first realisation. See the [description on p. 7](https://arxiv.org/pdf/2209.14386v2#page=7).

| File under `assets/science/` | Panel | Origin (x, y) | PNG SHA-256 |
| --- | --- | --- | --- |
| `lustre-reference.png` | ΛCDM, bottom left | 399, 734 | `f33087ab11162cec09c6a5a35a0ae4d051352069a475760309f8e1f95287e5bf` |
| `lustre-n1-shared.png` | N1 with ΛCDM initial conditions, bottom centre | 920, 734 | `2104ae4dacda162659d8dcae73c2a727fcc7b70a7b6d861e8bee1d659c2147fa` |
| `lustre-n1-reconstructed.png` | N1 with N1 initial conditions, top centre | 920, 235 | `dceceb46ebe02f519b0cc8b3d6bf3f1da765d3b5b06635265561e3963be9f27a` |

## Linear growth at three wavelengths

20 December 2026. The original HTML and CSS chart in `_gravity-growth.md` uses twelve approximate numerical readings of the four solid curves in [Fig. 1, right panel, p. 3](https://arxiv.org/pdf/1811.09197v1#page=3) from César Hernández-Aguayo, Jiamin Hou, Baojiu Li, Carlton M. Baugh and Ariel G. Sánchez, [Large-scale redshift space distortions in modified gravity theories](https://doi.org/10.1093/mnras/stz516), MNRAS 485, 2194–2213 (2019). PDF SHA-256 `7d053055a617485426a472f9f087bcf09faa4067f66a2b825fadf525c8a02768`. No original artwork is embedded.

- The right panel shows 100 × (f_model/f_GR − 1) after conversion to per cent. Use the solid curves at redshift zero. The left panel shows the growth factor D, a different quantity.
- Measure x and y in points from the top left of page 3. For k in h Mpc⁻¹, x = 508.6525 + 60.8298 log₁₀(k). Interpolate y along each plotted line segment at x. The 0 and 20% ticks are at y = 280.1872 and 107.5090. The percentage is (280.1872 − y) / 8.63391. Round once to one decimal place. The display has a common range of 0–16%.
- Convert λ = 2π/k to millions of light-years using h = 0.697 and 1 Mpc ≈ 3.26156 million light-years. Round the wavelength labels to one significant digit. The two nDGP curves are horizontal in this linear calculation. The chart makes no assumption that the F and N choices have equal growth rates.

| k | x | Wavelength in million light-years | F6 | F5 | N5 | N1 |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.30 | 476.8459 | 98.0 | 6.3% | 15.2% | 1.8% | 6.5% |
| 0.10 | 447.8227 | 294.0 | 1.0% | 6.8% | 1.8% | 6.5% |
| 0.03 | 416.0161 | 980.1 | 0.1% | 0.9% | 1.8% | 6.5% |

## ELEPHANT density fields · 20 December 2026

The site owner confirmed permission to reuse these five panels with credit to Suhani Gupta on 20 December 2026.

Suhani Gupta (2023), *Linear and non-linear statistics of the cosmic density field in modified gravity cosmologies*, PhD thesis, CFT PAN, [Fig. 1.4, printed p. 29](https://www.cft.edu.pl/wp-content/uploads/2024/12/65649f371b99c2b863e285be_DOCTORAL_THESIS_SUHANI_GUPTA_compressed-4.pdf#page=61). The linked institutional PDF is compressed. The crops use the full-resolution edition of the same figure (PDF SHA-256 `7e0069e82dcea276703b02b3cafc4d3387c8a58a0f6263cc1c72105831900df9`). Credit and source link appear in `_elephant-web.md`.

Extract the five 1920 × 1440 RGB panels on PDF page 61. In each, take the same 1104 × 1104 square starting at (325, 176) from the upper left to exclude the axes, border and colour bar. Encode as lossless WebP. The decoded RGB values match the original crops exactly. Both difference maps are the author’s original results. No subtraction of colour values, interpolation or recolouring enters the assets.

| File under `assets/science/` | Original panel | WebP SHA-256 |
| --- | --- | --- |
| `elephant-gr.webp` | Top · ΛCDM | `4d4d6318624f32b9f2ed0b55b4a447cf3dc2ca22f39c38f815eac9175eb9422a` |
| `elephant-f5.webp` | Middle left · F5 | `f3829ae1527d844ab1cdebc07d5283f73e88cddad92e2bbfc1d315788511fe22` |
| `elephant-n1.webp` | Middle right · N1 | `a49ef36429ac86ff2d7309d8fdb1cb7454997890013ec667fc6f3cceaeead2ce` |
| `elephant-f5-difference.webp` | Bottom left · F5 minus ΛCDM | `05ff0bb8f89dd9e3155ab0c19c226ba067be0fbebc712a8807af5be6959f4b06` |
| `elephant-n1-difference.webp` | Bottom right · N1 minus ΛCDM | `9d4df540cb26d95133110b0c26fc6ca796f2af95ec86edd7e13dd173e7d49599` |
