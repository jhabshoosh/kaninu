from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel


# --- Chain ---


class ChainResponse(BaseModel):
    id: int
    chain_id: str
    name_he: str
    name_en: str

    model_config = {"from_attributes": True}


# --- Store ---


class StoreResponse(BaseModel):
    id: int
    chain_id: int
    store_id: str
    sub_chain_name: str | None
    store_name: str | None
    address: str | None
    city: str | None

    model_config = {"from_attributes": True}


# --- Product ---


class ProductResponse(BaseModel):
    id: int
    item_code: str
    item_type: int
    name: str
    manufacturer_name: str | None
    quantity: Decimal | None
    unit_of_measure: str | None
    is_weighted: bool
    qty_in_package: int | None

    model_config = {"from_attributes": True}


# --- Price ---


class PriceResponse(BaseModel):
    id: int
    store_id: int
    product_id: int
    price: Decimal
    unit_of_measure_price: Decimal | None
    file_timestamp: datetime

    model_config = {"from_attributes": True}


class ProductPriceResponse(BaseModel):
    """Product with its price at a specific store — used in comparison results."""

    product: ProductResponse
    price: Decimal
    unit_of_measure_price: Decimal | None
    store_id: int
    chain_name_he: str
    chain_name_en: str


# --- Delivery Fee ---


class DeliveryFeeResponse(BaseModel):
    chain_id: int
    standard_fee: Decimal
    minimum_order: Decimal | None
    free_delivery_threshold: Decimal | None
    reduced_fee_threshold: Decimal | None
    reduced_fee: Decimal | None
    notes: str | None

    model_config = {"from_attributes": True}


# --- Price Comparison ---


class StoreTotal(BaseModel):
    """Total basket cost at a single store."""

    chain_id: int
    chain_name_he: str
    chain_name_en: str
    store_id: int
    subtotal: Decimal
    delivery_fee: Decimal
    total: Decimal
    items_found: int
    items_missing: int
    minimum_order_met: bool


class ComparisonResponse(BaseModel):
    """Full comparison result across all stores."""

    store_totals: list[StoreTotal]
    item_breakdown: list[ProductPriceResponse]
