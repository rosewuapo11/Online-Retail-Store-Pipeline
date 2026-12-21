select
	invoice_id,
	quantity,
	invoice_date,
	cust_id,
	loaded_at
from {{ref('silver')}}