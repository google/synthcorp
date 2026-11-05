# Reservation & Room Booking System Data Dictionary

## 1. Terminology

| Term | Definition |
| --- | --- |
| Venue | Physical room or space defined in `rsv_venues` (2 total rows). |
| Event Type | Classification defined in `rsv_event_types` (4 total rows). |
| Booking | Reserved room schedule entry logged in `rsv_bookings` (0 rows). |
| Availability Block | Blackout or maintenance period in `rsv_availability_blocks` (0 rows). |
| Waitlist | Queue entry in `rsv_waitlist` for oversubscribed slots (0 rows). |

## 2. Bespoke Metric Formulas & Thresholds

- **Room capacity ratio** = `guest_count` (from `rsv_bookings`) ÷ `capacity` (from `rsv_venues`); cannot exceed 1.0 without administrative override.
- **Payment capture rate** = SUM(`amount_paid`) ÷ SUM(`total_price`) across associated `rsv_booking_payments` and `rsv_bookings` rows.
- **Cancellation fee realization** = SUM(`fee_amount`) ÷ SUM(`refund_amount` + `fee_amount`) from `rsv_cancellations`.
- **Waitlist conversion rate** = COUNT(`converted_booking_id`) ÷ COUNT(`waitlist_id`) from `rsv_waitlist`.

## 3. Status Code Encodings

| Stored value | Meaning | Counts toward capacity |
| --- | --- | --- |
| `CONFIRMED` | Active booking with captured payment in `rsv_booking_payments` | Yes |
| `PENDING` | Temporary reservation hold awaiting payment capture | Yes |
| `BLOCKED` | Slot held by `rsv_availability_blocks` for non-booking maintenance | Yes |
| `CANCELLED` | Booking terminated and logged in `rsv_cancellations` | No |
| `WAITING` | Inactive queue state logged in `rsv_waitlist` | No |

## 4. Reporting Caveats

- As of simulation timestamp 2026-08-01 07:00:00, all transactional booking tables (`rsv_bookings`, `rsv_booking_guests`, `rsv_booking_payments`, `rsv_availability_blocks`, `rsv_cancellations`, `rsv_waitlist`) contain 0 rows.
- Active system configuration is strictly restricted to 2 venues in `rsv_venues` and 4 event types in `rsv_event_types`.
- Booking payments in `rsv_booking_payments` do not write to POS receipts (`receipts`: 11 rows); revenue queries must aggregate both sources independently.
- Cancellations do not delete rows from `rsv_bookings`; check for corresponding entries in `rsv_cancellations` when computing active booked time.