-- ==========================================
-- COURIER TRACKING SYSTEM DATABASE SCHEMA
-- DATABASE: MySQL
-- ==========================================

CREATE DATABASE IF NOT EXISTS courier_db;
USE courier_db;

-- 1. Create Users Table (Django Custom User Table mapping)
-- Standard Django auth custom user table with phone and role
CREATE TABLE IF NOT EXISTS tracker_customuser (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(150) NOT NULL UNIQUE,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(254) NOT NULL UNIQUE,
    password VARCHAR(128) NOT NULL,
    phone VARCHAR(20) NOT NULL,
    role VARCHAR(20) NOT NULL, -- 'customer' or 'admin'
    is_superuser TINYINT(1) NOT NULL DEFAULT 0,
    is_staff TINYINT(1) NOT NULL DEFAULT 0,
    is_active TINYINT(1) NOT NULL DEFAULT 1,
    date_joined DATETIME(6) NOT NULL
);

-- 2. Create Parcels Table
CREATE TABLE IF NOT EXISTS tracker_parcel (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tracking_id VARCHAR(50) NOT NULL UNIQUE,
    sender_name VARCHAR(255) NOT NULL,
    receiver_name VARCHAR(255) NOT NULL,
    sender_address TEXT NOT NULL,
    receiver_address TEXT NOT NULL,
    weight DECIMAL(10, 2) NOT NULL,
    status VARCHAR(20) NOT NULL, -- 'Booked', 'Dispatched', 'In Transit', 'Delivered'
    booking_date DATETIME(6) NOT NULL,
    user_id INT NOT NULL,
    FOREIGN KEY (user_id) REFERENCES tracker_customuser(id) ON DELETE CASCADE
);

-- 3. Create Tracking History Table
CREATE TABLE IF NOT EXISTS tracker_trackinghistory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    parcel_id INT NOT NULL,
    status VARCHAR(20) NOT NULL, -- 'Booked', 'Dispatched', 'In Transit', 'Delivered'
    location VARCHAR(255) NOT NULL,
    updated_at DATETIME(6) NOT NULL,
    FOREIGN KEY (parcel_id) REFERENCES tracker_parcel(id) ON DELETE CASCADE
);

-- ==========================================
-- SAMPLE DML OPERATIONS (INSERT, SELECT, UPDATE, DELETE)
-- ==========================================

-- INSERT: Creating sample users (Passwords are hashed in Django, shown raw here for demonstration)
INSERT INTO tracker_customuser (username, name, email, password, phone, role, is_superuser, is_staff, is_active, date_joined)
VALUES 
('admin_user', 'System Admin', 'admin@courier.com', 'pbkdf2_sha256$600000$hashedefghijk$', '1234567890', 'admin', 1, 1, 1, NOW()),
('john_customer', 'John Doe', 'john@gmail.com', 'pbkdf2_sha256$600000$hashedabcdefg$', '9876543210', 'customer', 0, 0, 1, NOW());

-- INSERT: Booking a new parcel (Status begins as 'Booked')
INSERT INTO tracker_parcel (tracking_id, sender_name, receiver_name, sender_address, receiver_address, weight, status, booking_date, user_id)
VALUES 
('TRK4829107', 'John Doe', 'Jane Smith', '123 Main St, New York, NY', '456 Oak Rd, Los Angeles, CA', 2.50, 'Booked', NOW(), 2);

-- INSERT: Recording initial tracking history for the booked parcel
INSERT INTO tracker_trackinghistory (parcel_id, status, location, updated_at)
VALUES 
(1, 'Booked', 'New York Warehouse', NOW());

-- SELECT: Customer viewing their own parcels
SELECT * FROM tracker_parcel 
WHERE user_id = 2 
ORDER BY booking_date DESC;

-- SELECT: Admin viewing all parcels in the system
SELECT p.*, u.name AS customer_name 
FROM tracker_parcel p
JOIN tracker_customuser u ON p.user_id = u.id
ORDER BY p.booking_date DESC;

-- SELECT: Tracking a parcel by its tracking ID and retrieving history
SELECT p.tracking_id, p.sender_name, p.receiver_name, p.status, 
       h.status AS history_status, h.location, h.updated_at
FROM tracker_parcel p
LEFT JOIN tracker_trackinghistory h ON p.id = h.parcel_id
WHERE p.tracking_id = 'TRK4829107'
ORDER BY h.updated_at DESC;

-- UPDATE: Admin updates parcel status to 'Dispatched'
UPDATE tracker_parcel 
SET status = 'Dispatched' 
WHERE tracking_id = 'TRK4829107';

-- INSERT: Add dispatch entry in tracking history
INSERT INTO tracker_trackinghistory (parcel_id, status, location, updated_at)
VALUES 
(1, 'Dispatched', 'New York Sorting Facility', NOW());

-- UPDATE: Admin updates parcel status to 'In Transit'
UPDATE tracker_parcel 
SET status = 'In Transit' 
WHERE tracking_id = 'TRK4829107';

-- INSERT: Add transit entry in tracking history
INSERT INTO tracker_trackinghistory (parcel_id, status, location, updated_at)
VALUES 
(1, 'In Transit', 'Transit Hub, Chicago IL', NOW());

-- DELETE: Admin deletes a parcel (foreign keys handle history cleanup via ON DELETE CASCADE)
DELETE FROM tracker_parcel 
WHERE tracking_id = 'TRK4829107';
