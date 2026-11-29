# Changelog

All notable changes to Species Data (Sverige). The same entries, shortened, are in the `changelog` key of `species_data/metadata.txt`, which is what QGIS and plugins.qgis.org show. Keep the two in step.

## 1.1.0 - 2026-11-29
- The plugin is renamed **Species Data (Sverige)** (Swedish: **Artdata (Sverige)**), formerly Species Data (SLU Artdatabanken), at the request of SLU Artdatabanken: a name with the organisation in it can look like an official add-on in the plugin catalogue. SLU Artdatabanken is still named as the source of the data. The package name `species_data` is unchanged, so an installed plugin is upgraded as usual and keeps its settings. The `X-Requesting-System` header and the layer metadata now say `Species Data (Sverige)`.
- The independence notice is the first thing said about the plugin, in the README, the user guide and the panel: not developed, owned or endorsed by SLU or SLU Artdatabanken, and not an official add-on.
- The links in the plugin metadata point to the GitHub repository's current name, `species-data-sweden-qgis-plugin`; the old links are redirected.
- Data-source wording, also requested by SLU Artdatabanken: the texts now say that the plugin uses the Artportalen dataset of the Species Observation System, instead of implying Artportalen and the Species Observation System are the same thing.
- New area on the Geography tab: **Drawn rectangle**. Click **Draw rectangle**, drag on the map, release to finish (Escape cancels). The area is shown in hectares, and a rectangle over 100 ha is rejected: observation density varies too much across the country for a count-based limit to be meaningful. **Clear** removes it again. The rectangle stays marked on the map until then.
- Localities tab: **Check all** and **Uncheck all** buttons next to the species list, to tick or untick every species at once instead of one at a time.
- The Localities layer draws its classes in the order of the legend: strong current on top, then sporadic, historical, not refound and uncertain. The draw order is set by the class alone.
- Fix: the panel now shows at the first click on the toolbar icon. It was created and hidden again, so it appeared only at the second click.
- Fix: an error message from the service no longer widens the panel and the main window past the edge of the screen. Network errors now name the host instead of quoting the whole request address.
- New button on the Fetch tab: **Open an export from Fynddata**. It makes a layer of a GeoJSON file saved from SLU's Fynddata, with the same fields and style as a fetched layer, so the Localities and Co-occurrence tabs work on it. Only columns that match the plugin's own fields are read (the observer is never read). The filter, citation and datasets files of the export are put in the layer metadata when they belong to the same export. Swedish column names only.
- A species name in the search now also finds its subspecies, varieties and forms, like the search page of SLU Artdatabanken. A Swedish species name is looked up to its scientific name for the same reason. Hybrids are not included.
- The Localities tab groups subspecies, varieties and forms under their species, and the new field `taxa` lists the names in each locality with their number of observations. The new field `sources` does the same for the data sources (`datasetName`), and the layer metadata names the sources of all observations in the localities.

## 1.0.1 - 2026-11-05
- Security scan fix: XML escaping uses `html.escape` instead of `xml.sax.saxutils.escape`. The output is the same and the plugin parses no XML. The scanner on plugins.qgis.org flagged the old import (Bandit B406, low severity).
- CI runs Bandit at all severities.

## 1.0.0 - 2026-11-05
- First stable release.
- Waits one second between pages when fetching, to be gentle on the service.
- The plugin version is sent to the service in the `X-Requesting-System` header, read from `metadata.txt`.

## 0.2.0 - 2026-10-29
- New **Localities** tab: groups the observations of each species into localities, using the coordinate uncertainty. Size presets (strict, standard, generous), an Advanced group, an optional `locality_id` field on the observation layer, and a species list when the layer holds several species.
- New **Co-occurrence** tab: finds places where several chosen species have been reported from the same place, not necessarily at the same time, shown as points or a heat map.
- Settings are remembered between runs and stored in the metadata of each result layer, so a result can be repeated.
- Results do not depend on the order of the observations.
- The observation layer draws the coordinate uncertainty as an unfilled circle.
- Method descriptions in `docs/metod-lokaler.md` and `docs/metod-samvariation.md`.

## 0.1.0 - 2026-10-24
- Initial version: search vascular plant observations by name, period, area and properties, count before fetching, and add them as a temporary layer coloured by year. Swedish translation and user guide.
