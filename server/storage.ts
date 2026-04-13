import { drizzle } from "drizzle-orm/better-sqlite3";
import Database from "better-sqlite3";
import * as schema from "@shared/schema";
import { renderHistory, type InsertRenderHistory, type RenderHistory } from "@shared/schema";

const sqlite = new Database("data.db");
const db = drizzle(sqlite, { schema });

// Create tables
sqlite.exec(`
  CREATE TABLE IF NOT EXISTS render_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    concept_id TEXT NOT NULL,
    title TEXT NOT NULL,
    rendered_at TEXT NOT NULL
  )
`);

export interface IStorage {
  addHistory(entry: InsertRenderHistory): RenderHistory;
  getHistory(): RenderHistory[];
}

export const storage: IStorage = {
  addHistory(entry) {
    return db.insert(renderHistory).values(entry).returning().get();
  },
  getHistory() {
    return db.select().from(renderHistory).all().reverse().slice(0, 20);
  },
};
