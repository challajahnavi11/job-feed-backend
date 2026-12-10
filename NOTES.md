# Implementation Notes

- Fixed case-insensitive city alias normalization.
- Fixed experience parsing to select the minimum accepted years.
- Improved duplicate detection using normalized company, title, city and URL.
- Removed UTM tracking parameters when comparing job URLs.
- Added city and role search filters with fresher-only filtering by default.
- Sorted search results by posting date, newest first.
- Built a Flask GET /jobs API endpoint.
- Kept the supplied JSON dataset and did not add a database.
- Chose the backend track; the frontend was not implemented.
- Verified all 3 provided tests and tested the API locally.