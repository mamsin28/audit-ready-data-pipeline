SELECT p.*
FROM payments p
LEFT JOIN approvals a 
ON p.request_id = a.request_id
AND a.approval_status = 'Approved'
WHERE a.request_id IS NULL;