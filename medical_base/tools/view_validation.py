# Copyright 2026 CreuBlanca
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

import logging
import os

from lxml import etree

from odoo import tools
from odoo.tools import view_validation

_logger = logging.getLogger(__name__)

_RNG_NS = "http://relaxng.org/ns/structure/1.0"

NEW_TREE_DECORATIONS = [
    "decoration-mr-report",
    "decoration-mr-external",
    "decoration-mr-prescription",
    "decoration-mr-laboratory",
]


def _patch_tree_view_schema():
    try:
        with tools.file_open(os.path.join("base", "rng", "tree_view.rng")) as frng:
            relaxng_doc = etree.parse(frng)
    except Exception:  # pragma: no cover
        _logger.exception("Failed to load tree_view.rng for patching")
        return

    tree_element = relaxng_doc.find(
        ".//{%s}define[@name='tree']/{%s}element[@name='tree']" % (_RNG_NS, _RNG_NS)
    )
    if tree_element is None:  # pragma: no cover
        _logger.error("Could not find the <tree> element definition in tree_view.rng")
        return

    for name in NEW_TREE_DECORATIONS:
        optional = etree.SubElement(tree_element, "{%s}optional" % _RNG_NS)
        etree.SubElement(optional, "{%s}attribute" % _RNG_NS, name=name)

    try:
        view_validation._relaxng_cache["tree"] = etree.RelaxNG(relaxng_doc)
    except Exception:  # pragma: no cover
        _logger.exception("Failed to compile the patched tree_view.rng schema")


_patch_tree_view_schema()
