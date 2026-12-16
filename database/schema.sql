CREATE TABLE IF NOT EXISTS videos(
 id INTEGER PRIMARY KEY, filename TEXT, video_path TEXT, uploaded_at TEXT,
 processing_status TEXT, total_frames_processed INTEGER DEFAULT 0);
CREATE TABLE IF NOT EXISTS images(
 id INTEGER PRIMARY KEY, filename TEXT, image_path TEXT, processed_image_path TEXT,
 captured_at TEXT, capture_date TEXT, capture_time TEXT, source_type TEXT,
 detected_objects TEXT, detection_count INTEGER DEFAULT 0, processed INTEGER DEFAULT 0,
 video_id INTEGER REFERENCES videos(id) ON DELETE SET NULL);
CREATE TABLE IF NOT EXISTS detections(
 id INTEGER PRIMARY KEY, image_id INTEGER NOT NULL REFERENCES images(id) ON DELETE CASCADE,
 class_name TEXT, confidence REAL, x1 REAL, y1 REAL, x2 REAL, y2 REAL);
CREATE INDEX IF NOT EXISTS idx_date ON images(capture_date);
