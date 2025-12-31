# Signal Catalog (Reference)

This catalog lists browser-accessible signals you can add to `collectSignals` on the consented page.
For each item, note whether it is available by default, requires HTTPS, or needs a permission prompt.

## Client-Side (No Explicit Permission Prompt)
- `navigator.userAgent` — user agent string. (MDN: Navigator.userAgent)
- `navigator.platform` — platform identifier. (MDN: Navigator.platform)
- `navigator.language` / `navigator.languages` — locale preferences. (MDN: Navigator.languages)
- `navigator.hardwareConcurrency` — logical CPU cores. (MDN: Navigator.hardwareConcurrency)
- `navigator.deviceMemory` — approximate RAM (HTTPS only). (MDN: Navigator.deviceMemory)
- `screen.width`, `screen.height`, `screen.colorDepth`, `screen.pixelDepth` — screen info. (MDN: Screen)
- `window.innerWidth`, `window.innerHeight` — viewport size. (MDN: Window.innerHeight/innerWidth)
- `window.devicePixelRatio` — CSS-to-physical pixel ratio. (MDN: Window.devicePixelRatio)

## Client Hints (Server Opt-In + HTTPS)
- `Accept-CH` response header enables hints such as:
  - UA hints: `Sec-CH-UA`, `Sec-CH-UA-Platform`, `Sec-CH-UA-Mobile`, etc.
  - Device hints: `Device-Memory`, `Width`, `Viewport-Width`
  - Network hints: `Downlink`, `ECT`, `RTT`, `Save-Data`
- JS access via `navigator.userAgentData` and `getHighEntropyValues()`.
- References: MDN HTTP Client Hints, MDN User-Agent Client Hints API, Chrome Dev “User-Agent Client Hints”.

## Network Information (Limited Support)
- `navigator.connection` — network hints like downlink/RTT/effectiveType/saveData.
- Some browsers gate this behind privacy settings; treat as best-effort only.

## Permission-Gated (Prompt Required)
- Geolocation (`navigator.geolocation.getCurrentPosition`).
- Camera/Microphone (MediaDevices getUserMedia).
- Notifications (Notifications API).
- Clipboard read/write (Clipboard API).
- Sensors (accelerometer/gyroscope/etc.).
- Bluetooth/MIDI/USB/Serial (respective APIs).
- References: MDN Permissions API, MDN Geolocation API.

## Fingerprinting-Sensitive (Often Restricted)
- WebGL renderer/vendor via `WEBGL_debug_renderer_info`.
- Canvas/audio fingerprinting techniques (implementation varies by browser).
- Reference: MDN WEBGL_debug_renderer_info.

## Server-Side (Always on Request)
- IP address, request headers (User-Agent, Accept-Language, Referrer), cookies.
- Consider Client Hints and User-Agent reduction for modern UA data.

## Notes
- Support varies by browser. Check MDN compatibility tables before relying on any signal.
- Prefer progressive enhancement: treat all signals as “hints,” not guarantees.
