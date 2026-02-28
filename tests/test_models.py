from __future__ import annotations

from rpa_ph.models import ProductItem, utc_now


def test_product_item_parse() -> None:
    item = ProductItem(
        title="Example Product",
        url="https://www.producthunt.com/posts/example-product",
        captured_at_utc=utc_now(),
    )
    assert item.title == "Example Product"
    assert "producthunt.com/posts/example-product" in str(item.url)

