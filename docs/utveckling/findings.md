# Phase 0 findings

Checklist from PLAN.md section 3. Status: confirmed, rejected, or open.
Tested 2026-10-24 against the open WFS (no key) from Python and from QGIS 3.44.2 (Windows, profile `default`).

## 1. Long `dyntaxaTaxonId IN (...)` lists on WFS
Open. Not tested.

## 2. `resultType=hits` on WFS 1.0.0
**Rejected.** `numberOfFeatures="0"` is returned even for filters with many matches. It cannot be used for counting.

Working alternative: probe with `startIndex=N&maxFeatures=1` and check whether a feature comes back.
- To test a threshold (for example 2000), one request with `startIndex=1999` is enough.
- A full count by doubling plus bisection took 30 requests and about 6 seconds for a 16 000 feature result.
- Default ordering during paging is `endDate` descending and `sortBy` is not supported, so the count can drift slightly while data changes (15 978 by probing vs 15 967 iterated in QGIS minutes apart). Treat counts as approximate.

## 3. REST GeoJSON CRS and fields
Open. Needs an API key.

## 4. Real `take` cap
**Answered by SLU (2026-10-26):** `take` max is 1000 on `Observations/Search`, with paging up to 10 000 observations. SLU recommends `Observations_ObservationsByCursor` instead: it pages up to 2 million and is gentler on the database. SLU asks for a plugin-side limit of **100 000** observations. The result carries `TotalCount`. If it is above 100 000 the plugin must say so and ask the user for a narrower filter or a closer zoom. Usage examples: integration tests `ObservationsByCursorTests.cs` in github.com/biodiversitydata-se/SOS. (Note: the earlier spec reading of `SearchByCursor` take max 2500 is not contradicted; confirm in the API console.)

## 5. One key for SOS and Taxonomy, rate limits
**Answered by SLU (2026-10-26):** yes, one key. Both APIs belong to the same Product. Rate limits per API key: max 1 GB per hour and max 60 calls per minute. A REST client must throttle below 60 calls/min.

## 6. Do the API terms cover WFS?
**Answered by SLU (2026-10-26):** yes, in practice the same terms. SLU sees anonymous WFS calls as a problem. WFS limits (5000 per request, `numberMatched`) come from shortcomings in the GeoServer Elasticsearch plugin. SLU would like to support larger datasets in WMS/WFS.

## Approval and open points from SLU's reply (2026-10-26)
- Open source plugin approved. Each user using their own API key is fine (questions 1 and 2: yes, including the name and the independence text).
- Question 3 (logo, wording of the source): SLU Artdatabanken has a logo, SOS does not. SLU will come back with an answer. Do not use any logo until then.
- Protected observations need a SLU UserAdmin login and permission. The plugin does not handle them (unchanged decision).
- Name (superseded): SLU first found "Species Data (SLU Artdatabanken)" acceptable, but see the reply of 2026-11-11 below.
- This is a mail reply, not yet a formal written approval under 5.3/5.6 of the terms. Ask whether it is enough to publish.

## Follow-up reply from SLU (2026-11-05)
- A shared API key is not possible: the plugin is open source and a shared key could be used in other contexts. Each user needs their own key for the REST API. SLU welcomes a more detailed instruction than the short one at github.com/biodiversitydata-se/SOS. This only matters if the plugin gets a REST path; the WFS path needs no key.
- The WFS needs no key and can still be used without one. Its limits come from the GeoServer Elasticsearch plugin (about 5000 observations per request, as in section 6). SLU would rather see the REST API used, since its paging is gentler on the database.
- SLU asks for the presentation and a link to the plugin and will ask internally whether anyone can test it.
- Nothing in the code changes because of this reply: the plugin stays on the WFS, counts first, pages 1000 at a time, confirms above 2 000 and refuses above 100 000 observations. Open question: a pause between pages, and an optional REST path with the user's own key.

## 7. QGIS OAuth2 with PKCE
Not applicable. The plugin will never handle protected observations (decision 2026-10-24).

## 8. QGIS WFS provider with filters and paging
Tested in QGIS 3.44.2 with `version=1.0.0`, `pagingEnabled=true`, `pageSize=1000`, `srsname=EPSG:3006`.

- The URI parameter `filter` does **not** accept CQL. It takes a QGIS expression or an OGC XML filter. The layer was invalid when given CQL.
- The QGIS expression filter cannot translate boolean literals (log: `Expression to OGC Filter error: Literal type not supported: 1`), so `isPresentObservation=true` cannot be sent that way.
- **CQL works when appended to the service URL**: `url='https://sosgeo.artdata.slu.se/geoserver/SOS/ows?CQL_FILTER=<url-encoded CQL>'`. The result was filtered correctly (municipality Lund, vascular plants) and the extra `isPresentObservation=true` term gave fewer features than the same query without it.
- **QGIS paging goes past 5000.** One layer loaded 15 967 features. The 5000 cap applies per request only. A QGIS WFS layer can therefore pull tens of thousands of features (up to startIndex 100 000), which is slow (about 23 seconds for 16 000) and heavy on the server. Counting before creating the layer is required, and the user needs a hard limit to choose, not just a warning.
- `restrictToRequestBBOX='1'` is accepted by the provider; the effect on requests was not inspected.

> Note: live WFS layers were tried and dropped (see PLAN.md, status). The findings below about the QGIS provider are kept as a record.

### Update: the filter must be OGC XML, not CQL
- `bbox` and `CQL_FILTER` are mutually exclusive on the service ("bbox and cql_filter both specified but are mutually exclusive").
- CQL `BBOX(...)` and `INTERSECTS(...)` fail in the service's CQL parser.
- An OGC XML filter (`filter=` parameter) combines everything and works: equality, case-insensitive `PropertyIsLike`, `Or`, booleans, dates, `ogc:BBOX` and `ogc:Intersects`. The geometry attribute is `point` (the other is `pointLocation`).
- Spatial coordinates in the filter work in `EPSG:4326` with longitude,latitude order (`gml:Box` and `gml:Polygon`), while `srsName=EPSG:3006` still returns SWEREF 99 TM geometries.
- `Query.to_ogc_filter()` replaces the CQL serialiser. For QGIS, the QGIS `filter` URI parameter takes an OGC filter, so the same string can be given there (tested in QGIS 3.44.2: the layer URI `filter='<ogc:Filter ...>'` with bbox, names, dates and flags returned exactly the matching 32 and 346 features).

### Name search on WFS (no key needed)
- `scientificName` and `vernacularName` can be matched exactly and case-insensitively, several at once, with `PropertyIsLike matchCase="false"`. The Swedish names are stored in lower case (`gullviva`).
- Some records are only identified to group level (for example scientific name `Tracheophyta`, Swedish name `kärlväxter`). They have the right organism group and appear in area searches but not in name searches. The UI may want an option to hide them.
- A name picker (autocomplete, synonyms, underlying taxa) still needs Dyntaxa and therefore a key. Without one, exact names are the only option.

### Other QGIS provider facts
- The provider lower-cases field names (`recordedby`) and adds a `*_nil` field for each of the 119 fields. Feature access by the original camel case name still works.
- WFS `isRedlisted` is also true for category NE, so the plugin filters on `redlistCategory` codes instead.
- `dataProviderId` 1 is Artportalen, 19 is iNaturalist. The full list needs REST `/DataProviders` (key).
- Counting by probing took 5 seconds for a 346 feature result and matched the layer's loaded feature count exactly.

## 9. `url` and `recordedBy` always filled?
Open.

## Other
- Fynddata (`fynddata.artdatabanken.se`, SLU Artdatabanken's own search web app, used as a UI reference) requires login, so its search pages cannot be read without the user signing in.
- Date fields are UTC instants of Swedish local time. Date-only observations span from the previous day 22:00Z or 23:00Z to the day itself 21:59:59Z or 22:59:59Z. Range filters in `species_data/query.py` are built around this and should be checked against Artportalen's web counts.

## Replies of 2026-11-04 and 2026-11-11
- 2026-11-04: each user needs their own API key (no shared key, because the code is open); WFS needs no key today, but REST is preferred (about 5000 observations is the practical WFS limit). Written approval to publish the independent plugin as open source on GitHub and plugins.qgis.org, as described and if the API terms are followed. The source may be given as the text "SLU Artdatabanken" without a logo for now.
- 2026-11-11: after testing the plugin and consulting management, SLU Artdatabanken said that SLU and SLU Artdatabanken logos must not be used in the plugin or to present it. They suggested renaming the plugin (and the GitHub repository) because the name can look like an official add-on, for example in the plugin catalogue; their example was "Species Data (Sweden)" with the repository `species-data-sweden-qgis-plugin`, but another name is welcome. Naming SLU Artdatabanken, Artportalen and Species Observation System in the description to explain the source is fine. Text changes: write "Species Observation System" without "(Artportalen)" and add that only the Artportalen dataset is used; on the GitHub front page, "Artportalen dataset" instead of "Artportalen data".
- Decision: the plugin is renamed "Species Data (Sverige)". The repository was renamed to `species-data-sweden-qgis-plugin` the same day, as SLU suggested.
- Revised 2026-11-24 (first pass): the final name was going to be **"Species data (Sverige)"**, identical in English and Swedish (no separate Swedish translation).
- Reverted 2026-11-24 (second pass, same day): the plugin keeps its original name, **"Species Data (SLU Artdatabanken)"**. The rename was undone after discovering (plugins.qgis.org's own FAQ) that an already-published plugin's display name cannot be changed by releasing a new version; it needs a separate request to QGIS's Plugin Administration team. Combined with Mats preferring the original name for consistency with his other plugins, the rename was not worth the extra process. Unaffected by this: the GitHub repository stays renamed, and the data-source wording fixes stay. The independence notice was made more prominent instead, as a partial answer to SLU's underlying concern. The reply already sent to SLU on 2026-11-15 (see `SOURCES.md`) still promises the rename ("Species Data (Sverige)" / "Artdata (Sverige)"); this needs a follow-up email to Martin, not yet sent.
- 2026-11-26: SLU Artdatabanken still sees a problem with their name in the plugin name, since they may publish a plugin of their own, and asked for a name change request to the QGIS administrators. Decision 2026-11-29: the plugin is renamed "Species Data (Sverige)" (Swedish "Artdata (Sverige)"); the repository and the package name are unchanged. This supersedes the revert of 2026-11-24.
