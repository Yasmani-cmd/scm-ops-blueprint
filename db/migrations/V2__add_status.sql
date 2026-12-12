ALTER TABLE items ADD COLUMN estado TEXT NOT NULL DEFAULT 'activo';
INSERT INTO items (nombre, version_origen, estado)
SELECT 'Servicio Core SCM', 'v0.1.0', 'activo'
WHERE NOT EXISTS (SELECT 1 FROM items WHERE nombre = 'Servicio Core SCM');
