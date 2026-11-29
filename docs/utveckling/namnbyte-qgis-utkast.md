# Utkast: begäran om namnbyte till QGIS Plugin Administration

Skickat av Mats (meddelat 2026-11-29), med viss omarbetning: texten nedan är utkastet, inte den skickade versionen. Inget svar än. Kravet var att skicka från författaradressen i `metadata.txt`, det kräver FAQ-sidan (https://plugins.qgis.org/docs/faq, kontrollerad 2026-11-29).

**Till:** tim@kartoza.com, lova@kartoza.com

**Ämne:** Display name change request: plugin species_data (ID 6865)

---

Dear QGIS Plugin Administration team,

I am the author of the plugin below, and I would like to request a change of its display name, as described in the plugin repository FAQ.

- Plugin: https://plugins.qgis.org/plugins/species_data/
- Plugin ID: 6865
- Package name: species_data (unchanged)
- Uploader: matself
- Current display name: Species Data (SLU Artdatabanken)
- New display name: Species Data (Sverige)

**Why**

The change is requested by the owner of the data that the plugin fetches, SLU Artdatabanken (the SLU Swedish Species Information Centre). I asked them about the name before publishing, and they approved it in writing on 26 October 2026. They have since changed their position: with the organisation's name in the title, the plugin can be mistaken for an official add-on of theirs, and they may publish a QGIS plugin of their own in the future. On 26 November 2026 they asked me to request the name change from you.

This concerns only the name. Their permission to publish the plugin as an independent, open-source plugin still stands.

I renamed the plugin once before, in the source code, but reverted the change before releasing it, when I found that the display name can only be changed on request to you. As SLU Artdatabanken still wants the change, I now have to go back on that decision.

**The repository is not renamed**

Only the display name changes. The GitHub repository keeps its name, https://github.com/matself/species-data-sweden-qgis-plugin, and so does the package, species_data. The repository was renamed earlier, so the links in the published version 1.0.1 still show the old address, which GitHub redirects.

**My plan**

1. You change the display name to "Species Data (Sverige)".
2. After that, I upload a new version with all the name changes: metadata.txt, the user interface and the documentation. In the Swedish translation of the interface the name will be "Artdata (Sverige)". As the package name is unchanged, existing installations can be upgraded as usual. The links in the new version point to the current repository address.

Could you let me know when the name has been changed, or tell me if you would rather have the new version uploaded first? I am happy to provide anything you need to verify the request, including the correspondence with SLU Artdatabanken (in Swedish).

Kind regards,
Mats Elfström
GitHub: matself
