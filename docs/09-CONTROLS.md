# Controls

## Required input layers

1. Keyboard defaults for every essential flight action
2. Mouse click and wheel for cockpit switches
3. Generic joystick axes: pitch, roll, yaw, throttle, wheel brakes if present
4. HOTAS profile with modifiers documented in the manual
5. Dedicated Turtle Beach VelocityOne Flight Deck profile

## Essential commands

Flight:

- pitch, roll, rudder
- left and right throttle, including afterburner detent
- trim
- gear, flaps, speedbrake, hook, launch bar
- wheel brakes, nosewheel steering
- canopy

Combat:

- trigger, weapon release
- weapon select
- undesignate
- sensor control / TDC slew
- cage/uncage
- countermeasures
- radar elevation or equivalent

Displays:

- DDI page selects if they are bound rather than only clicked
- HUD brightness

## VelocityOne Flight Deck

Turtle Beach lists DCS World as compatible on Windows 10/11. Mapping is required. The stick and throttle enumerate as separate USB devices.

Phase 15 must:

1. Read the current product guide button map: https://support.turtlebeach.com/s/article/VelocityOne-Flightdeck-Product-Guide?language=en_US
2. Create `Input/FA-18E/joystick/VelocityOne Flight Deck - FA-18E.lua` or the equivalent DCS profile files for both devices
3. Bind:
   - stick X/Y to roll/pitch
   - stick twist or rudder device to yaw
   - dual throttles to left and right engines
   - trigger to gun/release as appropriate
   - hats to trim and TDC
   - gear lever to gear if the hardware lever can rest between detents during binding
4. Put unused buttons in a documented "available" list rather than binding them to random functions
5. Ship a one-page PDF diagram in `Doc/`

The Flight Touch Display can send keyboard or button events through the Flight Hangar app. Provide an optional FTD page recommendation, but do not require the app for basic flight.

## VR and head tracking

Default views must work with TrackIR / OpenTrack and with VR. Do not require a click to look around.
