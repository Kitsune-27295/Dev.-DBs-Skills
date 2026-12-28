# Functions for formulas and filters

Read when writing a formula and you need a function's signature. Called as `fn(args)` (global) or `value.fn(args)` (on a value of that type). Dates use Moment-style format patterns.

## Contents
- [Global](#global)
- [Any value](#any-value)
- [Date](#date)
- [String](#string)
- [Number](#number)
- [List](#list)
- [File](#file)
- [Link, object, regular expression](#link-object-regular-expression)

## Global

| Function | Signature | Result |
|---|---|---|
| `date` | `date(string)` | Parses `YYYY-MM-DD` or `YYYY-MM-DD HH:mm:ss` into a date |
| `duration` | `duration(string)` | Parses a duration such as `"1d"` |
| `now` | `now()` | Current date and time |
| `today` | `today()` | Current date, time 00:00:00 |
| `if` | `if(condition, whenTrue, whenFalse?)` | Conditional; the third argument is optional |
| `min`, `max` | `min(n1, n2, ...)` | Smallest or largest number |
| `number` | `number(any)` | Converts to a number |
| `link` | `link(path, display?)` | Builds a link |
| `list` | `list(x)` | Wraps `x` in a list unless it already is one |
| `file` | `file(path)` | A file object |
| `image` | `image(path)` | An image to render |
| `icon` | `icon(name)` | A Lucide icon by name |
| `html` | `html(string)` | Renders the string as HTML |
| `escapeHTML` | `escapeHTML(string)` | Escapes HTML characters |

## Any value

`any.isTruthy()`, `any.isType(type)`, `any.toString()`.

## Date

Fields: `year`, `month`, `day`, `hour`, `minute`, `second`, `millisecond`.

| Function | Result |
|---|---|
| `date.date()` | Same date without the time |
| `date.format(pattern)` | String, for example `file.ctime.format("YYYY-MM-DD")` |
| `date.time()` | Time of day as a string |
| `date.relative()` | Human wording such as "3 days ago" |
| `date.isEmpty()` | Always false for a date |

### Date arithmetic and Duration

Add or subtract a duration string: `now() + "1 day"`, `today() + "7d"`, `date - "2h"`, `date + "1M"`, `now() + (duration("1d") * 2)`. Units: `y`/`year`/`years`, `M`/`month`/`months`, `w`/`week`/`weeks`, `d`/`day`/`days`, `h`/`hour`/`hours`, `m`/`minute`/`minutes`, `s`/`second`/`seconds`. Note `M` is month and `m` is minute.

Subtracting two dates gives a Duration with fields `days`, `hours`, `minutes`, `seconds`, `milliseconds`, each a number. Read a field, then apply number functions:

```yaml
'(date(due) - today()).days'             # whole or fractional days
'(now() - file.ctime).hours.round(0)'    # rounded hours
# wrong: '(now() - file.ctime).round(0)' and '((a - b) / 86400000).round(0)'
```

## String

Field: `length`.

| Function | Result |
|---|---|
| `contains(v)`, `containsAll(...)`, `containsAny(...)` | Boolean substring tests |
| `startsWith(q)`, `endsWith(q)` | Boolean |
| `isEmpty()` | True when empty or missing |
| `lower()`, `title()`, `trim()` | String transforms |
| `replace(pattern, replacement)` | Replaces the pattern |
| `repeat(n)`, `reverse()` | String |
| `slice(start, end?)` | Substring |
| `split(separator, n?)` | List |

## Number

| Function | Result |
|---|---|
| `abs()`, `ceil()`, `floor()` | Number |
| `round(digits?)` | Number rounded to the digits |
| `toFixed(precision)` | String in fixed-point form |
| `isEmpty()` | True when missing |

## List

Field: `length`. Inside `filter`, `map` and `reduce` the expression sees `value` and `index`; `reduce` also sees `acc`.

| Function | Result |
|---|---|
| `contains(v)`, `containsAll(...)`, `containsAny(...)` | Boolean |
| `filter(expr)`, `map(expr)` | List |
| `reduce(expr, initial)` | Single value |
| `flat()`, `reverse()`, `sort()`, `unique()` | List (`sort` is ascending) |
| `join(separator)` | String |
| `slice(start, end?)` | Sublist |
| `isEmpty()` | True when it has no elements |

## File

| Function | Result |
|---|---|
| `file.asLink(display?)` | Link to the file |
| `file.hasLink(otherFile)` | Boolean |
| `file.hasTag(...tags)` | True if the file has any of the tags |
| `file.hasProperty(name)` | Boolean |
| `file.inFolder(folder)` | True in that folder or a subfolder |

## Link, object, regular expression

| Function | Result |
|---|---|
| `link.asFile()` | The file object |
| `link.linksTo(file)` | Boolean |
| `object.isEmpty()`, `object.keys()`, `object.values()` | Boolean, list, list |
| `regexp.matches(string)` | Boolean; a regex literal is written `/^\d{4}$/` |
