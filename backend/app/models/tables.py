from datetime import datetime

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.models.database import Base


class Chain(Base):
    __tablename__ = "chains"

    id: Mapped[int] = mapped_column(primary_key=True)
    chain_id: Mapped[str] = mapped_column(String(20), unique=True)
    name_he: Mapped[str] = mapped_column(String(100))
    name_en: Mapped[str] = mapped_column(String(100))
    data_provider: Mapped[str] = mapped_column(String(50))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    stores: Mapped[list["Store"]] = relationship(back_populates="chain")
    delivery_fee: Mapped["DeliveryFee | None"] = relationship(back_populates="chain")


class Store(Base):
    __tablename__ = "stores"

    id: Mapped[int] = mapped_column(primary_key=True)
    chain_id: Mapped[int] = mapped_column(ForeignKey("chains.id"))
    store_id: Mapped[str] = mapped_column(String(20))
    sub_chain_id: Mapped[str | None] = mapped_column(String(20))
    sub_chain_name: Mapped[str | None] = mapped_column(String(100))
    store_name: Mapped[str | None] = mapped_column(String(200))
    address: Mapped[str | None] = mapped_column(String(300))
    city: Mapped[str | None] = mapped_column(String(100))
    zip_code: Mapped[str | None] = mapped_column(String(20))
    store_type: Mapped[int | None] = mapped_column(SmallInteger)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    chain: Mapped["Chain"] = relationship(back_populates="stores")
    prices: Mapped[list["Price"]] = relationship(back_populates="store")

    __table_args__ = (
        UniqueConstraint("chain_id", "store_id"),
        Index("idx_stores_city", "city"),
        Index("idx_stores_chain_id", "chain_id"),
    )


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)
    item_code: Mapped[str] = mapped_column(String(20))
    item_type: Mapped[int] = mapped_column(SmallInteger)
    chain_id: Mapped[int | None] = mapped_column(ForeignKey("chains.id"))
    name: Mapped[str] = mapped_column(String(300))
    manufacturer_name: Mapped[str | None] = mapped_column(String(200))
    manufacturer_description: Mapped[str | None] = mapped_column(String(500))
    manufacture_country: Mapped[str | None] = mapped_column(String(100))
    unit_qty: Mapped[float | None] = mapped_column(Numeric(10, 2))
    quantity: Mapped[float | None] = mapped_column(Numeric(10, 2))
    unit_of_measure: Mapped[str | None] = mapped_column(String(50))
    is_weighted: Mapped[bool] = mapped_column(Boolean, default=False)
    qty_in_package: Mapped[int | None] = mapped_column(Integer)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    prices: Mapped[list["Price"]] = relationship(back_populates="product")

    __table_args__ = (
        UniqueConstraint("item_code", "item_type", "chain_id"),
        Index("idx_products_item_code", "item_code"),
    )


class Price(Base):
    __tablename__ = "prices"

    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    price: Mapped[float] = mapped_column(Numeric(10, 2))
    unit_of_measure_price: Mapped[float | None] = mapped_column(Numeric(10, 4))
    allow_discount: Mapped[bool] = mapped_column(Boolean, default=True)
    item_status: Mapped[int] = mapped_column(SmallInteger, default=0)
    file_timestamp: Mapped[datetime] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    store: Mapped["Store"] = relationship(back_populates="prices")
    product: Mapped["Product"] = relationship(back_populates="prices")

    __table_args__ = (
        UniqueConstraint("store_id", "product_id"),
        Index("idx_prices_product_id", "product_id"),
        Index("idx_prices_store_id", "store_id"),
    )


class DeliveryFee(Base):
    __tablename__ = "delivery_fees"

    id: Mapped[int] = mapped_column(primary_key=True)
    chain_id: Mapped[int] = mapped_column(ForeignKey("chains.id"), unique=True)
    standard_fee: Mapped[float] = mapped_column(Numeric(10, 2))
    minimum_order: Mapped[float | None] = mapped_column(Numeric(10, 2))
    free_delivery_threshold: Mapped[float | None] = mapped_column(Numeric(10, 2))
    reduced_fee_threshold: Mapped[float | None] = mapped_column(Numeric(10, 2))
    reduced_fee: Mapped[float | None] = mapped_column(Numeric(10, 2))
    self_pickup_fee: Mapped[float | None] = mapped_column(Numeric(10, 2))
    notes: Mapped[str | None] = mapped_column(Text)
    last_verified: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
    )

    chain: Mapped["Chain"] = relationship(back_populates="delivery_fee")


class Promotion(Base):
    """Active store promotions. Schema created now, ingestion deferred to Phase 2."""

    __tablename__ = "promotions"

    id: Mapped[int] = mapped_column(primary_key=True)
    store_id: Mapped[int] = mapped_column(ForeignKey("stores.id"))
    promotion_id: Mapped[str] = mapped_column(String(50))
    description: Mapped[str | None] = mapped_column(Text)
    start_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    end_date: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    reward_type: Mapped[str | None] = mapped_column(String(50))
    min_qty: Mapped[int | None] = mapped_column(Integer)
    max_qty: Mapped[int | None] = mapped_column(Integer)
    discount_rate: Mapped[float | None] = mapped_column(Numeric(10, 2))
    discount_type: Mapped[int | None] = mapped_column(SmallInteger)
    min_purchase_amount: Mapped[float | None] = mapped_column(Numeric(10, 2))
    discounted_price: Mapped[float | None] = mapped_column(Numeric(10, 2))
    requires_coupon: Mapped[bool] = mapped_column(Boolean, default=False)
    remarks: Mapped[str | None] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    items: Mapped[list["PromotionItem"]] = relationship(back_populates="promotion")

    __table_args__ = (
        UniqueConstraint("store_id", "promotion_id"),
        Index("idx_promotions_store_end_date", "store_id", "end_date"),
    )


class PromotionItem(Base):
    __tablename__ = "promotion_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    promotion_id: Mapped[int] = mapped_column(ForeignKey("promotions.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))

    promotion: Mapped["Promotion"] = relationship(back_populates="items")
    product: Mapped["Product"] = relationship()

    __table_args__ = (UniqueConstraint("promotion_id", "product_id"),)
