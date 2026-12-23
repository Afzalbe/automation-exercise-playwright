import re

import pytest
from playwright.sync_api import expect

from pages.products_page import ProductsPage
from pages.product_detail_page import ProductDetailPage


@pytest.mark.smoke
def test_ae_6_all_products_and_product_detail(home_page, page):
    # Act: Products sahifasiga o'tamiz
    home_page.header.products_link.click()
    products_page = ProductsPage(page)

    # Assert: sahifa ochildi va mahsulotlar bor
    expect(products_page.title).to_be_visible()
    expect(products_page.product_cards.first).to_be_visible()
    assert products_page.product_cards.count() > 0

    # Act: birinchi mahsulotni ochamiz
    products_page.open_first_product()
    detail = ProductDetailPage(page)

    # Assert: mahsulot sahifasi ochildi va barcha ma'lumotlar ko'rinadi
    expect(page).to_have_url(re.compile(r".*/product_details/\d+"))

    for field in [
        detail.name,
        detail.category,
        detail.price,
        detail.availability,
        detail.condition,
        detail.brand,
    ]:
        expect(field).to_be_visible() 

@pytest.mark.smoke
def test_ae_7_search_product_by_name(page):
    products_page = ProductsPage(page).open()
    products_page.search("Top")


    expect(products_page.search_title).to_be_visible()
    expect(products_page.product_names.first).to_be_visible()
    expect(products_page.product_name).to_contain_text(["Blue Top"])

def test_ae_8_search_non_existing_product(page):
    # Arrange
    products_page = ProductsPage(page).open()

    # Act
    products_page.search("xyz123notexist")

    # Assert: qidiruv ishladi, lekin natija yo'q
    expect(products_page.search_title).to_be_visible()
    expect(products_page.product_cards).to_have_count(0)    