"""usgrid: an eptr2-style entry point to US power market data.

Discovery works with no extra dependencies:

    from usgrid import catalog
    catalog.search("lmp day ahead")
    catalog.by_eptr2("mcp")

Fetching needs the `usgrid` extra (gridstatus, pandas, pyarrow):

    from usgrid import USGrid
    df = USGrid().call("isone-da-lmp", "2026-10-01")

Design: docs/usgrid.md. Decision record: docs/decisions/0003-us-data-system.md.
"""

from usgrid.client import EmptyResult, MissingCredentials, MissingDependency, USGrid

__all__ = ["USGrid", "EmptyResult", "MissingCredentials", "MissingDependency"]
