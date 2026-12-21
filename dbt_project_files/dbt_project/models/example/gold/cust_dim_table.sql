select
	distinct cust_id,
  country,
from {{ref('silver')}}