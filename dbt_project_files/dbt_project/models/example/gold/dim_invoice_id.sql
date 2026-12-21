select
	distinct invoice_id,
	DATE(invoice_date) as invoice_date,
	cust_id,
from {{ref('silver')}}
GROUP BY invoice_id, invoice_date, cust_id