# Data Dictionary (Initial)

## Server-Side Request Metadata
- `timestamp`: UTC ISO time of request.
- `path`: URL path requested.
- `method`: HTTP method.
- `ip`: Client IP address (local during experiments).
- `user_agent`: Browser user agent string.
- `accept_language`: Preferred languages sent by the browser.
- `referrer`: Previous page URL (if provided).
- `cookies`: Cookies sent by the browser.

## Client-Side Signals (Consented Only)
- `timezone`: Browser-resolved time zone.
- `language`, `languages`: Primary and fallback locales.
- `platform`: Reported platform string.
- `userAgent`: Full user agent string.
- `screen`: Physical screen dimensions and color depth.
- `viewport`: Browser window size.
- `hardware`: Device memory and CPU core hints.
- `geolocation`: Latitude/longitude and accuracy (permission required).

## Consent Controls
- Consent is required before any client-side probes are recorded.
- Consent cookie: `consent=1`.
