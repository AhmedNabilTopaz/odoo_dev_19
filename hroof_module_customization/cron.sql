-- HROOF Work Receipt Number backfill for existing Purchase Orders
-- Run this SQL once after upgrading the module so ir.sequence exists.
--
-- Numbers are assigned in the current year as WR/YYYY/00001 onward,
-- ordered by date_order then id. Numbering continues after the highest
-- number already used in any year, so running this several times (or after
-- a few new POs were created) never produces duplicates.

BEGIN;

WITH params AS (
    SELECT
        EXTRACT(YEAR FROM CURRENT_DATE)::int AS yr,
        COALESCE((
            SELECT MAX(split_part(work_receipt_number, '/', 3)::int)
            FROM purchase_order
            WHERE work_receipt_number ~ '^WR/[0-9]{4}/[0-9]+$'
        ), 0) AS last_number
),
numbered AS (
    SELECT
        po.id,
        p.yr,
        p.last_number + ROW_NUMBER() OVER (
            ORDER BY po.date_order NULLS LAST, po.id
        ) AS rn
    FROM purchase_order po
    CROSS JOIN params p
    WHERE po.work_receipt_number IS NULL OR po.work_receipt_number = ''
)
UPDATE purchase_order po
SET
    work_receipt_number = 'WR/' || n.yr || '/' || LPAD(n.rn::text, 5, '0'),
    work_receipt_date = COALESCE(po.work_receipt_date, CURRENT_DATE)
FROM numbered n
WHERE po.id = n.id;

UPDATE ir_sequence
SET number_next = (
    SELECT COALESCE(MAX(split_part(work_receipt_number, '/', 3)::int), 0) + 1
    FROM purchase_order
    WHERE work_receipt_number ~ '^WR/[0-9]{4}/[0-9]+$'
)
WHERE code = 'hroof.work.receipt';

COMMIT;
