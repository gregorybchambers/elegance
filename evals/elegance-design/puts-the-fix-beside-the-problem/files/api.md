# Greenhouse controller

Served from the same address as the page.

`GET /state` returns everything (see state.json). Times are ISO 8601 with offset.

- `devices[]`: `id`, `name`, `kind`, `state`, `last_seen`, `rssi`, `firmware`. The controller keeps the last state it heard. A device that is working reports every 5 minutes.
- `readings[]`: `id`, `name`, `value`, `unit`, `last_seen`, and `low`/`high`, the range I set.
- `schedules[]`: `id`, `name`, `at`, `enabled`, `last_run` with `at`, `result` (`done`, `skipped`, `failed`) and `reason`.
- `hold`: when set, schedules are paused until `hold.until`.

`POST /devices/<id>` with `{"state": "open"}` (or `closed`, `on`, `off`). Answers 202 when the command is queued. The device reports its new state within about 20 seconds, or never if it is out of range.

`POST /hold` with `{"hours": 4}`, or `{"hours": 0}` to end it.

`POST /tank/drain` empties the 200-liter nutrient tank through the floor drain. Takes 6 minutes and can't be stopped.

`POST /schedules/<id>` with `{"enabled": false}`.
