# Källor och proveniens

Löpande logg enligt reglerna i `CLAUDE.md`. Format: datum | vad som gjordes | källa | licens | berörd fil.
"Läste som referens" betyder att ingen kod har kopierats. Posterna nedan är bara sådant som lästes eller hämtades under arbetet, inte mönster från modellens träning.

| Datum | Vad som gjordes | Källa | Licens | Berörda filer |
|---|---|---|---|---|
| 2026-10-24 | Läste som referens: API-villkoren (punkterna 2.1, 2.2, 2.3, 2.4, 5.2, 5.3, 5.6) för namn, källhänvisning och godkännande | https://www.slu.se/artdatabanken/rapportering-och-fynd/oppna-data-och-apier/api-villkor/ | Användarvillkor, ingen öppen licens | `docs/utveckling/PLAN.md`, `species_data/metadata.txt`, `README.md`, `species_data/provenance.py`, `docs/supportmail-skickat.md` |
| 2026-10-24 | Läste som referens: WFS-dokumentationen (versioner, gränser, filterexempel, kända fel) | https://github.com/biodiversitydata-se/SOS/blob/master/Docs/WfsService.md | licens okänd (repots licens kontrollerades inte) | `docs/utveckling/findings.md`, `species_data/wfs.py` |
| 2026-10-24 | Läste som referens: OpenAPI-specifikationen för SOS REST (filtertyper, enum-värden) som användaren tillhandahöll | `docs/utveckling/sos-api-v1.json` i repot, från https://api.artdatabanken.se/species-observation-system/v1 | licens okänd | `species_data/query.py` (REST-serialisering), `tests/test_query.py` |
| 2026-10-24 | Läste som referens: söksidans uppbyggnad i Fynddata (sektioner, filter, hur artsökning visas). Ingen kod kopierades, bara strukturen | https://fynddata.artdatabanken.se/workspaces/default/taxa | licens okänd | `docs/fynddata-ui-reference.md`, `species_data/dockwidget.py` |
| 2026-10-24 | Läste som referens: användarens exempelexport `tests/tandrot.geojson` (fältens ifyllnadsgrad). Filen innehåller personuppgifter och checkas inte in (`.gitignore`) | lokal fil från användaren, hämtad från Artportalen via pluginet | Artportalen-data, personuppgifter | `species_data/snapshot.py` (fältval) |
| 2026-10-24 | Utgick från projektets startskelett (plugin, dockwidget, provider, `compat.py`, `build_zip.py`, CI). Ändrade namn och innehåll | https://github.com/matself/QGIS_plugin_stub ("Cookiecutter template for QGIS 3 + 4 plugins", Mats Elfströms egen mall, privat repo; angiven av användaren, repots innehåll lästes inte, bara metadata via `gh api`) | MIT från 2026-10-24 (licensfil tillagd i mallrepot samma dag); upphovsman Mats Elfström. Detta projekt är GPL-2.0-or-later enligt `LICENSE` | `species_data/plugin.py`, `species_data/compat.py`, `species_data/provider.py`, `scripts/build_zip.py`, `tests/test_plugin_load.py`, `tests/test_metadata.py` |
| 2026-10-24 | Ritade pluginikonen (vitsippa) själv som SVG under sessionen. Ingen extern bild eller källa användes, och SLU:s logotyp användes inte | egen ritning | GPL-2.0-or-later som resten av projektet | `species_data/icon.svg` |
| 2026-10-24 | Körde kontrollskriptet från granskningsskillen `qgis-plugin-review` (bandit, detect-secrets, flake8, metadatakontroller) mot release-zip. Skriptet ligger inte i projektet. Skillen hänvisar till regler på plugins.qgis.org | skill `anthropic-skills:qgis-plugin-review` | licens okänd | `species_data/metadata.txt`, `species_data/plugin.py`, `docs/qgis-plugin-review.md` |
| 2026-10-28 | Läste som referens: SLU:s mejlsvar (2026-10-26) på supportmejlet, inklistrat av användaren. Inga kod- eller textutdrag kopierades; endast fakta (godkännande, gränser, rate limits) sammanfattades. Hänvisade integrationstester i SOS-repot lästes inte | mejl från support@artportalen.se (SLU) | ej tillämpligt (korrespondens) | `docs/utveckling/findings.md`, `docs/utveckling/PLAN.md` |
| 2026-10-28 | Läste som referens: klusterskripten `kluster_200.py`, `artportal_lokalisera_kluster_100.py`, README och CLAUDE.md (användarens eget repo). Idén att gruppera fynd till lokaler och klasserna (stark/sporadisk aktuell, historisk, ej återfunnen) hämtades därifrån; koden i `species_data/clustering.py` är nyskriven (avståndsbaserad länkning med noggrannhet i stället för rutnät). Ingen kod kopierad, men klassgränserna 5 och 15 år och namnen är samma som i skriptet | https://github.com/matself/publik-botanik-maps | GPL-3.0 (LICENSE i repot); upphovsman Mats Elfström. Detta projekt är GPL-2.0-or-later, så kopierad kod kräver att licensfrågan avgörs först | `species_data/clustering.py`, `species_data/locality_tab.py` |
| 2026-10-28 | Läste som referens: `docs/folje_vityxne_mv.html` (följeartskartan, utdata; skriptet som skapade den finns inte i repot) för att se hur samvariation redovisas: fält `nSpecies`, `species`, tema Lokalstatus/Artrikedom och färgskala. Ingen kod kopierad | https://github.com/matself/publik-botanik-maps | GPL-3.0; upphovsman Mats Elfström | inget än (underlag för fliken Samvariation) |
| 2026-10-28 | Läste som referens: `docs/utveckling/old_scripts/fynddata_lokalisera_kluster_100_multivariat.py` (användarens eget skript för följearter: 100 m-rutnät, alla arter i samma cell, `nSpecies` och `species`). Ingen kod kopierad | lokal fil i detta repo | upphovsman Mats Elfström; licens ej angiven i filen (publik-botanik-maps är GPL-3.0) | inget än (underlag för fliken Samvariation) |
| 2026-11-05 | Läste som referens: SLU:s uppföljande mejlsvar (nyckel per användare, WFS utan nyckel, önskemål om REST, fråga om testare), inklistrat av användaren. Inga utdrag kopierades; endast fakta sammanfattades | mejl från SLU | ej tillämpligt (korrespondens) | `docs/utveckling/findings.md` |
| 2026-11-05 | Läste som referens: sökresultat om iNaturalists API (rate limit, lagring av data, licenser). Sidorna lästes inte i sin helhet och inga utdrag kopierades | https://forum.inaturalist.org/t/discrepancy-between-documented-rate-limit-observed-rate-limit/8612 och https://forum.inaturalist.org/t/are-you-allowed-to-store-inaturalist-data-from-the-api-on-your-own-server/75969 | licens okänd (forumtext) | `docs/utveckling/kallor-och-organismgrupper.md` |
| 2026-11-05 | Läste som referens: en exportfil från Fynddata (GeoJSON) och dess filter.json, filter.md, citation.md och datasets.md, som användaren tillhandahöll, för kolumnnamn, filterstruktur och citeringstext. Inga utdrag kopierades. Filer med personuppgifter (observatör, användar-id) lades inte i förrådet och testerna använder påhittade data | filer från SLU Artdatabankens Fynddata, hämtade av användaren | ej tillämpligt (data från användarens egen sökning) | `species_data/fynddata_export.py`, `tests/test_fynddata_export.py` |
| 2026-11-15 | Läste som referens: hela mejltråden med SLU (2026-10-24 till 2026-11-11, PDF), inklistrad av användaren. Inga utdrag kopierades; endast fakta (namn, logotyp, formuleringar om datakällan) sammanfattades. Textförslagen om datasetet Artportalen användes i egna ord | mejltråd med support@artdatabanken.se (SLU) | ej tillämpligt (korrespondens) | `docs/utveckling/findings.md`, `docs/utveckling/PLAN.md`, `README.md`, `docs/anvandarhandledning.md`, `species_data/metadata.txt` |
| 2026-11-15 | Läste som referens: publiceringsreglerna och PyQGIS-handbokens avsnitt om plugin-metadata, för vad som gäller vid namnbyte efter publicering. Inga utdrag kopierades | https://plugins.qgis.org/docs/publish_plugin, https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/plugins.html | ej angiven (webbsidor) | `docs/utveckling/findings.md` |
| 2026-11-15 | Skrev svar på SLU:s mejl 2026-11-11 (namnbyte till Species Data (Sverige), nytt reponamn, textändringar, ingen logotyp). Svaret är inte en källa; texten står i avsnittet *Svar till SLU* nedan. Skickat av Mats (bekräftat 2026-11-15) | mejl till support@artdatabanken.se (SLU) | ej tillämpligt (korrespondens) | `docs/SOURCES.md` |
| 2026-11-24 | Läste som referens: FAQ-sidan om att byta namn på ett redan publicerat plugin (visningsnamn kräver mejl till administrationsteamet, paketets id/`package_name` ska aldrig bytas) | https://plugins.qgis.org/docs/faq | ej angiven (webbsida) | `docs/utveckling/TODO.md` |
| 2026-11-29 | Läste som referens: mejltråden med SLU (2026-10-24 till 2026-11-26, PDF), tillhandahållen av användaren. Inga utdrag kopierades; endast fakta (godkännandet av namnet, den nya begäran om namnbyte) sammanfattades | mejltråd med support@artdatabanken.se (SLU) | ej tillämpligt (korrespondens) | `docs/utveckling/namnbyte-qgis-utkast.md` |
| 2026-11-29 | Läste som referens: reglerna för namnbyte, publicering och godkännande samt pluginets egen sida. Inga utdrag kopierades | https://plugins.qgis.org/docs/faq, https://plugins.qgis.org/docs/publish_plugin, https://plugins.qgis.org/docs/approval_process, https://plugins.qgis.org/plugins/species_data/ | ej angiven (webbsidor) | `docs/utveckling/namnbyte-qgis-utkast.md` |
| 2026-11-29 | Läste som referens (via underagent): PyQGIS-handbokens avsnitt om plugin-metadata och publicering | https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/plugins.html, https://docs.qgis.org/latest/en/docs/pyqgis_developer_cookbook/plugins/releasing.html | ej angiven (webbsidor) | inget |
| 2026-11-29 | Sökte på webben om namnbyte för publicerade plugin. Bara sökresultatets sammanfattning lästes, inte sidorna | https://github.com/qgis/QGIS/issues/29422, https://github.com/opengeos/qgis-samgeo-plugin/pull/57, https://www.mail-archive.com/qgis-developer@lists.osgeo.org/msg56525.html | licens okänd | inget |
| 2026-11-29 | Läste som referens: några rader i installerade QGIS 3.44.2, för vilket namn tilläggshanteraren visar (översatt bara om `metadata.txt` har `name[sv]`). Ingen kod kopierad | `pyplugin_installer/installer_data.py` i QGIS 3.44.2 | GPL-2.0-or-later (QGIS) | `docs/anvandarhandledning.md` |

## Egna undersökningar utan extern kodkälla

Det här är inga källor att ange, men de förklarar var fakta kommer ifrån:

- Beteendet hos den öppna WFS-tjänsten (CQL, `bbox` kontra filter, `resultType=hits`, geometrifältet `point`, `startIndex`-sökning) har testats med direkta anrop. Resultaten står i `docs/utveckling/findings.md`.
- QGIS WFS-leverantörens beteende (`filter`, paginering, `restrictToRequestBBOX`) har provats i QGIS 3.44.2.
- `scripts/translations.py` skriver Qts `.qm`-format utan att Qts `lrelease` används. Formatet skrevs utifrån modellens allmänna kunskap, ingen källa lästes. Resultatet verifierades genom att ladda filen med `QTranslator` i QGIS och slå upp översättningar.

## Svar till SLU (skickat 2026-11-15)

Svar till Martin Käck på mejlet 2026-11-11. Skrivet i sessionen och skickat av Mats.

> Hej Martin!
>
> Tack för att du testade pluginet och stämde av internt.
>
> Jag har nu följt ert förslag:
>
> - **Titeln:** Pluginet heter **Species Data (Sverige)** (på svenska Artdata (Sverige)). SLU Artdatabanken ingår inte längre i namnet, men finns kvar i beskrivningen som datakälla.
> - **GitHub-repot:** Det heter nu `species-data-sweden-qgis-plugin`, så som du föreslog. De gamla länkarna vidarebefordras, så länken till installationsfilen i mitt tidigare mejl fungerar fortfarande.
> - **Texterna:** Jag har ändrat som du föreslog i README, användarhandledningen och beskrivningen. Species Observation System står utan "(Artportalen)", och det framgår att pluginet bara använder datasetet Artportalen. Det står "Artportalen dataset" på GitHubs huvudsida.
> - **Logotyper:** Pluginet använder inga logotyper från SLU eller SLU Artdatabanken.
>
> Det nya namnet syns i QGIS tilläggskatalog först när jag släpper nästa version. Jag har fortfarande en att-göra-lista att arbeta av före den, så det dröjer en tid. Tills dess visar katalogen det gamla namnet.
>
> Tack för bra synpunkter och för hjälpen med att göra det här rätt.
>
> Hälsning Mats.E
