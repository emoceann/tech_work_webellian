import uuid

from sqlalchemy import ForeignKey, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from inventory.infrastructure.persistence.database import Base


class ProductORM(Base):
    __tablename__ = "products"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str] = mapped_column(String(1000), nullable=False, default="")
    price: Mapped[float] = mapped_column(Numeric(10, 2), nullable=False)
    catalog_id: Mapped[str | None] = mapped_column(
        String(36), ForeignKey("catalogs.id", ondelete="SET NULL"), nullable=True
    )

    catalog: Mapped["CatalogORM | None"] = relationship(  # noqa: F821
        "CatalogORM", back_populates="products"
    )
