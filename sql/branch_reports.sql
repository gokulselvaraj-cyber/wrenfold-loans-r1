CREATE VIEW branch_member_counts AS
SELECT b.branch_code, COUNT(c.id) AS members
FROM ${database}.customers c
JOIN ${database}.branches b ON b.branch_code = c.branch_code
GROUP BY b.branch_code;
