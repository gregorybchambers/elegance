# Examples for elegance-design

One before and after for each principle in SKILL.md.

## Earn every part

Before:

```
Air 31.4 °C    Humidity 48%    Tank 142 L
Signal -61 dBm    Firmware 2.1.4    Uptime 12 d
```

After:

```
Air 31.4 °C, above your 29    Humidity 48%, below your 55
```

## Measure what answers a question

Before:

```
Bills
Wed, Mar 11
```

After:

```
Water is 2 days late.
The rest is set to pay itself.
```

## Make modules deep

Before:

```
Balance $461.20
- Water $88.12
- Electric (estimate) $131.00
- Dentist $310.00
= -$67.92
```

After:

```
About $68 short before payday
> How this adds up
```

## Keep concerns apart

Before:

```
[6/26] Bell Tower (red?): which one? 1
[7/26] Winter Lace Kale: matched
[8/26] Long Meadow: which one? _
```

After:

```
Looking up 26 of 26
Linked 20. 6 need you.

1 of 6  Bell Tower (red?)
```

## Make illegal states unrepresentable

Before:

```
Electric   pays itself Mar 14   [Mark as paid]
Water      2 days late          [Mark as paid]
```

After:

```
Water      2 days late          [Mark as paid]
Electric   pays itself Mar 14
```

## Keep one source of truth

Before:

```
Needs a look: humidity is low, misting was skipped
...
Humidity 48%, low
...
Morning misting: skipped
```

After:

```
Too dry: 48% humidity. Misting was skipped.
...
Fine: soil, tank
```

## Keep behavior local

Before:

```
Misting was skipped: schedules are paused
(two screens down)
Pause   until 10:00   [Resume]
```

After:

```
Misting was skipped: schedules are paused until 10:00
[Start misting]  [Resume schedules]
```

## Let names do the documenting

Before:

```
Close vents: failed (vent-n no answer)   [Toggle]
```

After:

```
The north vent didn't answer, so it is still open.   [Try closing it again]
```

## Grow from evidence

Before:

```
All · Late · Soon · Paid   (8 bills, one person)
```

After:

```
Water   2 days late
7 others are paid or pay themselves
```

## Prefer plain to clever

Before:

```
+------------------+  +------------------+
| Electric  $131   |  | Phone  $74.50    |
| [chip: autopay]  |  | [chip: autopay]  |
+------------------+  +------------------+
```

After:

```
Mar 14   Electric   about $131
Mar 16   Phone      $74.50
```
