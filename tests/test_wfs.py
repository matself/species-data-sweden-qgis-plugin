"""WFS helpers. No QGIS or network needed."""
from species_data.wfs import WFS_URL, without_urls


def test_a_network_error_names_the_host_instead_of_quoting_the_url():
    url = f"{WFS_URL}?service=WFS&filter=%3Cogc%3AFilter" + "+x" * 800
    message = without_urls(f"Error transferring {url} - server replied: Forbidden")
    assert message == "Error transferring sosgeo.artdata.slu.se - server replied: Forbidden"


def test_a_message_without_a_url_is_unchanged():
    assert without_urls("The service did not return GeoJSON") == "The service did not return GeoJSON"
