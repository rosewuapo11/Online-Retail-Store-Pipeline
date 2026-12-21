select
	invoice_id,
	quantity,
	invoice_date,
	cust_id,
	loaded_at
from {{ref('trans_fact_table')}}
where quantity <= '0'