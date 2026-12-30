import os
import random
from datetime import date, timedelta

from sqlalchemy import ForeignKey, create_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column

engine = create_engine(os.environ["DB_URL"])


class Base(DeclarativeBase):
    pass


class Supplier(Base):
    __tablename__ = "suppliers"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str]


class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    supplier_id: Mapped[int] = mapped_column(ForeignKey("suppliers.id"))
    order_date: Mapped[date]
    promised_date: Mapped[date]


class Delivery(Base):
    __tablename__ = "deliveries"
    id: Mapped[int] = mapped_column(primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"))
    delivered_date: Mapped[date]
    extra_cost: Mapped[int]


random.seed(42)
Base.metadata.drop_all(engine)  # re-run chesthe ee 3 tables fresh ga create avthayi
Base.metadata.create_all(engine)

# supplier name: maximum delay days
suppliers = {"Alpha Steel": 2, "Beta Metals": 10, "Gamma Alloys": 5, "Delta Supplies": 15}

with Session(engine) as session:
    for sid, name in enumerate(suppliers, start=1):
        session.add(Supplier(id=sid, name=name))
    session.flush()

    for oid in range(1, 201):
        sid = random.randint(1, 4)
        max_delay = list(suppliers.values())[sid - 1]
        ordered = date(2026, 1, 1) + timedelta(days=random.randint(0, 300))
        promised = ordered + timedelta(days=20)
        delay = random.randint(-3, max_delay)
        session.add(Order(id=oid, supplier_id=sid, order_date=ordered, promised_date=promised))
        session.flush()
        session.add(Delivery(
            order_id=oid,
            delivered_date=promised + timedelta(days=delay),
            extra_cost=max(delay, 0) * random.randint(200, 500),
        ))
    session.commit()

print("Done: 4 suppliers, 200 orders, 200 deliveries")