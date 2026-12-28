---
title: "The Sky's Clock"
date: 2027-08-20
description: "Every star has an address, and half of it is a time. How right ascension and sidereal time work, and why telling time by the sky was the key to finding your way across an ocean."
byline: "Every star's address is half time, and so is yours"
authors: ["bob-donahue"]
series: ["how-the-sky-works"]
thumbnail: "thumbnail.webp"
banner: "banner.webp"
miniseries: "as-the-sky-turns"
miniseries-sequence: 4
---

## Every Star Has an Address

{{< nbas-image src="banner.webp" fullwidth="true"
caption="Facing south at 10 PM on August 20, 2027, with the hours of right ascension marked along the celestial equator. The gold line is the meridian, and it's at 19h. The stars are where they'll be, but the ocean and the ship are borrowed."
alt="A night sky over a dark ocean, with a three-masted sailing ship on the horizon. A vertical gold line marks due south. A gold arc crosses it near the top of the picture, with ticks labeled from 16h on the right to 22h on the left. The line crosses the arc at 19h." >}}

An old observatory kept two kinds of clock. One ran on Sun time, like yours. The other ran about four minutes
a day fast, and nobody fixed it, because it wasn't broken: it was keeping time with the stars.

You met those four minutes in [the last article](/articles/2027/08/when-is-it-up/), along with a clock in
the north that's good to within half an hour or so. The observatory's clock could do much better, because it used something you
can look up tonight. Open any star atlas and find Altair. It has two coordinates:

**19h 52m, +8.9°**

The second one you already know. It's declination: how far north or south of the celestial equator the star
sits. It works like latitude.

The first one ought to be the longitude, and it is. But it's in *hours*, not degrees.

{{< nbas-callout title="Definition: Right Ascension" kind="definition" >}}
**Right ascension** (RA) is the east-west half of a star's address. It's measured eastward along the celestial
equator, from 0h all the way around to 24h. The starting line, 0h, is the point where the Sun crosses the celestial equator
each March.
{{< /nbas-callout >}}

Why hours? Because the sky turns 15° in an hour, so a distance across the sky is also a wait. A star at 7h
crosses your meridian one hour after a star at 6h. A star at 8h crosses an hour after that. Right ascension is an
order of arrival. It's the time written on every star.

(Why start where the Sun is in March? Everybody had to agree on *some* starting line. The next article explains what's
special about that one.)

---

## What Time Is It Up There?

Picture all 24 hours of right ascension laid out around the sky like the numbers on a dial. Your meridian is
the hand. It stays where it is, over your head, while the dial slides past behind it. Whatever number the hand points to
right now is the sky's own time.

{{< nbas-callout title="Definition: Sidereal Time" kind="definition" >}}
**Sidereal time** is the right ascension that's on your meridian right now. The word comes from the Latin for *star*, and it's
pronounced sigh-DEER-ee-ul.
{{< /nbas-callout >}}

{{< nbas-image src="fig-ra-dial.webp" fullwidth="true"
caption="The sky as a 24-hour dial, for August 20, 2027. Your meridian is the hand. At 10 PM it points to 19h, between Vega and Altair. Four hours later it has reached Fomalhaut. Schematic: it shows when each star crosses, not how high."
alt="A circle marked from 0h to 24h, with thirteen bright stars placed around the edge by right ascension. A solid blue hand points to 19h, labeled your meridian at 10 PM. A dashed blue hand points to 23h, beside Fomalhaut, labeled at 2 AM. An arrow between them is labeled 4 hours." >}}

On August 20, at 10 PM from North Adams, the sky's time is **19h**. An hour later it's 20h. By midnight it's 21h.

It isn't the time on your watch, and it won't stay in step with it, either. Sidereal time gains four minutes a day, which is
two hours a month. So at 10 PM on September 20, it will have advanced to 21h.

That's what the second clock was for. An observer watched stars cross the meridian, one after another, and compared each one with
the time the star clock gave. Since the right ascensions were already known, the stars showed exactly how far off the
clock was. Then somebody turned star time into Sun time, and that's what the public got. For a long time, the correct time was something
you got from the sky.

---

## Before and After the Meridian

Now you have two numbers: the star's right ascension and the sky's time. Subtract one from the other, and you know where the
star is in its trip across the sky.

{{< nbas-callout title="Definition: Hour Angle" kind="definition" >}}
A star's **hour angle** is how long it has been since the star crossed your meridian.

**hour angle = sidereal time − right ascension**

Zero means it's crossing now. A positive number means it has already crossed and is off to the west. A negative number means it's
still on its way.
{{< /nbas-callout >}}

{{< nbas-callout title="Reason It Out" kind="experiment" >}}
It's 10 PM on August 20, and the sky's time is 19h. You'd like to see Fomalhaut, a bright star low in the southern
sky. Its right ascension is 23h. When does it cross the meridian?

19h − 23h = −4h. It hasn't crossed yet, and it has four hours to go. So go to bed, and set the alarm for
**2 AM**. (Worked out exactly, it's 1:54.)

Now try two you can check without getting up:

- **Altair,** at about 20h: 19h − 20h = −1h. It's nearly there, high in the south, and it crosses an hour from now.
- **Arcturus,** at about 14h: 19h − 14h = +5h. It crossed five hours ago, in daylight, and now it's sinking in the
  west.
{{< /nbas-callout >}}

That also finishes a job from the last article. When a star is up depends on when it crosses the meridian and how long it lasts on
either side. Right ascension gives you the first. Declination gives you the second.[^timeup]

---

## Your Longitude Is a Time

So far you've been standing still. Now call a friend in Chicago.

At 10:48 PM Eastern time, Altair is on the meridian in North Adams, and you both look for it. Your friend says it isn't there
yet. It's still a bit to the east. Wait 58 minutes, and now it's on the meridian in Chicago. By then you see it past yours.

{{< nbas-image src="fig-longitude-time.webp" fullwidth="true"
caption="Looking down on the North Pole. Earth turns North Adams under Altair first, and then Chicago, 14.5° farther west. The turn takes 58 minutes. The angle is true; nothing else is to scale."
alt="Two views of Earth from above the North Pole, with Altair straight up. In the first, at 10:48 PM Eastern, the line to North Adams points at Altair and the line to Chicago is 14.5 degrees clockwise. In the second, 58 minutes later, Earth has turned counterclockwise and Chicago's line points at Altair." >}}

Nothing is wrong with either of you. Earth turned, and it carried North Adams under the star first. Chicago is 14.5° farther west, and
turning through 14.5° takes 58 minutes.

Turn that around, and it's a way to find out where you are. *Longitude is a difference in time.* If a star crosses your
meridian an hour after it crosses mine, you're 15° west of me. It doesn't matter if there's a road between us, or an ocean.

There's a catch, and it's a big one. In [The Stars That Never Set](/articles/2027/07/the-stars-that-never-set/), latitude was easy: you
measure the height of Polaris, and you're done. The sky over your head tells you how far north you are. It also tells you what time
it is *where you are*. But longitude takes two times, and the second one is the time *somewhere else*. Today you can phone. In 1700, 
however, you couldn't.

{{< nbas-callout title="Reason It Out" kind="experiment" >}}
Suppose your clock is off by one minute. How far off is your position?

Fifteen degrees takes an hour, so one degree takes four minutes, and one minute is a quarter of a degree. At the
equator a degree is about 69 miles, so that's about **17 miles**. One minute of time, and the harbor isn't where you think it is. Neither are the rocks.
{{< /nbas-callout >}}

---

## Lost at Sea

In April of 1741, HMS *Centurion* was trying to get around Cape Horn. She was the flagship of a small British squadron under Commodore George
Anson. They'd been beating west against storms for weeks, and men were dying of scurvy every day.

At last they turned north, sure that they were clear of the land. By their reckoning they were ten degrees west of it, some 400 miles.
Then, one night in the middle of the month, the clouds opened. One of the ships saw cliffs in the moonlight, two miles dead
ahead.

How do you lose 400 miles? They had no way to measure longitude, so they did what every ship did: **dead reckoning**. You
estimate your speed and your heading, hour by hour, and add it all up. But nobody on board could feel the ocean current that
was carrying them backward the whole time.

They clawed their way off, and it got worse. Anson headed for the island of Juan Fernández, where there was fresh water and
food. He knew its latitude. So he sailed to that latitude, late in May, and the island wasn't there. The charts had it
in the wrong place, and the ship didn't know where it was either.

It had to be east or west. But which?

They guessed they'd gone too far west, so they turned east. Two days later they saw the coast of Chile, and knew they'd
guessed wrong. The island had been a few hours' sail the *other* way. Against the wind, it took nine days to get back
the ground they'd covered in two. In that time, about eighty more men died.

They had the right latitude the whole time.

{{< nbas-callout title="The Wreck You'll Hear About" >}}
Most tellings of this story start with a different disaster. In October of 1707, a fleet under Sir Cloudesley Shovell
ran onto the rocks of the Isles of Scilly. Four ships and more than 1,400 men were lost.

It was a terrible navigational error, but it's a poor example of the longitude problem. When a historian went through the surviving logbooks,
he found that the ships didn't agree on their *latitude*, either. Bad charts and bad compasses did their share.
{{< /nbas-callout >}}

Governments knew what this was costing them. In 1714, Britain's Longitude Act offered a prize to anyone with a method that worked at
sea: £10,000 for finding longitude to within one degree, £15,000 for two-thirds of a degree, and £20,000 for half a
degree. That top prize was a fortune, worth well over a million pounds today.

{{< nbas-callout title="Reason It Out" kind="experiment" >}}
How good a clock would it take to win the £20,000?

Half a degree is two minutes of time. Say the voyage lasts six weeks. Two minutes is 120 seconds, and six weeks is 42 days. So the
clock can't gain or lose more than about **three seconds a day**, for six weeks, on a rolling ship, in
the tropics and in the cold.
{{< /nbas-callout >}}

---

## A Clock That Could Go to Sea

{{< nbas-image src="harrison.webp" width="240" align="right"
caption="John Harrison, in a print made in 1768. The big machine beside him is H3, and one of his pendulum clocks stands behind him."
alt="Black-and-white portrait of John Harrison, an older man in a curled wig and a long buttoned coat, seated beside a table. A large framed machine full of wheels stands behind the table, and a small watch lies near his hand." >}}

The idea was simple. Set a good clock to the time at home before you sail, and don't touch it. Wherever you are, find your own
time from the Sun or the stars, look at the clock, and subtract. You're carrying home's time with you.

The trouble was the clock. The best ones on land ran on pendulums, and a pendulum on a pitching ship is hopeless.

John Harrison was a carpenter who had taught himself to make clocks. By the mid-1720s, his were keeping time to a second a
month. In 1735 he brought a machine to London with no pendulum at all. It ran on two swinging
balances, linked so that a lurch of the ship that hurried one would slow the other. We call it H1.

In 1736 the navy sent Harrison and his clock to Lisbon for a trial. The ship was the *Centurion*, the same one, five years
before Cape Horn. On the way home, on another ship, the crew sighted land and thought they knew which headland it was. Harrison
told them they were wrong. They were about 60 miles from where they thought. The clock was right.

He could have asked for a full trial right then. Instead he told the Board of Longitude he could do better. H2 took two years, and he found
a flaw in it. H3 took *nineteen* more.

Then he changed his mind about the whole thing. H4 wasn't a big machine at all. It looked like an oversized pocket watch, about
five inches across, and it ticked five times a second.

<div style="display:flex; flex-wrap:wrap; justify-content:center; align-items:flex-start; gap:0 24px;">

{{< nbas-image src="harrison-h1.webp" width="387" align="none"
caption="**H1.** The machine that went to Lisbon. The two brass balls at the top belong to the swinging balances."
alt="A large brass machine in a museum case, with four small dials set in an ornate round plate. Behind them, two rods topped with brass balls are joined by a spring." >}}

{{< nbas-image src="harrison-h2.webp" width="218" align="none"
caption="**H2.** Two years' work, and never tested at sea."
alt="A tall brass machine seen from below, with heavy rectangular plates and a plain silver dial." >}}

</div>

<div style="display:flex; flex-wrap:wrap; justify-content:center; align-items:flex-start; gap:0 24px;">

{{< nbas-image src="harrison-h3.webp" width="224" align="none"
caption="**H3.** Nineteen years' work."
alt="A brass machine crowded with gears, with a large balance wheel behind it and a silver dial plate engraved John Harrison." >}}

{{< nbas-image src="harrison-h4.webp" width="387" align="none"
caption="**H4.** The watch that went to Jamaica, out of its case and seen from the back. The photos aren't to the same scale: this one is only about five inches across."
alt="The round movement of a large watch, covered in pierced and engraved scrollwork. A silver plate reads John Harrison and Son, A.D. 1759." >}}

</div>

In 1761 his son William took it to Jamaica. After 81 days at sea, it was **five seconds slow**. That's about a mile.

You'd think that would settle it. The Board called for another trial, and H4 passed that one, too, on the way to Barbados in 1764.
The Board wanted to know if anyone else could build one. Harrison got £10,000 in 1765, once he'd shown them how it worked,
and it took an appeal to King George III before Parliament paid him another £8,750. That was in 1773. He was 80. Nobody was ever awarded the
official prize.

But somebody else *could* build one. Larcum Kendall made a copy, and Captain Cook took it on his second voyage, down
among the icebergs and back through the tropics. In his log he called it "our trusty friend the Watch."

---

## The Rivals: Clocks Already in the Sky

Not everyone thought you needed to build a clock. The sky already had some, and they never needed winding.

**The first was Jupiter.** Its bright moons slip into its shadow again and again, on a schedule. Each eclipse happens at one moment, and
everyone who can see it sees it at that same moment. So if a table says an eclipse comes at 9:00 in Paris, and you see it at 8:00
by your own time, you're 15° west of Paris.

Galileo had the idea within a few years of discovering the moons. He offered it to Spain, and later to the Dutch. He even tried a helmet with a telescope
attached, so that a sailor could use it on deck. It didn't work. You can see why if you've ever tried to hold Jupiter in a telescope
while someone bumps the tripod.

On land, though, the ground stays put, and it worked beautifully. Mapmakers used Jupiter's moons to fix the longitudes of cities. 
Timing those same eclipses also led to a very big surprise, and that story is told in [The Speed of Light](/articles/2026/11/the-speed-of-light/).

**The second clock was our own Moon.** It moves against the stars, about its own width every hour. So think of the stars as the
numbers on a dial, and the Moon as the hand.

{{< nbas-image src="fig-moon-hand.webp" fullwidth="true"
caption="The Moon as the hand of a clock: seven positions, an hour apart, from 10 PM on August 20 to 4 AM on August 21, 2027, seen from North Adams. The Moon is drawn at its true size on this chart. It's a few nights past full."
alt="A star chart of Aries and Pisces. Seven overlapping gold disks show the Moon creeping toward the upper left, from 10 PM to 4 AM. A blue line runs from the last one to the star Hamal. A small table gives the distance: 28.4 degrees at 10 PM, 27.4 at midnight, 26.6 at 2 AM, and 25.9 at 4 AM." >}}

A navigator measured the angle from the Moon to a star, and then looked in a table that said when the Moon would be exactly
that far from that star as seen from the center of the Earth, by Greenwich time. That's the time somewhere else, read straight off the sky. The
method is called **lunar distances**.

It's a slow hand, though. The Moon takes an hour to move half a degree, so you have to measure very finely. Miss the angle by one
*sixtieth* of a degree, and your time is off by two minutes, which puts your longitude off by half a degree. Then you have
to correct for the air bending the light, and for not being at the center of the Earth. It took a lot of arithmetic.

But it worked. In 1761 Nevil Maskelyne tried it on a voyage to St. Helena, in the South Atlantic. He came within a degree and a half. The people
on board using dead reckoning were off by as much as ten.

He went on to become Astronomer Royal, and he saw to it that sailors had the tables. The first *Nautical Almanac* was for 1767. The numbers were
worked out by hand, by people whose job title was "computer." One of them was Mary Edwards, in Shropshire. Her husband was the one
being paid for it. When he died in 1784, she wrote to Maskelyne to ask if she could keep the job, and it came out that most of the work had
been hers all along. She kept at it until her own death in 1815, and her daughter Eliza carried on after her.

<div style="display:flex; flex-wrap:wrap; justify-content:center; align-items:flex-start; gap:0 24px;">

{{< nbas-image src="maskelyne.webp" width="200" align="none"
caption="**Nevil Maskelyne** (1732–1811), the fifth Astronomer Royal."
alt="Oval black-and-white engraving of Nevil Maskelyne, a heavyset man in a curled wig and a dark coat, with a building on a distant hill behind him." >}}

{{< nbas-image src="edwards-plaque.webp" width="252" align="none"
caption="The plaque on **Mary Edwards's** house in Ludlow. We couldn't find a portrait of her."
alt="A round blue plaque on a stone wall. It reads: Ludlow Civic Society. Mary Edwards, 1750 to 1815. First female Computer lived and worked from 4 Brand Lane. She was employed by the Board of Longitude to compute astronomical tables for the British Nautical Almanac between 1773 and 1815." >}}

</div>

So who won, the clock or the Moon? For a long time, both. A good sea clock cost a great deal, and a table was cheap. The navy didn't
regularly issue chronometers until about 1825, and lunars were in common use until about 1850. The safest plan was
to use both, and let each one check the other.

---

## Harrison's Clock Is in Your Pocket

Ships today find their way with GPS, and that's Harrison's idea all over again. Every GPS satellite carries atomic clocks, and what it
sends down is, more than anything, the time. We solved the longitude problem by putting the clocks in orbit.

You're carrying the answer around, too. Your phone knows the time in Greenwich, wherever you take it. For a navigator
in 1741, that was the impossible half of the problem. You have it for free.

That leaves the easy half, which is your own time. Sailors got theirs from the Sun, and so can you. All it takes is a stick.

{{< nbas-callout title="Try It: Find Your Longitude with a Stick" kind="experiment" >}}
**You need:** a straight stick or pole, level ground, a sunny day, chalk or some pebbles, a string, and your phone's clock. Allow
an hour or two on each side of midday.

**1. Find your own noon.** Stand the stick upright. In the late morning, mark the tip of its shadow, and write down the
time. Use the string to draw a circle around the stick that passes through your mark. The shadow will shrink, and then grow
again. When the tip touches the circle in the afternoon, write down that time, too. Halfway between the two is your noon, the
moment the Sun crossed your meridian.

**2. Turn it into Greenwich time.** From Eastern daylight time, add 4 hours. From Eastern standard time, add 5. (Central: 5 and
6. Mountain: 6 and 7. Pacific: 7 and 8.)

**3. See how long after 12:00 that is.** Then add the correction for the date, because the Sun runs up to 16 minutes ahead of the
clock, or 14 behind. Between dates, estimate.

| Date | Add (minutes) | Date | Add (minutes) |
|---|---|---|---|
| January 1 | −3 | July 1 | −4 |
| February 1 | −14 | August 1 | −6 |
| March 1 | −12 | September 1 | 0 |
| April 1 | −4 | October 1 | +10 |
| May 1 | +3 | November 1 | +16 |
| June 1 | +2 | December 1 | +11 |

**4. Multiply the hours by 15.** That's your longitude, in degrees west.

**An example:** in North Adams on August 20, noon by the stick is at 12:56 PM, or 16:56 in Greenwich. That's 4 hours and 56 minutes
after 12:00. The correction is −3 minutes, which makes it 4 hours and 53 minutes, or 4.88 hours. Times 15, that's
**73° west**, and that's the right answer.

**How close did you get?** Every minute you're off is a quarter of a degree. Skip the correction, and you could be off by four
degrees. Get within one, and you've met the terms for £10,000. (You'd still have had to do it on a boat.)
{{< /nbas-callout >}}

---

## The Starting Line

So the sky answers *where am I?* and *what time is it?* with the same turn. But look at what we've been leaning on. The
zero of right ascension is a place the *Sun* goes, every March. Where is it the rest of the year, and what is it doing at that starting line? It's
time to stop using the Sun and start watching it. That's next.

---

## Sources

- Star time and Sun time: ["Sidereal Time"](https://aa.usno.navy.mil/faq/GAST) and ["The Equation of Time"](https://aa.usno.navy.mil/faq/eqtime), US Naval Observatory; [*The Technical World*](https://www.earlyradiohistory.us/1905tim.htm) (March 1905), on how an observatory got the time
- The *Centurion*: Richard Walter, [*Anson's Voyage Round the World*](https://gutenberg.org/files/16611/16611-h/16611-h.htm) (1748; abridged edition); ["John Harrison: The Hero of Longitude"](https://www.historytoday.com/archive/john-harrison-hero-longitude), *History Today*; [Gordon (1984)](https://www.mv.helsinki.fi/home/hemila/history/Gordon_1984.pdf), on scurvy in Anson's squadron
- The Longitude Act and the Scilly wreck: ["What made the search for longitude so important?"](https://www.rmg.co.uk/stories/time/what-made-search-longitude-so-important), Royal Museums Greenwich; [MacTutor](https://mathshistory.st-andrews.ac.uk/HistTopics/Longitude2/), University of St Andrews; ["Scilly naval disaster of 1707"](https://en.wikipedia.org/wiki/Scilly_naval_disaster_of_1707), Wikipedia, on W. E. May's study of the logbooks
- Harrison: ["Harrison's clocks and the longitude problem"](https://www.rmg.co.uk/stories/time/harrisons-clocks-longitude-problem), Royal Museums Greenwich; [Linda Hall Library](https://www.lindahall.org/john-harrison/); ["John Harrison"](https://en.wikipedia.org/wiki/John_Harrison) and ["Larcum Kendall"](https://en.wikipedia.org/wiki/Larcum_Kendall), Wikipedia
- GPS and its clocks: ["How GPS Works"](https://www.gps.gov/multimedia/poster/poster.txt), GPS.gov
- Portrait: John Harrison, Philippe Joseph Tassaert (1768), after Thomas King's 1767 painting. Public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:John_Harrison_Uhrmacher.jpg)
- Clock photos: H1, [Tatters](https://commons.wikimedia.org/wiki/File:Clock_that_changed_the_world_%28H1,_1730-35%29_-_Flickr_-_Tatters_%E2%9D%80.jpg), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/); H2, [Mike Prince](https://commons.wikimedia.org/wiki/File:Clock_at_Royal_Observatory_Greenwich_%2846635402754%29.jpg), H3, [Tony Hisgett](https://commons.wikimedia.org/wiki/File:Harrison_H3_Clock_%2835491292866%29.jpg), and H4, [Mike Prince](https://commons.wikimedia.org/wiki/File:Clock_at_Royal_Observatory_Greenwich_%2832416554787%29.jpg), all [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). All via Wikimedia Commons; resized
- Galileo and Jupiter's moons: [arXiv:2501.15884](https://arxiv.org/pdf/2501.15884)
- Lunar distances: ["Nevil Maskelyne and the lunar method"](https://www.rmg.co.uk/stories/time/longitude-found-nevil-maskelyne-lunar-method), Royal Museums Greenwich; ["Lunar distance (navigation)"](https://en.wikipedia.org/wiki/Lunar_distance_(navigation)) and ["Mary Edwards"](https://en.wikipedia.org/wiki/Mary_Edwards_(human_computer)), Wikipedia; ["Navigational Arts"](https://www.whipplemuseum.cam.ac.uk/explore-whipple-collections/astronomy-and-empire/navigational-arts), Whipple Museum, Cambridge; ["Female Computers of the 18th Century"](https://regency-explorer.net/computers/), Regency Explorer
- Portrait: Nevil Maskelyne, engraving (artist not listed). Public domain, via [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nevil_Maskelyne.jpg)
- Plaque photo: [Philip Halling](https://www.geograph.org.uk/photo/6641793), [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/), via Geograph; resized

[^timeup]: If you'd like the formula: cos H = −tan(latitude) × tan(declination). H is the star's hour angle when it sets, in degrees. Divide it
    by 15 for hours, and double it for the whole time the star is up. (Then multiply by 0.99727, because star hours are slightly shorter
    than yours.) If cos H comes out at −1 or less, the star never sets. At 1 or more, it never rises. This ignores the
    air, which bends starlight and adds a few minutes.

