from django.test import SimpleTestCase

from sites_conformes.core.widgets import DsfrIconPickerWidget


class DsfrIconPickerWidgetTestCase(SimpleTestCase):
    def test_media_only_loads_the_dsfr_icons_stylesheet(self):
        # The picker only needs the fr-icon-* classes: the whole utility stylesheet is twice as heavy
        stylesheets = DsfrIconPickerWidget().media._css["all"]

        self.assertIn("dsfr/dist/utility/icons/icons.main.min.css", stylesheets)
        self.assertNotIn("dsfr/dist/utility/utility.min.css", stylesheets)
