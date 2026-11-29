# Utkast till SLU om 403 från WFS-tjänsten

Skrivet 2026-11-29. Skickat till Martin Käck samma dag (bekräftat av Mats). Svar inväntas. Det skickade brevet kan skilja sig från texten nedan.

Till: Martin Käck (SLU Artdatabanken), helst som svar i den tidigare tråden

Ämne: Filtrerade anrop till WFS-tjänsten nekas med 403 sedan 29 november

---

Hej Martin!

Som du bad om har jag påbörjat processen att ändra namn på mitt fristående QGIS-plugin. Det heter nu Species Data (Sverige), på svenska Artdata (Sverige), och jag har skickat begäran om namnbytet till QGIS administratörer. Jag vill fortsätta att samarbeta och att pluginet använder era tjänster på det sätt ni önskar.

När jag testade den omarbetade versionen (1.1.0) upptäckte jag ett problem som jag vill berätta om. Sedan idag, 29 november, nekas filtrerade sökningar mot den öppna WFS-tjänsten (`https://sosgeo.artdata.slu.se/geoserver/SOS/ows`, lagret `SOS:SpeciesObservations`) med `403 Forbidden` och texten "Access denied". Sökningarna fungerade när jag testade för några dagar sedan.

Det beror inte på omarbetningen: felet drabbar både den tidigare publicerade versionen 1.0.1 i QGIS 4 och 1.1.0 i QGIS 3. Samma fel uppstår med QGIS egen WFS-klient utan pluginet, när man sätter ett filter på lagret.

**Det här går igenom (200):**

- `GetCapabilities` och `DescribeFeatureType`
- `GetFeature` utan filter
- `CQL_Filter` med ett enda villkor, till exempel exemplet i er dokumentation (provat även i webbläsare):

```
https://sosgeo.artdata.slu.se/geoserver/SOS/ows?service=wfs&version=2.0.0&request=GetFeature&typeName=SOS:SpeciesObservations&outputFormat=application/json&count=10&CQL_Filter=organismGroup='Kärlväxter'
```

**Det här nekas (403):**

1. Parametern `filter` med OGC XML, även med ett enda villkor (`dataProviderId = 1`). Samma svar fick jag från en annan uppkoppling, där anropet utan filter gick igenom:

```
https://sosgeo.artdata.slu.se/geoserver/SOS/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=SOS:SpeciesObservations&maxFeatures=1&outputFormat=application/json&propertyName=occurrenceId&filter=%3Cogc%3AFilter%20xmlns%3Aogc%3D%22http%3A%2F%2Fwww.opengis.net%2Fogc%22%3E%3Cogc%3APropertyIsEqualTo%3E%3Cogc%3APropertyName%3EdataProviderId%3C%2Fogc%3APropertyName%3E%3Cogc%3ALiteral%3E1%3C%2Fogc%3ALiteral%3E%3C%2Fogc%3APropertyIsEqualTo%3E%3C%2Fogc%3AFilter%3E
```

2. `CQL_FILTER` med flera villkor, med version 1.0.0:

```
organismGroup='Kärlväxter' AND BBOX(point,13.651623972411508,56.670280558927594,13.706771713535797,56.67768692236343,'EPSG:4326') AND isPresentObservation=true AND dataProviderId=1 AND isUncertainIdentification=false
```

Den första `403` jag har i loggen kom kl. 11.19 svensk tid. Pluginet anger sig med huvudet `X-Requesting-System`, men XML-filtret nekas även utan det.

Mina frågor:

1. Är spärren avsiktlig, och kommer filtrerade anrop att tillåtas igen?
2. Om inte: hur vill ni att pluginet ska filtrera framöver, med `CQL_Filter` inom vissa gränser eller på något annat sätt?
3. Har pluginets anrop orsakat något problem hos er som jag bör rätta?

Tidigare i höst skrev ni att WFS går att använda utan nyckel, men att ni hellre ser att REST-API:et används. Om det nu är den vägen som gäller vill jag gärna veta det, eftersom varje användare då behöver en egen nyckel och pluginet måste byggas om.

Jag ändrar inget i hur pluginet anropar tjänsten förrän jag har hört från er. Om någon annan hos er hanterar WFS-tjänsten får du gärna skicka det vidare.

Hälsning Mats.E
