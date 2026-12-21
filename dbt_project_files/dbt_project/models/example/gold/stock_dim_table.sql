select
	distinct stock_id,
  description,
  price
from {{ref('silver')}}