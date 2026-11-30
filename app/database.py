import sqlite3
from typing import Any

from app.schemas import ShipmentGet, ShipmentUpdate

class ShipmentsDB:
    def __init__(self):
        self.conn = sqlite3.connect("sqlite.db", check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create_table()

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
