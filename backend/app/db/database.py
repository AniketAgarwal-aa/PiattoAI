"""
SQLite Persistence Layer for PiattoAI:
- Versioned Food Digital Twins
- Meal Diary & Before/After Consumption Logs (with consumed/prepared/shared/reference status)
- Kitchen Inventory & Grocery Items
- User Corrections & Active-Learning Review Queue
- Dataset Annotation Records
"""
from __future__ import annotations

import json
import sqlite3
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional

DB_PATH = Path(__file__).resolve().parents[3] / "data" / "piattoai.db"


def get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS digital_twins (
                id TEXT PRIMARY KEY,
                dish_id TEXT NOT NULL,
                dish_name TEXT NOT NULL,
                version INTEGER NOT NULL DEFAULT 1,
                payload_json TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS meal_logs (
                id TEXT PRIMARY KEY,
                twin_id TEXT,
                dish_name TEXT NOT NULL,
                meal_category TEXT NOT NULL,
                consumption_status TEXT NOT NULL DEFAULT 'consumed',
                consumed_fraction REAL NOT NULL DEFAULT 1.0,
                initial_mass_g REAL NOT NULL,
                remaining_mass_g REAL NOT NULL DEFAULT 0.0,
                waste_reason TEXT DEFAULT '',
                energy_kcal REAL NOT NULL,
                protein_g REAL NOT NULL,
                carbs_g REAL NOT NULL,
                fat_g REAL NOT NULL,
                fiber_g REAL DEFAULT 0.0,
                sodium_mg REAL DEFAULT 0.0,
                notes TEXT DEFAULT '',
                logged_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS kitchen_inventory (
                id TEXT PRIMARY KEY,
                item_name TEXT NOT NULL,
                category TEXT NOT NULL,
                quantity_g REAL NOT NULL,
                unit TEXT NOT NULL DEFAULT 'g',
                purchase_date TEXT,
                expiry_date TEXT,
                estimated_cost_inr REAL DEFAULT 0.0,
                storage_guidance TEXT DEFAULT '',
                updated_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS corrections_queue (
                id TEXT PRIMARY KEY,
                twin_id TEXT,
                correction_type TEXT NOT NULL,
                original_value TEXT,
                corrected_value TEXT,
                status TEXT NOT NULL DEFAULT 'pending_review',
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS household_recipes (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                cuisine TEXT NOT NULL,
                cooking_method TEXT NOT NULL,
                components_json TEXT NOT NULL,
                notes TEXT DEFAULT '',
                created_at TEXT NOT NULL
            );
            """
        )

        # Seed realistic starter kitchen inventory if empty (clearly tagged as sample starter pantry)
        cur = conn.execute("SELECT COUNT(*) FROM kitchen_inventory")
        if cur.fetchone()[0] == 0:
            now = datetime.now(timezone.utc).isoformat()
            starter = [
                ("inv_1", "Basmati Rice (Aged)", "Grains & Cereals", 2000.0, "g", "2026-12-01", "2027-06-01", 280.0, "Store in airtight container in cool, dry pantry.", now),
                ("inv_2", "Fresh Paneer Block", "Dairy", 400.0, "g", "2026-12-10", "2026-12-16", 170.0, "Refrigerate at 2–4°C; immerse in fresh water if opened.", now),
                ("inv_3", "Toor Dal (Split Pigeon Pea)", "Lentils & Legumes", 1000.0, "g", "2026-11-25", "2027-05-25", 185.0, "Keep dry and sealed away from humidity.", now),
                ("inv_4", "Roma Tomatoes", "Vegetables", 750.0, "g", "2026-12-10", "2026-12-17", 45.0, "Store stem-side down at cool room temperature or crisper.", now),
                ("inv_5", "Amul Taaza Toned Milk", "Dairy", 1000.0, "ml", "2026-12-11", "2026-12-15", 56.0, "Refrigerate immediately after opening; consume within 48h.", now),
                ("inv_6", "Fresh Coriander & Curry Leaves", "Herbs & Aromatics", 120.0, "g", "2026-12-11", "2026-12-15", 25.0, "Wrap loosely in damp paper towel in refrigerator crisper.", now),
            ]
            conn.executemany(
                "INSERT INTO kitchen_inventory (id, item_name, category, quantity_g, unit, purchase_date, expiry_date, estimated_cost_inr, storage_guidance, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                starter,
            )


def save_digital_twin(dish_id: str, dish_name: str, payload: Dict[str, Any], twin_id: Optional[str] = None) -> Dict[str, Any]:
    now = datetime.now(timezone.utc).isoformat()
    tid = twin_id or f"twin_{uuid.uuid4().hex[:10]}"
    version = 1
    with get_conn() as conn:
        existing = conn.execute("SELECT version FROM digital_twins WHERE id = ?", (tid,)).fetchone()
        if existing:
            version = int(existing["version"]) + 1
            conn.execute(
                "UPDATE digital_twins SET dish_id=?, dish_name=?, version=?, payload_json=?, updated_at=? WHERE id=?",
                (dish_id, dish_name, version, json.dumps(payload), now, tid),
            )
        else:
            conn.execute(
                "INSERT INTO digital_twins (id, dish_id, dish_name, version, payload_json, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (tid, dish_id, dish_name, version, json.dumps(payload), now, now),
            )
    return {"twin_id": tid, "version": version, "updated_at": now}


def list_meal_logs(limit: int = 50) -> List[Dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM meal_logs ORDER BY logged_at DESC LIMIT ?", (limit,)).fetchall()
        return [dict(r) for r in rows]


def add_meal_log(record: Dict[str, Any]) -> Dict[str, Any]:
    lid = f"meal_{uuid.uuid4().hex[:10]}"
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO meal_logs (
                id, twin_id, dish_name, meal_category, consumption_status, consumed_fraction,
                initial_mass_g, remaining_mass_g, waste_reason, energy_kcal, protein_g,
                carbs_g, fat_g, fiber_g, sodium_mg, notes, logged_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                lid, record.get("twin_id"), record["dish_name"], record.get("meal_category", "lunch"),
                record.get("consumption_status", "consumed"), float(record.get("consumed_fraction", 1.0)),
                float(record["initial_mass_g"]), float(record.get("remaining_mass_g", 0.0)),
                record.get("waste_reason", ""), float(record["energy_kcal"]), float(record["protein_g"]),
                float(record["carbs_g"]), float(record["fat_g"]), float(record.get("fiber_g", 0.0)),
                float(record.get("sodium_mg", 0.0)), record.get("notes", ""), now,
            ),
        )
    return {"id": lid, "logged_at": now, **record}


def delete_meal_log(log_id: str) -> bool:
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM meal_logs WHERE id = ?", (log_id,))
        return cur.rowcount > 0


def update_before_after(log_id: str, remaining_mass_g: float, waste_reason: str = "") -> Optional[Dict[str, Any]]:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM meal_logs WHERE id = ?", (log_id,)).fetchone()
        if not row:
            return None
        init_m = max(1.0, float(row["initial_mass_g"]))
        rem = max(0.0, min(init_m, float(remaining_mass_g)))
        consumed_frac = round(max(0.0, (init_m - rem) / init_m), 3)
        conn.execute(
            "UPDATE meal_logs SET remaining_mass_g=?, consumed_fraction=?, waste_reason=? WHERE id=?",
            (rem, consumed_frac, waste_reason, log_id),
        )
        updated = conn.execute("SELECT * FROM meal_logs WHERE id = ?", (log_id,)).fetchone()
        return dict(updated)


def list_inventory() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM kitchen_inventory ORDER BY expiry_date ASC").fetchall()
        return [dict(r) for r in rows]


def add_inventory_item(item: Dict[str, Any]) -> Dict[str, Any]:
    iid = f"inv_{uuid.uuid4().hex[:8]}"
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO kitchen_inventory (id, item_name, category, quantity_g, unit, purchase_date, expiry_date, estimated_cost_inr, storage_guidance, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (
                iid, item["item_name"], item.get("category", "Pantry"),
                float(item.get("quantity_g", 250.0)), item.get("unit", "g"),
                item.get("purchase_date", now[:10]), item.get("expiry_date", ""),
                float(item.get("estimated_cost_inr", 0.0)),
                item.get("storage_guidance", "Store according to package instructions."), now,
            ),
        )
    return {"id": iid, "updated_at": now, **item}


def delete_inventory_item(item_id: str) -> bool:
    with get_conn() as conn:
        cur = conn.execute("DELETE FROM kitchen_inventory WHERE id = ?", (item_id,))
        return cur.rowcount > 0


def add_correction(twin_id: Optional[str], correction_type: str, original_value: str, corrected_value: str) -> Dict[str, Any]:
    cid = f"corr_{uuid.uuid4().hex[:8]}"
    now = datetime.now(timezone.utc).isoformat()
    with get_conn() as conn:
        conn.execute(
            "INSERT INTO corrections_queue (id, twin_id, correction_type, original_value, corrected_value, status, created_at) VALUES (?, ?, ?, ?, ?, 'pending_review', ?)",
            (cid, twin_id, correction_type, original_value, corrected_value, now),
        )
    return {"id": cid, "status": "pending_review", "created_at": now}


def list_corrections() -> List[Dict[str, Any]]:
    with get_conn() as conn:
        rows = conn.execute("SELECT * FROM corrections_queue ORDER BY created_at DESC LIMIT 50").fetchall()
        return [dict(r) for r in rows]
