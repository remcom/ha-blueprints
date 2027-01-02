# Home Assistant blueprints

[![Validate](https://github.com/remcom/ha-blueprints/actions/workflows/validate.yml/badge.svg)](https://github.com/remcom/ha-blueprints/actions/workflows/validate.yml)

My personal [Home Assistant](https://www.home-assistant.io) blueprints for automations and scripts.

> [!NOTE]
> I made these blueprints for my own setup. They are here so I can track changes, and because they might help
> somebody else. They are only tested with my devices and can change whenever my setup does, so read a blueprint
> before you use or update it, and expect to adapt it to your own home.

"Min. version" is the oldest Home Assistant version the blueprint works on. "Language" is the language of the blueprint's
own texts in Home Assistant.

| Blueprint | What it does | Type | Min. version | Language | Import |
|-----------|--------------|------|--------------|----------|--------|
| [Room Motion Adaptive Lighting](blueprints/automation/room_motion_adaptive_lighting.yaml) | Motion lighting for up to 10 lights that follows a brightness and color temperature sensor | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Froom_motion_adaptive_lighting.yaml) |
| [Room Dimmer Control](blueprints/automation/room_dimmer_zha_hue.yaml) | Philips Hue dimmer on ZHA as the wall switch for the room lighting above | Automation | 2026.12 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Froom_dimmer_zha_hue.yaml) |
| [Garden Lights Auto Control](blueprints/automation/backyard-lights.yaml) | Garden light on lux level, with motion, sleep mode and curtain | Automation | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fbackyard-lights.yaml) |
| [Seasonal Lights](blueprints/automation/seasonal_lights.yaml) | Christmas lights between two dates, every year, on darkness, time, sleep mode and presence | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fseasonal_lights.yaml) |
| [Presence Simulation](blueprints/automation/presence_simulation.yaml) | Makes the house look lived in on dark evenings while nobody is home | Automation | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fpresence_simulation.yaml) |
| [Cover Schedule and Sun Shading](blueprints/automation/cover_schedule_shading.yaml) | Open and close a cover on light and time, with sun shading, sleep mode and window contact | Automation | 2025.4 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fcover_schedule_shading.yaml) |
| [Door Light](blueprints/automation/door_light.yaml) | Closet, pantry or shed light that follows the door, with a maximum time, dim warning, motion and night brightness | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fdoor_light.yaml) |
| [Appliance Finished](blueprints/automation/appliance_finished.yaml) | Tells you when a washing machine or dishwasher is finished, and waits until you can hear it | Automation | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fappliance_finished.yaml) |
| [Appliance Cheapest Start](blueprints/automation/appliance_cheapest_start.yaml) | Starts a dishwasher or washing machine at the cheapest moment, with finish time, quiet hours, solar power and a check that it started | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fappliance_cheapest_start.yaml) |
| [Boolean Sensor to Switch Control](blueprints/automation/motion_switch_control.yaml) | Let a switch or light follow a sensor, with delays | Automation | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmotion_switch_control.yaml) |
| [Switch Off When Unused](blueprints/automation/switch_off_unused.yaml) | Turns off a device after low power, no motion or a maximum time | Automation | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fswitch_off_unused.yaml) |
| [Robot Vacuum Schedule](blueprints/automation/vacuum_schedule.yaml) | Robot vacuum on fixed days or at bedtime, with later days, mopping days and waiting for an empty room | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fvacuum_schedule.yaml) |
| [Ring Keypad for Alarmo](blueprints/automation/ring_keypad_alarmo.yaml) | Ring Alarm Keypad v2 (Z-Wave JS) as a keypad for Alarmo | Automation | 2026.11 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fring_keypad_alarmo.yaml) |
| [Slimme sproeizone](blueprints/automation/gardenv3.yaml) | Irrigation zone (Sonoff SWV valve on ZHA) that adapts to temperature, rain and frost | Automation | 2026.11 | Dutch | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fgardenv3.yaml) |
| [Robotgrasmaaier](blueprints/automation/mower.yaml) | Robot mower schedule with rain detection and drying time | Automation | 2026.11 | Dutch | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Fmower.yaml) |
| [Door Lock Control Script](blueprints/script/lock.yaml) | Lock or unlock a door and check that it really happened | Script | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fscript%2Flock.yaml) |
| [Cool Color Scheme Lighting Script](blueprints/script/colors.yaml) | Random colors from one of 33 color schemes on up to 10 lights | Script | 2024.10 | English | [![Import blueprint](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fremcom%2Fha-blueprints%2Fblob%2Fmain%2Fblueprints%2Fscript%2Fcolors.yaml) |

## Installation

Click the import button of a blueprint. Or go to **Settings → Automations & scenes → Blueprints → Import
blueprint** and paste the GitHub URL of the file. Then create an automation or script from it.

To update, choose **Re-import blueprint** in the menu of the blueprint. Your automations keep their settings.

## Blueprints

### Room Motion Adaptive Lighting

Switches the lights of a room on motion and keeps them at the wanted brightness and color temperature. Each light
has its own maximum, its own brightness for sleep mode, and can stay on while it is dark. When the motion sensor drops
out, the lights stay as they are. Lights only go off because of daylight when it lasts, 10 minutes by default.

You need:

- a motion sensor;
- a sensor with the wanted light level in **percent** (not lux), where 0 means daylight;
- a sensor with the wanted color temperature in Kelvin;
- two `input_boolean` helpers: automation enabled and sleep mode;
- an `input_select` with the options `auto`, `manual` and `off`, and optionally `disabled` to stop the room
  completely;
- an `input_number` from 0 to 100 for the brightness in manual mode.

### Room Dimmer Control

Goes with Room Motion Adaptive Lighting and uses the same `input_select` and `input_number`. It supports the Philips
Hue dimmers RWL021 and RWL022 on ZHA, and only changes those helpers, never the lights.

Pick the dimmer itself and its Dim up, Dim down and Off button entities. On the RWL022 the Off button is called "Hue
button".

| Button | Short press | Hold |
|--------|-------------|------|
| On | Auto when there is motion, otherwise (or when auto keeps the light off) manual at the "on" level | Manual at the bright level |
| Up / Down | Manual, one step brighter or dimmer | Dim smoothly until released |
| Off | Off | Off, plus your own extra actions |

A double press on On runs your own actions, such as a scene, or returns a disabled room to auto. The room returns to
auto when there has been no motion for a while (15 minutes by default).

### Garden Lights Auto Control

Turns a dimmable light on below one lux level and off above another. In sleep mode, or when a curtain is closed in
the dark, the light only comes on with motion. When the lux sensor fails, the position of the sun is used.

You need a light, a lux sensor, a motion sensor and an `input_boolean` for sleep mode. A cover and an
`input_boolean` for manual override are optional.

### Seasonal Lights

Switches Christmas lights and other seasonal lights between two dates, every year again. The lights are on while it is
dark in the morning and evening, or the whole day, and can follow sleep mode and presence. On New Year's Eve, or other
dates you choose, they stay on longer. Extra actions can start a scene or an effect.

You need a switch or light. A darkness sensor is optional; without one the sun is used.

### Presence Simulation

Lights living areas in turn on dark evenings while nobody is home, with short visits to other rooms and a fixed route at
bedtime. All times and the brightness vary. It stops at once when somebody comes home.

You need a person or presence sensor and some lights. Add the `input_select` helpers of Room Motion Adaptive Lighting
under "Rooms to Pause" when the same rooms use that blueprint. They are set to `disabled` during the simulation and back
to `auto` after it. A room in that list that you had disabled yourself also returns to `auto`.

### Cover Schedule and Sun Shading

Opens a cover when it gets light and closes it when it gets dark, between an earliest and a latest time. The cover
closes in sleep mode. Optional: shading on warm sunny days, a window contact that keeps the cover up, a force close
switch, and catching up after a restart.

You need a cover that reports its position, a lux sensor, an `input_boolean` for sleep mode and an `input_text`
helper for each cover. Shading also needs a weather entity with a daily forecast.

A small rewrite of
[Cover Control Automation](https://github.com/hvorragend/ha-blueprints/blob/main/blueprints/automation/cover_control_automation.yaml)
by hvorragend, with only the parts I use. It can take over the status helper of the original. Use the original if you
need tilt, awnings, calendars or manual override handling.

### Door Light

Turns the light of a closet, pantry or shed on when the door opens and off when it closes. When the door stays open,
the light dims as a warning and then goes off. A door sensor that drops out for a moment does not switch the light.

You need a door sensor and a light; the warning and the brightness settings need a dimmable light. A motion sensor,
which keeps the light on while there is motion, and a night mode helper are optional.

Written from scratch as a small replacement for
[Closet, Pantry, and Cupboard Lighting](https://gist.github.com/Blackshome/5aac0fe94d23a71154aee5ba8d1375bc) by
Blackshome. Use the original if you need colors, switches, separate night lights or a time or sun schedule.

### Appliance Finished

Runs your actions when a washing machine, dishwasher or dryer is finished, based on the power it uses. The message can
wait until sleep mode is off, somebody is home and there is motion in a room where you can hear it. When the appliance
starts again in the meantime, you only get the message for the new run. A restart of Home Assistant drops a waiting
message.

You need a sensor with the power of the appliance, for example from a smart plug. Sleep mode, presence, room sensors
and a phone notification are optional.

Written from scratch as a small replacement for
[Appliance Notifications & Actions](https://gist.github.com/Blackshome/42586b567d243d432887cadf54e18906) by
Blackshome. Use the original if you need a live countdown, energy costs, service reminders or a watchdog.

### Appliance Cheapest Start

Load the appliance, turn on the ready switch, and it starts when the whole program costs the least. The plan is worked
out again every 5 minutes, so it follows new prices. Optional:

- a finish time, a maximum wait and quiet hours;
- a [Solcast](https://github.com/BJReplay/ha-solcast-solar) forecast, which makes hours with expected solar power cheaper;
- an immediate start on solar surplus or a full home battery;
- a power sensor, to check that the appliance really started.

You need an `input_boolean`, something that starts the appliance, and a sensor with a list of prices in its attributes.
Each row needs a start time and a price. Common names, such as `start` and `value` or `start_time` and `price_per_kwh`,
are recognized. Integrations that only offer prices through an action, such as the built-in Nord Pool and EnergyZero,
need a template sensor in between. Without usable prices the appliance starts at the last possible moment.

### Boolean Sensor to Switch Control

Turns a switch, light or `input_boolean` on, off or over when a sensor turns on or off. Each direction has its own
action and delay, and there are separate conditions for turning on and turning off. After a restart of Home Assistant the switch is matched to the sensor.

### Switch Off When Unused

Turns off a desk, charger, compressor or light when its power stays low and there is no motion, or after a maximum time.
It can warn you first, and stays away while an entity you choose is on.

You need a switch or light, and at least a power sensor, a motion sensor or a maximum time.

### Robot Vacuum Schedule

Starts a robot vacuum at a fixed time, at a later time on days you choose, or when something turns on, such as sleep mode
at bedtime. It waits until the room is empty and skips the run when that takes too long. On mopping days it chooses
another cleaning mode. You can get a message when the vacuum does not start or has an error.

You need a `vacuum` entity. Create one automation for each vacuum.

### Ring Keypad for Alarmo

Connects a Ring Alarm Keypad v2 to [Alarmo](https://github.com/nielsfaber/alarmo). You arm and disarm with a code,
and the keypad shows and announces the state of the alarm. It asks for confirmation when a sensor is still open.
Optional: alerts for wrong codes, battery, mains power and an offline keypad, and actions for the police, fire and
medical buttons.

You need the Z-Wave JS and Alarmo integrations, and a `counter` helper if you want the wrong code alert. Traces are
switched off, because a trace would contain the code you entered.

Based on [keypad_blueprint.yaml](https://github.com/ImSorryButWho/HomeAssistantNotes/blob/main/keypad_blueprint.yaml)
by ImSorryButWho.

### Slimme sproeizone

Opens a Sonoff SWV water valve on ZHA at one or two fixed times a day. The valve gets the duration along with the
open command, counts down by itself and closes by itself, also when Home Assistant or the Zigbee network fails in the
meantime. Watering takes longer when a hot day is forecast, and is skipped in frost or rain. Optional: actions when the
valve does not open or close in time. Create one automation for each zone.

You need the ZHA integration and the switch of the valve. All sensors are optional. Other valves may count the time in
tenths of a second instead of seconds, so test those with a short duration first.

### Robotgrasmaaier

Starts a robot mower on fixed days. When it rains, it waits until the grass has had time to dry and then tries again
until the end of the time window. When it rains during mowing, also when the mower starts or resumes in the rain, it goes
back to the dock and tries again later. It mows at most once a day and has a maximum per week. You can get a message
when it is finished, has an error or is stuck.

You need:

- a `lawn_mower` entity;
- a rain sensor (`binary_sensor`) and a sensor with the rainfall in mm;
- an `input_number` from 0 to 7 with step 1, to count the runs of this week;
- an `input_boolean` to skip today;
- optionally a sensor with the mowing progress in percent, so that going back to charge does not count as finished.

### Door Lock Control Script

Locks or unlocks a door and waits until the lock confirms it. It refuses to lock while the door is open or the door
sensor does not work; unlocking is always possible. You get a notification in Home Assistant when something goes
wrong.

### Cool Color Scheme Lighting Script

Gives each light a random color from the scheme you choose. Pass the scheme when you call the script:

```yaml
action: script.your_color_script
data:
  scheme: ocean_depths
```

The script editor lists all schemes. Optional: pause Room Motion Adaptive Lighting so that it does not take the lights
back, move the colors around, and stop after a while. The script keeps running with one of the last two, so start it
with `script.turn_on` if other steps must not wait for it.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Report a problem in the
[issues](https://github.com/remcom/ha-blueprints/issues).

## License

[MIT](LICENSE), except for the parts of `ring_keypad_alarmo.yaml` that come from
[ImSorryButWho/HomeAssistantNotes](https://github.com/ImSorryButWho/HomeAssistantNotes), which has no license.
`cover_schedule_shading.yaml` is derived from
[hvorragend/ha-blueprints](https://github.com/hvorragend/ha-blueprints), which asks for attribution and a link to the
original.
