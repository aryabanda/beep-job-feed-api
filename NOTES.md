# Implementation Notes
- City alias lookup was case-sensitive; normalized inputs before lookup.
- Experience parsing returned the last number instead of the minimum; corrected numeric comparison.
- Duplicate detection was case-sensitive; normalized company, title and city keys.
- Preserved the existing duplicate definition without unnecessary URL parsing.
- Implemented search with optional city, role and fresher eligibility filters, sorted newest first.
- Built a Flask REST API with query parameter validation.
- Kept the original tests unchanged and added 22 search and API tests.
- Avoided unnecessary database integration and separate filtering logic.
- All 25 local tests passed, the API was deployed on Render, and the live search endpoint was verified.
