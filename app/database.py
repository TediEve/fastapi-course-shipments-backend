import sqlite3
from contextlib import contextmanager
from typing import Any

from app.schemas import ShipmentGet, ShipmentUpdate


class ShipmentsDB:
    def connect_to_db(self):
        self.conn = sqlite3.connect("sqlite.db", check_same_thread=False)
        self.cursor = self.conn.cursor()

    def create_table(self):
        self.cursor.execute(
            """CREATE TABLE IF NOT EXISTS shipment(
            id INTEGER PRIMARY KEY, content TEXT, weight REAL, status TEXT
            )"""
        )
        self.cursor.execute(
            "CREATE UNIQUE INDEX IF NOT EXISTS shipment_id_unique ON shipments(id)"
        )

    def create(self, shipment: ShipmentGet) -> int:
        self.cursor.execute("SELECT MAX(id) FROM shipments")
        res = self.cursor.fetchone()
        new_id = res[0]+1
        self.cursor.execute(
            "INSERT OR IGNORE INTO shipments (id, content, weight, status) "
            "VALUES (:id, :content, :weight, :status)",
           {
               'id': new_id,
               **shipment.model_dump(),
               'status': 'placed'
           } 
        )
        self.conn.commit()
        return new_id


    def get(self, id: int) -> dict[str, Any] | None:
        self.cursor.execute("""
            SELECT *
            FROM shipments
            WHERE id = ?""",
            (id,)
            )
        res = self.cursor.fetchone()
        return{
            'id': res[0],
            'content': res[1],
            'weight': res[2],
            'status': res[3]
        } if res is not None else None

    def update(self, id:int, shipment: ShipmentUpdate) -> dict[str, Any] | None:
        self.cursor.execute('' \
        'UPDATE shipments ' \
        'SET status = :status ' \
        'WHERE id = :id ',
        {'id': id, **shipment.model_dump()})
        self.conn.commit()
        return self.get(id)

    def delete(self, id: int):
        self.cursor.execute('' \
        'DELETE FROM shipments ' \
        'WHERE id = ? ',
        {'id': id})
        self.conn.commit()

    def close(self):
        self.conn.close()

    def __enter__(self):
        self.connect_to_db()
        self.create_table()
        return self

    def __exit__(self, *arg):
        self.close()


@contextmanager
def managed_db():
    shipments_db = ShipmentsDB()
    shipments_db.connect_to_db()
    shipments_db.create_table()
    try:
        yield shipments_db
    finally:
        shipments_db.close()