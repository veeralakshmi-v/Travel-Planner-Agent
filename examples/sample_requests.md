### Example curl
Request:
curl -X POST "http://localhost:8000/api/plan" \
  -H "Content-Type: application/json" \
  -d '{
    "destination":"Bangalore",
    "days":3,
    "budget":10000,
    "preferences":{"origin":"Chennai"}
  }'

Response: JSON itinerary with day-by-day activities (see schemas/models.py for structure)
