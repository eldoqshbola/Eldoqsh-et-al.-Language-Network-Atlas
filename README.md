# Eldoqsh et al. — Language Network Atlas

A task-resolved atlas of language function localized by **direct cortical stimulation**, rendered in MNI152 space and labelled with CerebrA. The release has two parts that answer two different questions, and reading it correctly depends on knowing which one you are looking at.

| | **Site census** (frozen package) | **Probability atlas** (interactive viewer) |
|---|---|---|
| Question | *Where has a positive response ever been elicited?* | *Where do patients agree?* |
| Unit | One marker per positive site × function | Per-voxel rate: patients positive ÷ patients sampled |
| Coverage rule | None — every positive site appears | Voxel shown only where ≥2 patients were sampled |
| Denominator | 343 sites, 23 patients, 889 observations | Max 13 patients sampled at any voxel; far fewer at most |
| Best for | Coverage, task yield, per-site provenance | Consensus, regional rates, figure-ready surfaces |
| Not valid for | Claiming a rate or a probability | Claiming a site exists, or counting sites |

Neither is a subset of the other in a way a reader can infer. **Quote the census for existence and yield; quote the probability atlas for rates.** Do not caption a figure from one using numbers from the other.

---

## The cohort funnel

Every number below is asserted by the build script before it will export, and is reproducible from the frozen input.

```
1,642 stimulation site records          38 patients   (frozen post-2012 input)
   └─ 1,541 primary-atlas eligible
        └─ 343 unique positive sites    23 patients   (coordinate-localized, language-positive)
             └─ 889 site × function positive observations across 9 functions
```

Historical-cohort and sensitivity-only coordinate layers exist in the source table but are **excluded** from the primary overlay: their task batteries and coordinate provenance are not comparable, so pooling them would silently mix denominators.

Hemispheric support is asymmetric — **21 of 23 patients contribute left-hemisphere positives, 2 contribute right.** Any right-hemisphere statement in either artifact rests on that.

---

## Function-level yield

| Function | Positive sites | Patients | Leading CerebrA regions |
|---|---|---|---|
| Visual Naming | 282 | 22 | Middle Temporal; Superior Temporal |
| Auditory Naming | 159 | 21 | Middle Temporal; Superior Temporal |
| Reading | 154 | 18 | Superior Temporal; Middle Temporal |
| Repetition | 83 | 17 | Superior Temporal; Middle Temporal |
| Written Comprehension | 66 | 14 | Superior Temporal; Middle Temporal |
| Word Generation | 56 | 7 | Rostral Middle Frontal; Pars Triangularis |
| Auditory Comprehension | 51 | 14 | Middle Temporal; Superior Temporal |
| Category Generation | 20 | 9 | Superior Temporal; Pars Triangularis |
| Visual Comprehension | 18 | 6 | Superior Temporal; Middle Temporal |

**Read this column with care.** Site counts confound *how often a task was tested* with *how often it was positive*. Visual naming leads partly because it is tested most. This is exactly why the viewer offers **Preference** ranking, which rescales each task by its own 90th-percentile rate so less-tested tasks remain visible; under **Raw rate**, visual naming dominates roughly three quarters of the network and the rest disappear.

---

## How to get value out of it

### 1. Choose an intraoperative task battery, not just naming

**71.7% of positive sites (246 of 343) are positive for more than one function** — 59 sites for four functions, two sites for seven. A battery of visual naming alone will mark those sites but tell you nothing about what else is at risk there.

Practical read: open the nine-panel function-specific figure, or isolate one channel at a time in the viewer, and ask which tasks contribute *unique* territory rather than duplicating naming. Word generation is the clearest case — it is the only function whose leading regions are frontal (rostral middle frontal, pars triangularis) rather than temporal, on 56 sites from just 7 patients.

### 2. Prioritize limited stimulation time

Use the pooled **Regions** table (summed patients responding ÷ summed patients sampled, over region voxels sampled in ≥2 patients). It is independent of the surface threshold, and it reports both sampled volume and the largest number of patients sampled anywhere in the region — so you can see how much each rate actually rests on before you act on it.

Sort by rate, then discard any row whose maximum sampling depth is 2 or 3. A 100% rate on two patients is not a finding.

### 3. Distinguish "no response" from "never tested"

This is the atlas's most useful and most abused property. A region can be blank because stimulation there was reliably negative, **or** because nobody was ever sampled there. The two are indistinguishable on the surface view. Always check sampling depth in the Regions readout before treating absence as evidence of safety.

### 4. Set the threshold to the claim you are making

- **≥10%** — maximal sensitivity; use for "consider testing here," not for "this is language cortex."
- **≥25%** — reasonable default for descriptive figures.
- **≥50%** — restrictive; in a cohort this size, few voxels survive with meaningful depth.

Whenever you quote a peak rate, quote the companion figure the viewer provides: **peak rate restricted to voxels sampled in ≥5 patients.** Unrestricted peaks reach 100% in thinly sampled cortex as an arithmetic artifact of small denominators, not as a biological result.

### 5. Treat every region label as approximate

Two structural cautions, both inherent to the atlas rather than to this implementation:

- CerebrA's cortical parcels **include the white matter beneath each gyrus** (851 cm³ across both hemispheres, far more than a grey-matter ribbon). A site labelled *Superior Temporal* may be sitting in the white matter under it.
- Site maps are dilated spheres, so single sites **straddle two or three parcels**. The region breakdown deliberately shows that spread instead of forcing a winner. Do not collapse it to one label for a table.

### 6. Export figures reproducibly

The viewer exports PNG from fixed camera positions (L LAT, R LAT, SUP, INF, ANT, POST, 3/4). Record the display mode, ranking, threshold, and anatomy setting in every figure caption — three of those four change the surface, and a caption without them is not reproducible.

---

## What this atlas is not

- **Not an electric-field model.** Markers and surfaces are task-positive stimulation locations, not field estimates.
- **Not a patient-specific prediction.** No resection margin, no individual risk estimate follows from a group rate.
- **Not an independent sample.** Site counts are descriptive; multiple sites come from the same patient, and patients contribute between 1 and 30 sites each.
- **Not a substitute for mapping.** It generates hypotheses about where and what to test. It does not replace testing.

---

## Files

```
input/
  Post2012_Site_Level_Primary.csv          frozen deidentified site-level input (1,642 rows)
  CerebrA_Display_Mask_Repaired_...nii.gz  display surface only; does not affect coordinates
outputs/
  Language_Network_Task_Positive_Coordinates.csv   889 rows; raw + display coordinates both kept
  Language_Network_Function_Summary.csv            per-function counts, patients, colors, regions
  Language_Network_3D_Combined_300dpi.png          four-view overlay, 4800×2700
  Language_Network_3D_Function_Specific_300dpi.png nine-panel per-function map
  Language_Network_3D_Manifest.json                counts, mesh size, SHA-256 checksums
Language_Network_3D_Map.pdf                two map pages + line-numbered source appendix
generate_language_network_3d.py            standalone generator
requirements.txt                           pinned dependency versions
```

Coordinates are stored twice on purpose. `MNI X/Y/Z` are the validated source coordinates. `Display MNI X/Y/Z` carry a deterministic offset of at most **2.2 mm**, applied only so that coincident colors at multi-function sites remain distinguishable. **Analyse the raw columns; render the display columns.**

---

## Reproducing the frozen outputs

```bash
python -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python generate_language_network_3d.py
```

On Windows substitute `.venv\Scripts\python.exe`. The script rebuilds both 300-dpi figures, both CSVs, the PDF, and the checksum manifest. It **asserts the 343-site / 889-observation denominator and requires nine unique task colors before exporting**, so a silent change in the input surfaces as a build failure rather than as a quietly different figure. Compare `outputs/Language_Network_3D_Manifest.json` checksums against your rebuild to confirm a byte-identical result.

The brain surface is 97,272 triangles, isosurfaced from the supplied display mask.

---

## Open reconciliation items

Two scope differences between the two artifacts should be resolved before the release is cited. Both are documentation gaps, not errors.

1. **Task count.** The viewer states that 8 language tasks compete in the mosaic, with summary and rescue maps inactive. The frozen package defines and asserts **9** functions. State which function is treated as a summary map in the viewer, and why.
2. **The number 13.** In the viewer header, `patients 13` sits beside `space MNI152 2 mm` and reads as cohort size; the Method panel defines it as the *maximum patients sampled at any voxel*. A reader who never opens Method will report this study as n = 13. Relabel it (for example, `max coverage 13 patients`) and display the cohort n beside it.

---

## Interactive coverage atlas (`language_coverage_atlas.html`)

A single self-contained file — no build step, no network requests. Three views share one set of controls (task, layer, depth floor), so any exported figure is fully described by those three parameters.

**Surface.** WebGL2. A 44,072-vertex cortical surface marching-cubed from the 1 mm CerebrA atlas, restricted to the 31 cortical parcels per hemisphere so cerebellum and brainstem never occlude temporal cortex. Normals are verified outward against the volume gradient rather than assumed from winding. Per-vertex curvature drives a sulcal/gyral texture, and two-scale ambient occlusion is baked in.

**Slices.** Orthogonal axial/coronal/sagittal at 2 mm with parcel outlines and a click-and-drag crosshair.

**Linked.** Both at once, locked to the same point — click either and the other follows.

### The four states

| State | Meaning |
|---|---|
| **Never stimulated** (neutral grey) | Denominator zero. Nothing is known here. Not a negative finding. |
| **Under-powered** (warm grey) | Sampled in fewer patients than the depth floor. A rate would be arithmetic. |
| **Tested, no response** (steel blue) | Stimulated at adequate depth with zero deficits — *evidence of absence*, with n stated. |
| **Rate** (yellow → dark red) | Responding ÷ sampled, binned in five steps. |

The palette is semantic: **warm means a response was elicited, cool means tested without one, grey means untested.** Rate is binned rather than continuous because five discrete steps can be read off a curved cortical surface reliably and a gradient cannot. "Under-powered" is deliberately outside the warm family so it can never be misread as a rate.

### Anatomical labelling

Parcel outlines are drawn on both the surface and the slices. Region names are placed at each parcel's surface centroid and shown only when that parcel's own normal faces the camera, so medial structures never caption a lateral view. Three modes: off, key language regions with coverage above 2% for the selected task, or all parcels. Collision rejection is width-aware and the count is capped, so labels never stack.

### Surface projection

Each vertex takes the strongest-sampled voxel within **one 2 mm voxel step** — resolution-matched to the analysis grid. A wider search lets a sulcal fundus inherit coverage from a site on the gyral crown above it, which inflates apparent coverage; at 4 mm the covered fraction rose from 50% to 59% for that reason alone. Surface coverage (50% of cortical vertices) legitimately exceeds volumetric coverage (32% of mask voxels), because stimulation happened on the surface while the mask includes deep white matter nobody touched. Both numbers are shown, labelled.

### Site markers

Positive sites are snapped to the nearest surface vertex and lifted 1.6 mm along its normal, so none float in space (median snap distance 2.1–3.3 mm by task). Intraparenchymal and depth-electrode contacts are drawn hollow so they cannot be mistaken for cortical-surface sites.

### Clinical interpretation panel

For the marked point: a headline verdict with a status pill, a **Wilson 95% interval** (a normal approximation is unusable at n=2), every one of the eight tasks tested at that location with its own numerator and denominator, the parcel's pooled rate and sampled fraction, and an explicit list of what the point does and does not support. The wording changes with the state — an untested voxel says so and recommends intraoperative testing rather than offering a number; a zero-response voxel gives the upper confidence bound so absence is not oversold.

### Rebuilding

```bash
python3 extract.py         # voxel payload + region x task table -> payload.json
python3 enrich.py          # surface, curvature, boundaries, labels, sites -> surface.json
python3 build_platform.py  # inject both into template.html -> the atlas
```

`nii.py` is a dependency-free NIfTI-1 reader, so the chain needs only numpy, scipy, scikit-image, pandas and openpyxl. `raster2.py` reimplements the fragment shader in numpy, which is how the shading was verified without a browser.

Needs WebGL2 and `DecompressionStream` (Chrome/Edge/Firefox, Safari 16.4+). Both fail with an explicit message and the slice view keeps working.

### Letterhead and identity

No header band. The atlas title sits on the left with the three marks right-aligned in ascending scale — **Dr. Bola Shafek Eldoqsh at 34 px, Human Brain Mapping at 38 px, University of Pittsburgh at 46 px** — directly on the page ground with nothing behind them.

The personal mark is a **horizontal lockup composed from the original artwork**: monogram, name and title as one asset. The supplied lockup is stacked, so at header height its name line falls to about 5 px and becomes unreadable; recomposing horizontally at roughly 5:1 keeps the name legible at 34 px while letting the mark be the smallest of the three. The name and title are cropped from the original rather than re-typeset, so the typography is exactly as supplied.

Because the marks sit on a dark ground with no band, the build generates **reversed variants**: dark cool ink (HBM's navy, Pitt's blue) is lifted to near-white with its relative shading preserved, deep brown is lifted to a warm cream, and gold is retained and brightened slightly. The originals are unusable here — navy on `#0d1218` is nearly invisible. These are synthesised from the supplied files, so if official reversed artwork exists for either institution, swapping it in is a one-line change in `logos.json`.

**Capture** exports a PNG with the same letterhead and reversed marks, then everything the dataset knows about the marked location: the labelled surface with its legend, the three slices with their coordinates, the verdict with a Wilson interval, all eight tasks with their own numerators and denominators, the parcel's volume and sampled fraction with pooled rates at all four depth floors, whole-cohort battery yield, the cohort and coverage funnel, a square-root-scaled depth histogram, the stimulation protocol parameters, and reading notes whose wording follows the state of the point.

### Label stability

Labels are persistent DOM elements whose transform and opacity are the only things that change. Four mechanisms keep them steady, and the fourth was the one that mattered most:

- **Per-frame collision resolution.** Placement is resolved every frame against measured text widths, not on the throttled gate pass. Resolving only on the gate pass was the visible defect: positions move continuously, so a set that did not overlap when it was chosen drifts into itself within a few frames and labels overprint each other. Measured over a 180-frame rotation, overlapping label pairs fell from **1.50 per frame to 0.00**, with the visibility-toggle rate unchanged at 0.13/frame — the overlaps went away without reintroducing blinking.
- **Stickiness.** A label that fails its gates survives four frames at full opacity before fading. An earlier version dimmed it to 35% the moment a gate failed, which produced a visible pulse on every pass.
- **Vertex hysteresis.** A label stays on its chosen vertex unless another scores 0.10 better, and a position change beyond 46 px snaps instead of sliding. Without this the chosen vertex changed almost every pass and the label slid, which reads as flicker even though it never disappears.
- **Order stability.** Priority prefers labels already on screen, so a visible label is never displaced by a newcomer with a marginally better score.

Visibility changes over a 180-frame spin fell from 161 to 32 (an 80% reduction) once stickiness and throttling were added; per-frame collision resolution then removed the remaining overprinting.

### Controls on the preview

Spin with its speed slider, Sites, and Capture sit in a compact bar in the bottom-right corner of the view. The insular cutaway, its depth slider, view presets, hemisphere isolation, texture, outlines, colour strength and view-PNG export remain in the left rail, where they have room to be labelled.

### Phone and desktop

`Auto` picks a layout from viewport width and pointer type and re-evaluates on resize and rotation; `Phone` and `Desktop` override it either way, so a phone can request the full desktop layout and a laptop can preview the phone one.

**Order, not just width.** In the desktop grid the control rail precedes the viewer in the DOM. Collapsed to one column that meant scrolling past every control to reach the brain, which is why the desktop layout felt more usable on a phone than the phone layout did. On a phone the cards are reordered so the surface comes first, then Task, then Layer, then the crosshair readout — everything needed to look at a point sits above the fold on a 390×844 screen. Task becomes a horizontal chip row and Layer a three-way segment, each costing one line instead of eight.

**The camera fit was wrong on portrait screens.** Distance was computed from the vertical field only. On a near-square phone canvas the *horizontal* field is the limiting one: at a 0.95 aspect it fit a bounding radius of 92 mm against the cortex's 95.4 mm, so the brain was clipped left and right. The fit now takes the smaller of the two half-angles and uses `sin` rather than `tan`, because the constraint is a bounding sphere and not a flat plane. Verified fitting on iPhone SE through iPhone 15 Pro Max, Pixel 7, Galaxy S21, iPad mini, both orientations, for the cortex and the insula reconstruction.

**Canvas proportion.** The phone canvas is 4:3 landscape rather than near-square. The brain is roughly 190 mm wide and 140 mm tall, so a 1.33 aspect frames it with the least wasted screen; a near-square canvas both clipped it and consumed the vertical space the readout needs.

**Full-screen preview.** A `Full` control expands the view to the whole viewport with safe-area insets respected, and re-frames on rotation. Rotated to landscape the brain fills 91% of the frame — this is what makes examining a case on a phone practical rather than merely possible.

Touch specifics: pinch-to-zoom on the surface (there is no scroll wheel), tap targets raised to 12 px padding from the 4 px used on desktop, the corner bar reduced on phone to Spin, Capture and Full with Sites and Reset in the rail below, the on-canvas hint rewritten for touch, and low-priority region-table columns hidden so the table does not scroll sideways.

### Anatomical labelling rules

Three filters run before any name is drawn, which is what keeps the view readable:

1. **Near hemisphere only.** When the camera is squarely lateral, parcels on the far side are behind the near cortex, so right-sided names never appear on a left-sided view.
2. **Facing.** The parcel's own surface normal must point toward the camera. Anchors sit on gyral crowns chosen by best-representative normal, because a parcel centroid usually lands in a sulcus where the normal points sideways and the label would never qualify.
3. **Exposure.** A cone of rays is cast outward through the tissue; parcels that stay inside are buried and never labelled on a surface. This correctly excludes only insula and Heschl's gyrus. Exposure is taken as the minimum across hemispheres, since a structure buried on one side is buried on both — a single ray gave 0.85 on the right and 0.45 on the left for insula, which is measurement noise, not anatomy.

### Protocol and task definitions

Two collapsible sections carry the provenance: a summary of the source ECS mapping protocol (stimulator, 50 Hz, 0.2–0.3 ms pulse width, 3–5 s trains, 1 mA steps to a 12 mA bipolar / 15 mA monopolar / 8 mA depth ceiling, and the regional batteries), and a definition of each of the nine tasks with what it probes, what counts as a positive response, which battery it belongs to, and its volumetric yield.

The protocol's positive-site definition matters for reading every number here: **a site is positive when a function is disrupted consistently across at least three stimulations — two of three hits.** That is why a denominator of one carries no information in this atlas, and why the depth floor exists.


### Insular view

The **Insula** button switches the viewer to a **dedicated reconstruction of the insula**, built through the same pipeline as the cortex: marching cubes on the CerebrA insular parcels at 1 mm, normals verified outward against the volume gradient, Taubin smoothing, rank-normalised curvature texture, two-scale ambient occlusion, parcel outlines, and the same resolution-matched coverage projection. 15,068 vertices across both hemispheres, same shader — the same atlas on a different surface. A second click restores the cortex and the previous camera.

**Camera framing is computed, never assumed.** The view fits the bounding sphere of whatever is currently visible, accounting for hemisphere isolation, the peel and the cutaway. This matters: a hard-coded distance of 130 mm put the camera so close that the insula's 34.6 mm bounding radius overflowed a 25 mm half-view, filling the canvas with a featureless wall — which is exactly what "blank" looked like. Every mesh and hemisphere combination now fits with margin, and the zoom range was widened to 55–900 mm so a small geometry can still be examined.

Two earlier approaches are recorded because the failures are instructive. A coordinate plane cannot expose the insula: at |x| ≤ 48 mm, 1,206 opercular vertices remain lateral to it, and by the depth that clears them (36 mm) half the insula has been cut away. Peeling by parcel was geometrically correct but still showed the insula only as a distant floor at the bottom of a hole.

Coverage on the reconstruction, which is why it reads mostly grey: **left insula 31% of vertices sampled with a maximum depth of 3 patients, right insula 24% at depth 1.**

**Reset** restores the intact cortex: both hemispheres, no cutaway, default camera, spin off.

### Anatomical labelling

Parcel outlines are drawn on both the surface and the slices. Region names are placed at each parcel's surface centroid and shown only when that parcel's own normal faces the camera, so medial structures never caption a lateral view. Three modes: off, key language regions with coverage above 2% for the selected task, or all parcels. Collision rejection is width-aware and the count is capped, so labels never stack.

### Surface projection

Each vertex takes the strongest-sampled voxel within **one 2 mm voxel step** — resolution-matched to the analysis grid. A wider search lets a sulcal fundus inherit coverage from a site on the gyral crown above it, which inflates apparent coverage; at 4 mm the covered fraction rose from 50% to 59% for that reason alone. Surface coverage (50% of cortical vertices) legitimately exceeds volumetric coverage (32% of mask voxels), because stimulation happened on the surface while the mask includes deep white matter nobody touched. Both numbers are shown, labelled.

### Site markers

Positive sites are snapped to the nearest surface vertex and lifted 1.6 mm along its normal, so none float in space (median snap distance 2.1–3.3 mm by task). Intraparenchymal and depth-electrode contacts are drawn hollow so they cannot be mistaken for cortical-surface sites.

### Clinical interpretation panel

For the marked point: a headline verdict with a status pill, a **Wilson 95% interval** (a normal approximation is unusable at n=2), every one of the eight tasks tested at that location with its own numerator and denominator, the parcel's pooled rate and sampled fraction, and an explicit list of what the point does and does not support. The wording changes with the state — an untested voxel says so and recommends intraoperative testing rather than offering a number; a zero-response voxel gives the upper confidence bound so absence is not oversold.

### Rebuilding

```bash
python3 extract.py         # voxel payload + region x task table -> payload.json
python3 enrich.py          # surface, curvature, boundaries, labels, sites -> surface.json
python3 build_platform.py  # inject both into template.html -> the atlas
```

`nii.py` is a dependency-free NIfTI-1 reader, so the chain needs only numpy, scipy, scikit-image, pandas and openpyxl. `raster2.py` reimplements the fragment shader in numpy, which is how the shading was verified without a browser.

Needs WebGL2 and `DecompressionStream` (Chrome/Edge/Firefox, Safari 16.4+). Both fail with an explicit message and the slice view keeps working.

### Letterhead and identity

No header band. The atlas title sits on the left with the three marks right-aligned in ascending scale — **Dr. Bola Shafek Eldoqsh at 34 px, Human Brain Mapping at 38 px, University of Pittsburgh at 46 px** — directly on the page ground with nothing behind them.

The personal mark is a **horizontal lockup composed from the original artwork**: monogram, name and title as one asset. The supplied lockup is stacked, so at header height its name line falls to about 5 px and becomes unreadable; recomposing horizontally at roughly 5:1 keeps the name legible at 34 px while letting the mark be the smallest of the three. The name and title are cropped from the original rather than re-typeset, so the typography is exactly as supplied.

Because the marks sit on a dark ground with no band, the build generates **reversed variants**: dark cool ink (HBM's navy, Pitt's blue) is lifted to near-white with its relative shading preserved, deep brown is lifted to a warm cream, and gold is retained and brightened slightly. The originals are unusable here — navy on `#0d1218` is nearly invisible. These are synthesised from the supplied files, so if official reversed artwork exists for either institution, swapping it in is a one-line change in `logos.json`.

**Capture** exports a PNG with the same letterhead and reversed marks, then everything the dataset knows about the marked location: the labelled surface with its legend, the three slices with their coordinates, the verdict with a Wilson interval, all eight tasks with their own numerators and denominators, the parcel's volume and sampled fraction with pooled rates at all four depth floors, whole-cohort battery yield, the cohort and coverage funnel, a square-root-scaled depth histogram, the stimulation protocol parameters, and reading notes whose wording follows the state of the point.

### Label stability

Labels are persistent DOM elements whose transform and opacity are the only things that change. Four mechanisms keep them steady, and the fourth was the one that mattered most:

- **Per-frame collision resolution.** Placement is resolved every frame against measured text widths, not on the throttled gate pass. Resolving only on the gate pass was the visible defect: positions move continuously, so a set that did not overlap when it was chosen drifts into itself within a few frames and labels overprint each other. Measured over a 180-frame rotation, overlapping label pairs fell from **1.50 per frame to 0.00**, with the visibility-toggle rate unchanged at 0.13/frame — the overlaps went away without reintroducing blinking.
- **Stickiness.** A label that fails its gates survives four frames at full opacity before fading. An earlier version dimmed it to 35% the moment a gate failed, which produced a visible pulse on every pass.
- **Vertex hysteresis.** A label stays on its chosen vertex unless another scores 0.10 better, and a position change beyond 46 px snaps instead of sliding. Without this the chosen vertex changed almost every pass and the label slid, which reads as flicker even though it never disappears.
- **Order stability.** Priority prefers labels already on screen, so a visible label is never displaced by a newcomer with a marginally better score.

Visibility changes over a 180-frame spin fell from 161 to 32 (an 80% reduction) once stickiness and throttling were added; per-frame collision resolution then removed the remaining overprinting.

### Controls on the preview

Spin with its speed slider, Sites, and Capture sit in a compact bar in the bottom-right corner of the view. The insular cutaway, its depth slider, view presets, hemisphere isolation, texture, outlines, colour strength and view-PNG export remain in the left rail, where they have room to be labelled.

### Phone and desktop

`Auto` picks a layout from viewport width and pointer type and re-evaluates on resize and rotation; `Phone` and `Desktop` override it, so a phone can request the full desktop layout and a laptop can preview the phone one. The phone layout is a single column with a two-up control rail, larger touch targets, single-column slices, and pinch-to-zoom on the surface, since a phone has no scroll wheel.

### Anatomical labelling rules

Three filters run before any name is drawn, which is what keeps the view readable:

1. **Near hemisphere only.** When the camera is squarely lateral, parcels on the far side are behind the near cortex, so right-sided names never appear on a left-sided view.
2. **Facing.** The parcel's own surface normal must point toward the camera. Anchors sit on gyral crowns chosen by best-representative normal, because a parcel centroid usually lands in a sulcus where the normal points sideways and the label would never qualify.
3. **Exposure.** A cone of rays is cast outward through the tissue; parcels that stay inside are buried and never labelled on a surface. This correctly excludes only insula and Heschl's gyrus. Exposure is taken as the minimum across hemispheres, since a structure buried on one side is buried on both — a single ray gave 0.85 on the right and 0.45 on the left for insula, which is measurement noise, not anatomy.

### Protocol and task definitions

Two collapsible sections carry the provenance: a summary of the source ECS mapping protocol (stimulator, 50 Hz, 0.2–0.3 ms pulse width, 3–5 s trains, 1 mA steps to a 12 mA bipolar / 15 mA monopolar / 8 mA depth ceiling, and the regional batteries), and a definition of each of the nine tasks with what it probes, what counts as a positive response, which battery it belongs to, and its volumetric yield.

The protocol's positive-site definition matters for reading every number here: **a site is positive when a function is disrupted consistently across at least three stimulations — two of three hits.** That is why a denominator of one carries no information in this atlas, and why the depth floor exists.


### Insular view

The **Insula** button switches the viewer to a **dedicated reconstruction of the insula**, built through the same pipeline as the cortex: marching cubes on the CerebrA insular parcels at 1 mm, verified-outward normals, Taubin smoothing, rank-normalised curvature texture, two-scale ambient occlusion, parcel outlines, and the same resolution-matched coverage projection. It is 15,068 vertices across both hemispheres and uses the same shader, so it is the same atlas on a different surface rather than a separate-looking object. A second click restores the cortex and the previous camera.

An earlier attempt peeled the whole-brain surface instead. That is recorded here because the failure is instructive: a coordinate plane cannot expose the insula — at |x| ≤ 48 mm, 1,206 opercular vertices are still lateral to it, and by the depth that finally clears them (36 mm) half the insula has been cut away. Peeling by parcel worked geometrically but still showed the insula only as a distant floor at the bottom of a hole. A dedicated reconstruction is the right answer.

Coverage on the reconstruction, which is why it reads mostly grey: **left insula 31% of vertices sampled with a maximum depth of 3 patients, right insula 24% at depth 1.** The atlas says almost nothing about insular language, and this view makes that unmistakable.

**Reset** restores the intact cortex: both hemispheres, no cutaway, default camera, spin off.

### Anatomical labelling

Parcel outlines are drawn on both the surface and the slices. Region names are placed at each parcel's surface centroid and shown only when that parcel's own normal faces the camera, so medial structures never caption a lateral view. Three modes: off, key language regions with coverage above 2% for the selected task, or all parcels. Collision rejection is width-aware and the count is capped, so labels never stack.

### Surface projection

Each vertex takes the strongest-sampled voxel within **one 2 mm voxel step** — resolution-matched to the analysis grid. A wider search lets a sulcal fundus inherit coverage from a site on the gyral crown above it, which inflates apparent coverage; at 4 mm the covered fraction rose from 50% to 59% for that reason alone. Surface coverage (50% of cortical vertices) legitimately exceeds volumetric coverage (32% of mask voxels), because stimulation happened on the surface while the mask includes deep white matter nobody touched. Both numbers are shown, labelled.

### Site markers

Positive sites are snapped to the nearest surface vertex and lifted 1.6 mm along its normal, so none float in space (median snap distance 2.1–3.3 mm by task). Intraparenchymal and depth-electrode contacts are drawn hollow so they cannot be mistaken for cortical-surface sites.

### Clinical interpretation panel

For the marked point: a headline verdict with a status pill, a **Wilson 95% interval** (a normal approximation is unusable at n=2), every one of the eight tasks tested at that location with its own numerator and denominator, the parcel's pooled rate and sampled fraction, and an explicit list of what the point does and does not support. The wording changes with the state — an untested voxel says so and recommends intraoperative testing rather than offering a number; a zero-response voxel gives the upper confidence bound so absence is not oversold.

### Rebuilding

```bash
python3 extract.py         # voxel payload + region x task table -> payload.json
python3 enrich.py          # surface, curvature, boundaries, labels, sites -> surface.json
python3 build_platform.py  # inject both into template.html -> the atlas
```

`nii.py` is a dependency-free NIfTI-1 reader, so the chain needs only numpy, scipy, scikit-image, pandas and openpyxl. `raster2.py` reimplements the fragment shader in numpy, which is how the shading was verified without a browser.

Needs WebGL2 and `DecompressionStream` (Chrome/Edge/Firefox, Safari 16.4+). Both fail with an explicit message and the slice view keeps working.

### Letterhead and identity

No header band. The atlas title sits on the left with the three marks right-aligned in ascending scale — **Dr. Bola Shafek Eldoqsh at 34 px, Human Brain Mapping at 38 px, University of Pittsburgh at 46 px** — directly on the page ground with nothing behind them.

The personal mark is a **horizontal lockup composed from the original artwork**: monogram, name and title as one asset. The supplied lockup is stacked, so at header height its name line falls to about 5 px and becomes unreadable; recomposing horizontally at roughly 5:1 keeps the name legible at 34 px while letting the mark be the smallest of the three. The name and title are cropped from the original rather than re-typeset, so the typography is exactly as supplied.

Because the marks sit on a dark ground with no band, the build generates **reversed variants**: dark cool ink (HBM's navy, Pitt's blue) is lifted to near-white with its relative shading preserved, deep brown is lifted to a warm cream, and gold is retained and brightened slightly. The originals are unusable here — navy on `#0d1218` is nearly invisible. These are synthesised from the supplied files, so if official reversed artwork exists for either institution, swapping it in is a one-line change in `logos.json`.

**Capture** exports a PNG with the same letterhead and reversed marks, then everything the dataset knows about the marked location: the labelled surface with its legend, the three slices with their coordinates, the verdict with a Wilson interval, all eight tasks with their own numerators and denominators, the parcel's volume and sampled fraction with pooled rates at all four depth floors, whole-cohort battery yield, the cohort and coverage funnel, a square-root-scaled depth histogram, the stimulation protocol parameters, and reading notes whose wording follows the state of the point.

### Label stability

Labels are drawn from persistent DOM elements whose transform and opacity are the only things that change; the previous build rebuilt `innerHTML` every frame, which discarded the CSS transition and made borderline labels blink. Three mechanisms keep them steady:

- **Stickiness.** A label that fails its gates survives nine frames at *full* opacity before fading out. An earlier version dimmed it to 35% the moment a gate failed, which produced a visible pulse on every pass.
- **Vertex hysteresis.** The label stays on its chosen vertex unless another scores 0.10 better. Without this the chosen vertex changed almost every pass and the label slid or jumped, which reads as flicker even though it never disappears.
- **Jump handling.** A position change beyond 46 px snaps instead of easing, so a label never slides across the brain when its vertex does change.
- **Order stability.** Collision rejection prefers labels already on screen, so a visible label is never displaced by a newcomer with a marginally better score.
- **Throttling.** The two 44k-vertex gate sweeps run every third frame while spinning or dragging; positions still update every frame from the vertex chosen last time, and are eased at 0.34 per frame.

Measured over a 180-frame spin in Key mode, visibility changes fell from **161 to 32 — an 80% reduction.** Stickiness accounts for most of it (37 changes on its own); order stability alone gives 127 and throttling alone 74, so the three compose.

### Controls on the preview

Spin with its speed slider, Sites, and Capture sit in a compact bar in the bottom-right corner of the view. The insular cutaway, its depth slider, view presets, hemisphere isolation, texture, outlines, colour strength and view-PNG export remain in the left rail, where they have room to be labelled.

### Phone and desktop

`Auto` picks a layout from viewport width and pointer type and re-evaluates on resize and rotation; `Phone` and `Desktop` override it, so a phone can request the full desktop layout and a laptop can preview the phone one. The phone layout is a single column with a two-up control rail, larger touch targets, single-column slices, and pinch-to-zoom on the surface, since a phone has no scroll wheel.

### Anatomical labelling rules

Three filters run before any name is drawn, which is what keeps the view readable:

1. **Near hemisphere only.** When the camera is squarely lateral, parcels on the far side are behind the near cortex, so right-sided names never appear on a left-sided view.
2. **Facing.** The parcel's own surface normal must point toward the camera. Anchors sit on gyral crowns chosen by best-representative normal, because a parcel centroid usually lands in a sulcus where the normal points sideways and the label would never qualify.
3. **Exposure.** A cone of rays is cast outward through the tissue; parcels that stay inside are buried and never labelled on a surface. This correctly excludes only insula and Heschl's gyrus. Exposure is taken as the minimum across hemispheres, since a structure buried on one side is buried on both — a single ray gave 0.85 on the right and 0.45 on the left for insula, which is measurement noise, not anatomy.

### Protocol and task definitions

Two collapsible sections carry the provenance: a summary of the source ECS mapping protocol (stimulator, 50 Hz, 0.2–0.3 ms pulse width, 3–5 s trains, 1 mA steps to a 12 mA bipolar / 15 mA monopolar / 8 mA depth ceiling, and the regional batteries), and a definition of each of the nine tasks with what it probes, what counts as a positive response, which battery it belongs to, and its volumetric yield.

The protocol's positive-site definition matters for reading every number here: **a site is positive when a function is disrupted consistently across at least three stimulations — two of three hits.** That is why a denominator of one carries no information in this atlas, and why the depth floor exists.


### Insular view

The **Insula** button peels the operculum and looks squarely at the exposed island. It is a toggle: a second click restores whatever the view was before, including hemisphere, camera and label mode.

The peel removes **parcels, not a coordinate plane** — pars opercularis and triangularis, superior temporal, supramarginal, precentral and postcentral, restricted to the sylvian window. A plane cannot do this job: at |x| ≤ 48 mm, 1,206 opercular vertices are still lateral to the insula so nothing is revealed, and by the depth that finally clears them (36 mm) half the insula has been cut away too. The parcel peel leaves **zero** obstruction and keeps 100% of the insula; 93% of left-insula vertices become the front-most surface.

The peeled operculum is drawn as a **translucent lid at 13% opacity** rather than deleted, in a second blended pass. Deleting it leaves a hole through to the background, because the sylvian fissure between the banks is empty space.

Worth knowing before interpreting anything there: **the left insula is 25% sampled with a maximum depth of 3 patients, and the right is 14% at depth 1.** It reads mostly grey for that reason, which is the honest result. The on-canvas warning says so whenever the peel is open.

**Reset** restores the intact brain: both hemispheres, no peel, no cutaway, default camera, spin off. It sits both in the left rail and in the preview's corner bar.

### Anatomical labelling

Parcel outlines are drawn on both the surface and the slices. Region names are placed at each parcel's surface centroid and shown only when that parcel's own normal faces the camera, so medial structures never caption a lateral view. Three modes: off, key language regions with coverage above 2% for the selected task, or all parcels. Collision rejection is width-aware and the count is capped, so labels never stack.

### Surface projection

Each vertex takes the strongest-sampled voxel within **one 2 mm voxel step** — resolution-matched to the analysis grid. A wider search lets a sulcal fundus inherit coverage from a site on the gyral crown above it, which inflates apparent coverage; at 4 mm the covered fraction rose from 50% to 59% for that reason alone. Surface coverage (50% of cortical vertices) legitimately exceeds volumetric coverage (32% of mask voxels), because stimulation happened on the surface while the mask includes deep white matter nobody touched. Both numbers are shown, labelled.

### Site markers

Positive sites are snapped to the nearest surface vertex and lifted 1.6 mm along its normal, so none float in space (median snap distance 2.1–3.3 mm by task). Intraparenchymal and depth-electrode contacts are drawn hollow so they cannot be mistaken for cortical-surface sites.

### Clinical interpretation panel

For the marked point: a headline verdict with a status pill, a **Wilson 95% interval** (a normal approximation is unusable at n=2), every one of the eight tasks tested at that location with its own numerator and denominator, the parcel's pooled rate and sampled fraction, and an explicit list of what the point does and does not support. The wording changes with the state — an untested voxel says so and recommends intraoperative testing rather than offering a number; a zero-response voxel gives the upper confidence bound so absence is not oversold.

### Rebuilding

```bash
python3 extract.py         # voxel payload + region x task table -> payload.json
python3 enrich.py          # surface, curvature, boundaries, labels, sites -> surface.json
python3 build_platform.py  # inject both into template.html -> the atlas
```

`nii.py` is a dependency-free NIfTI-1 reader, so the chain needs only numpy, scipy, scikit-image, pandas and openpyxl. `raster2.py` reimplements the fragment shader in numpy, which is how the shading was verified without a browser.

Needs WebGL2 and `DecompressionStream` (Chrome/Edge/Firefox, Safari 16.4+). Both fail with an explicit message and the slice view keeps working.

### Letterhead and identity

No header band. The atlas title sits on the left with the three marks right-aligned in ascending scale — **Dr. Bola Shafek Eldoqsh at 34 px, Human Brain Mapping at 38 px, University of Pittsburgh at 46 px** — directly on the page ground with nothing behind them.

The personal mark is a **horizontal lockup composed from the original artwork**: monogram, name and title as one asset. The supplied lockup is stacked, so at header height its name line falls to about 5 px and becomes unreadable; recomposing horizontally at roughly 5:1 keeps the name legible at 34 px while letting the mark be the smallest of the three. The name and title are cropped from the original rather than re-typeset, so the typography is exactly as supplied.

Because the marks sit on a dark ground with no band, the build generates **reversed variants**: dark cool ink (HBM's navy, Pitt's blue) is lifted to near-white with its relative shading preserved, deep brown is lifted to a warm cream, and gold is retained and brightened slightly. The originals are unusable here — navy on `#0d1218` is nearly invisible. These are synthesised from the supplied files, so if official reversed artwork exists for either institution, swapping it in is a one-line change in `logos.json`.

**Capture** exports a PNG with the same letterhead and reversed marks, then everything the dataset knows about the marked location: the labelled surface with its legend, the three slices with their coordinates, the verdict with a Wilson interval, all eight tasks with their own numerators and denominators, the parcel's volume and sampled fraction with pooled rates at all four depth floors, whole-cohort battery yield, the cohort and coverage funnel, a square-root-scaled depth histogram, the stimulation protocol parameters, and reading notes whose wording follows the state of the point.

### Label stability

Labels are drawn from persistent DOM elements whose transform and opacity are the only things that change; the previous build rebuilt `innerHTML` every frame, which discarded the CSS transition and made borderline labels blink. Three mechanisms keep them steady:

- **Stickiness.** A label that fails its gates survives nine frames at *full* opacity before fading out. An earlier version dimmed it to 35% the moment a gate failed, which produced a visible pulse on every pass.
- **Vertex hysteresis.** The label stays on its chosen vertex unless another scores 0.10 better. Without this the chosen vertex changed almost every pass and the label slid or jumped, which reads as flicker even though it never disappears.
- **Jump handling.** A position change beyond 46 px snaps instead of easing, so a label never slides across the brain when its vertex does change.
- **Order stability.** Collision rejection prefers labels already on screen, so a visible label is never displaced by a newcomer with a marginally better score.
- **Throttling.** The two 44k-vertex gate sweeps run every third frame while spinning or dragging; positions still update every frame from the vertex chosen last time, and are eased at 0.34 per frame.

Measured over a 180-frame spin in Key mode, visibility changes fell from **161 to 32 — an 80% reduction.** Stickiness accounts for most of it (37 changes on its own); order stability alone gives 127 and throttling alone 74, so the three compose.

### Controls on the preview

Spin with its speed slider, Sites, and Capture sit in a compact bar in the bottom-right corner of the view. The insular cutaway, its depth slider, view presets, hemisphere isolation, texture, outlines, colour strength and view-PNG export remain in the left rail, where they have room to be labelled.

### Phone and desktop

`Auto` picks a layout from viewport width and pointer type and re-evaluates on resize and rotation; `Phone` and `Desktop` override it, so a phone can request the full desktop layout and a laptop can preview the phone one. The phone layout is a single column with a two-up control rail, larger touch targets, single-column slices, and pinch-to-zoom on the surface, since a phone has no scroll wheel.

### Anatomical labelling rules

Three filters run before any name is drawn, which is what keeps the view readable:

1. **Near hemisphere only.** When the camera is squarely lateral, parcels on the far side are behind the near cortex, so right-sided names never appear on a left-sided view.
2. **Facing.** The parcel's own surface normal must point toward the camera. Anchors sit on gyral crowns chosen by best-representative normal, because a parcel centroid usually lands in a sulcus where the normal points sideways and the label would never qualify.
3. **Exposure.** A cone of rays is cast outward through the tissue; parcels that stay inside are buried and never labelled on a surface. This correctly excludes only insula and Heschl's gyrus. Exposure is taken as the minimum across hemispheres, since a structure buried on one side is buried on both — a single ray gave 0.85 on the right and 0.45 on the left for insula, which is measurement noise, not anatomy.

### Protocol and task definitions

Two collapsible sections carry the provenance: a summary of the source ECS mapping protocol (stimulator, 50 Hz, 0.2–0.3 ms pulse width, 3–5 s trains, 1 mA steps to a 12 mA bipolar / 15 mA monopolar / 8 mA depth ceiling, and the regional batteries), and a definition of each of the nine tasks with what it probes, what counts as a positive response, which battery it belongs to, and its volumetric yield.

The protocol's positive-site definition matters for reading every number here: **a site is positive when a function is disrupted consistently across at least three stimulations — two of three hits.** That is why a denominator of one carries no information in this atlas, and why the depth floor exists.


### Insular view

The insula and Heschl's gyrus are the only two parcels a surface view cannot show — they sit under the operculum. The **Insula** button peels cortex beyond |x| within a sylvian window (y −35 to 32, z −24 to 27, taken from the 2nd–98th percentile extent of insula plus Heschl's on this surface, padded 8 mm) and looks squarely at the exposed island. The **Lateral cutaway** slider drives the same clip from 0 to 72 mm.

A window-limited cut rather than a full plane: a plane at 44 mm also removes frontal, parietal and occipital cortex that has nothing to do with exposing the insula, and leaves the surface reading as a fragment.

Worth knowing before interpreting anything there: **the left insula is 25% sampled with a maximum depth of 3 patients, and the right is 14% sampled at depth 1.** The atlas says almost nothing about insular language, and the cutaway makes that visible rather than hiding it. The on-canvas warning states it whenever the cutaway is open.

### Anatomical labelling — how a name earns its place

Three independent gates, because each one alone fails:

1. **Near hemisphere.** With both hemispheres shown and the camera squarely lateral, the far side is behind the near one. Suppressed only in that case — with a hemisphere isolated there is nothing in front of it, and applying the rule there erased every label on a medial view.
2. **Parcel orientation** decides *whether* to name: the parcel's dominant surface orientation must face the camera. This is what keeps cingulate parcels off a lateral view. Sylvian parcels are exempt once the cutaway is open, since the insula's dominant face is its deep wall and the gate would suppress exactly what the cutaway reveals.
3. **Occlusion** decides *where* to place it: every candidate vertex is rasterised into a 152×100 screen-depth grid and only a front-most vertex can carry the label. A facing test on individual vertices is not enough — a folded parcel always has some vertex pointing at the camera even when it is buried in a sulcus, which named all 60 parcels from every angle.

Anchors are chosen per frame rather than baked in, because a single fixed anchor cannot serve a lateral view, a medial view and the insular cutaway at once.

### Point capture

The **Capture point** button on the preview exports one PNG carrying everything the dataset knows about the marked location: the labelled surface with its legend, the three slices with their coordinates, the verdict with a Wilson interval, all eight tasks with their own numerators and denominators, the parcel's volume and sampled fraction with pooled rates at all four depth floors, whole-cohort battery yield, the cohort and coverage funnel, a square-root-scaled depth histogram, the stimulation protocol parameters, and reading notes whose wording follows the state of the point. Spin, insula, sites and both exports also sit on the preview itself.


### A note on the failure mode that produced a blank view

Worth recording because it was invisible from the code and from unit-level tests. `RESET` and `INSULA` were placed inside the `#viewPresets` container, which carries a delegated click handler that reads camera angles from the clicked button:

```js
az = +b.dataset.az;   el = +b.dataset.el;
```

Neither button has those attributes, so every click on them set **az and el to `+undefined` = NaN** — and because the container's handler runs during bubbling, it overwrote the camera *after* the button's own handler had set it correctly. A NaN camera makes the entire view matrix NaN, so the canvas rendered nothing while every other part of the system reported success: the mesh switched, the coverage statistics computed correctly, the element count was right. The header read `AZ NaN° EL NaN°`, which is what finally identified it.

Two fixes: the delegated handler ignores any button lacking both data attributes, and `draw3` refuses to build a projection from a non-finite camera, falling back to the default view instead of drawing nothing.

The lesson for the test harness is that firing handlers in isolation cannot catch this. The harness now models DOM event flow — the button's handler followed by the container's delegated handler — with a target that has no dataset, exactly as the real markup does.


### One source of truth per click

The crosshair readout and the clinical panel were being filled from two different places. On a surface click both were first written from the picked *vertex*, then `render0()` overwrote the crosshair from the *voxel* nearest the vertex centre while the clinical panel kept the vertex value. A surface vertex carries the strongest-sampled voxel within 2 mm, not the nearest one, so the two panels routinely described different voxels — in the worst observed case the crosshair reported "outside display mask" with no data while the panel below it reported 5 of 6 patients impaired at the same click.

Three changes:

- **A surface click snaps the crosshair to the voxel its own value came from** — the strongest-sampled in-mask voxel within one 2 mm step, the same neighbourhood the build uses to project coverage. Both panels then read that voxel, so they agree by construction and the number matches the colour under the cursor. If nothing in-mask lies within 2 mm the search widens to 5 mm rather than reporting a point that is not in the atlas.
- **The unlabelled shell is resolved the way the build resolves it.** Roughly a fifth of map voxels sit in the dilated shell outside the atlas; the build assigns them the nearest label within 4 mm, but the readout said "unlabelled shell" while the clinical panel named the parcel. The readout now applies the same rule and marks the result "(nearest label)" so the fill is visible.
- **The vertex-based readout functions were deleted**, not just bypassed, so the two paths cannot drift apart again.

The crosshair panel now states its provenance on every click — "snapped to the strongest-sampled voxel within 2 mm" for a surface click, "exact voxel at the crosshair" for a slice click — because the two answers legitimately differ and the reader has to know which one is on screen.


### Generated wording

Sentences in the readout and clinical panel are built from a task-aware phrase, not by gluing an article in front of a task label. The label-concatenation approach produced "showed a any language deficit" — ungrammatical because *any language* is not a noun phrase and takes no article, and an article would have been wrong for the vowel-initial labels too.

Each task supplies three forms so every construction reads correctly:

| | positive | negative | bare |
|---|---|---|---|
| Any language | at least one language task | any language task | language function |
| Visual naming | visual naming | visual naming | visual naming |

Which yields, for example: *"4 of 4 patients (100%) were impaired on at least one language task when this site was stimulated"*, *"6 patients were stimulated here and none was impaired on any language task"*, and *"nothing is known about language function at this voxel"*. Subject–verb agreement follows the denominator, so n=1 gives "1 of 1 patient … was impaired". All 45 crosshair sentences and 36 clinical sentences — nine tasks across every state — were generated and read back to check this.


### Desktop layout

Two faults were visible together in one screenshot: the page had a horizontal scrollbar that pushed the left rail off screen, and the centre column ended far above the side columns, leaving a large empty area beside it.

**The horizontal scroll came from the battery-yield table.** It had three `white-space:nowrap` cells and a fixed 52 px bar inside a 288 px column, so its min-content width exceeded the card and printed the last column outside the border — which widened the page. The bar is now a percentage of its own cell rather than a pixel width, and `min-width:0` is set on the grid children so no single cell can widen the layout. `.shell` carries `overflow-x:clip` as a backstop — `clip` rather than `hidden` because clip does not establish a scroll container and so leaves sticky positioning intact.

**Battery yield also belonged elsewhere.** It reports whole-cohort volumes and does not depend on the marked point, so sitting in the point-specific column was both a layout problem and an information-architecture one. It is now a full-width section beneath the region table, where it has room for a readable bar.

**The empty area was a grid-height problem.** A CSS grid row takes the height of its tallest item, so a tall side column left a void beside a shorter centre. On screens above 1180 px the two side columns are now sticky, capped to the viewport height, and scroll internally. The centre column therefore sets the page height, the void is gone, and Task, Layer and the crosshair readout stay visible while the region and battery tables scroll past.


### Page structure

The page has four top-level regions in order: the letterhead, the three-column working layout, three collapsible sections, and the footer.

```
identity  ·  device tabs  ·  header
layout      rail | viewer + region table + battery yield | crosshair + clinical
details     Stimulation protocol — how these findings were produced
details     The nine language tasks — what each one tests
details     Read this before quoting a number — coverage, denominators, label caveats
footer
```

All three long-form sections are collapsible and full width. The integrity notes were previously an always-open `section`; they are now a `details` like the other two, so the working area is not pushed down by two screens of prose.

One defect is recorded here because of how it presented. Removing the battery-yield card from the readout column also consumed the `.layout` container's own closing `</div>`, leaving the grid open to the end of the document. Every subsequent section then became a **grid item**: the task definitions landed in the centre column and the integrity notes in the 288 px right column, where `columns: 2` produced two unreadable 90 px measures. The symptom looked like a styling problem and was a structural one. The build now checks that `<div>` tags balance and that `.layout` closes before the collapsible sections, so an unclosed container fails the build rather than reaching the page.


---

## Citation

Cite the archived release rather than a deployment URL — hosted subdomains are neither versioned nor permanent. Mint a DOI for the frozen package and reference the interactive viewer as a companion.

> Eldoqsh et al. *Language Network Atlas: task-resolved cortical stimulation mapping in MNI152 space.* [DOI pending] Interactive viewer: <https://eldoqshbola.github.io/Eldoqsh-et-al.-Language-Network-Atlas/>
