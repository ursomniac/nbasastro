---
title: "Why Things Drift Out of View"
date: 2027-04-08
description: "Center a star, look away, and it's gone. See why everything drifts out of your eyepiece, how long you've got, and how astronomers once mapped the whole sky by letting it drift."
byline: "You fight the drift. They mapped the sky with it."
authors: ["bob-donahue"]
series: ["telescopes-and-observing", "getting-started"]
tags: ["field of view", "eyepieces"]
thumbnail: "thumbnail.webp"
banner: "banner.webp"
miniseries: "fields-of-view"
miniseries-sequence: 5
---

## Introduction

{{< nbas-image src="banner.webp" fullwidth="true"
caption="The Moon in an 8-inch Dobsonian with a 25 mm eyepiece, one view a minute. Like many telescopes, this one turns the view upside down, so the Moon leaves on the left. Moon: NASA's Scientific Visualization Studio."
alt="Four round eyepiece views in a row: the Moon is centered in the first, near the left edge in the second, half gone in the third, and only a sliver remains in the fourth" >}}

You finally have the Moon right in the middle of the view. You call someone over, they lean in, and they say, "I don't see anything."

You look, and they're right. The Moon is gone. Nobody bumped the telescope, and nobody touched the focus. In three minutes it slid off to one side and
out of the view, all by itself.

What moved? You did. The Earth is turning, and it's carrying you and your telescope with it. The sky seems to turn the other way, about 1° every four
minutes. You'd never notice that by eye. But an eyepiece magnifies everything, and that includes the turning of the Earth.

At 24×, a star crawls across the view about as fast as the minute hand moves on a clock. At 120×, it's five times faster.

{{< clear >}}

---

## How Long Have You Got?

That depends on two things. The first is {{< article-link path="/articles/miniseries/fields-of-view/03-field-of-view" title="how much sky your eyepiece shows" >}}. The
more sky, the longer the trip across it.

The second is where in the sky you're looking. Think of a merry-go-round. Everyone on it goes around in the same time, but the horses on the outside
have much farther to go, so they move faster. The sky's outside edge is the celestial equator, and the stars there, like Orion's Belt, move the fastest. Near the
middle of the merry-go-round is Polaris, which hardly moves at all.

Here's how many minutes a star takes to cross the middle of the view, with the two most common beginner eyepieces (each with a 50° apparent field). The 0° columns are for a star right on the celestial equator.
The 60° columns are for one 60° away from it, close to where you'll find Dubhe, at the end of the Big Dipper's bowl:

{{< article-table title="Minutes to cross the view (50° eyepieces)" >}}

| Telescope | 25 mm, 0° | 25 mm, 60° | 10 mm, 0° | 10 mm, 60° |
| :-------- | ---: | ---: | ---: | ---: |
| 4" refractor | 7.6 | 15 | 3.0 | 6.0 |
| 6" reflector | 6.7 | 13 | 2.7 | 5.3 |
| 8" Dobsonian | 4.2 | 8.3 | 1.7 | 3.3 |
| 5" Maksutov | 3.3 | 6.7 | 1.3 | 2.7 |

{{< /article-table >}}

Up at 60° you get twice as long. And if you've centered your target, you have
only half the time in the table before it reaches the edge.

To work it out for anything else, you need its declination, which is how far it is from the celestial equator:

{{< nbas-equation caption="Time to cross the middle of the view" >}}
\text{minutes} \approx \frac{4 \times \text{true field in degrees}}{\cos(\text{declination})}
{{< /nbas-equation >}}

One thing isn't in there: where you live. Your latitude decides how high a star climbs and whether you can see it at all. But there's only one Earth, and it turns
at one speed. Orion's Belt takes just as long to cross your eyepiece in Massachusetts as it does in Ecuador.

And Polaris? Center it in the 8-inch Dob with the 25 mm eyepiece, and it takes more than three hours to reach the edge. Why does it move at all? Because it's not _exactly_ at the north celestial pole. It's a little over half a degree away (37'), so it marks
a little circle around the pole every 24 hours. That circle is still shrinking. Polaris will be closest to the pole around 2100, and then it will start to move away.

{{< clear >}}

---

## No Motor, No Electricity

So drift is a nuisance, and today many telescopes have a motor to get rid of it. But people were doing serious astronomy with telescopes for
two hundred years before that was practical. How did they manage?

Imagine you're one of them. It's 1751, and you've sailed from France to Cape Town, at the bottom of Africa. Overhead are stars that never rise in Paris, and your
job is to map them: everything you can see, from the Tropic of Capricorn down to the south pole of the sky.

You have a room about 13 feet square, behind a house in town. The wind is so strong that you don't open the roof. You look out through a slit four inches wide. There's no
electric light, and nothing to make your telescope follow a star.

{{< nbas-image src="fig-lacaille-room.webp" fullwidth="true"
caption="Your room in Cape Town, seen from above. The layout follows a modern reconstruction by Ian Glass."
alt="Floor plan of a square room with its corners pointing north, east, south and west. The clock and the quadrant stand in the north corner, with the sector and the sextant just south of them. A bed is along the southwest wall near the door, and a table and chair are by the window in the southeast wall" >}}

What do you need?

- **A telescope that holds still.** You can't make it follow the stars, so don't try. Lock it in place, pointing at the line that runs from north to south through the top of the sky.
- **A wide view.** Each star has to stay in it long enough to measure. Yours is tiny, with a lens half an inch across and a power of only 8×, but it shows 3° of sky. That's six Moons side by side.
- **A very good clock,** set to keep time with the stars and not the Sun.
- **Something to time against.** "About the middle" isn't good enough.
- **A little light, and not too much.** A covered lantern shines on the clock. When a star reaches the mark, you close one eye, turn your head, read the clock and write down the time.
- **A plan.** There are thousands of stars. If you skip a piece of sky, you may never know.

{{< nbas-image src="fig-lacaille-slit.webp" fullwidth="true"
caption="A telescope that never moves doesn't need much of a hole. Left: each strip of sky gets its own setting. Right: a 3° view fits easily through a four-inch slit. The height of the roof is our guess."
alt="Two diagrams. Left, a telescope seen from the side points up through a gap in the roof, with its range running from the south pole of the sky to the Tropic of Capricorn. Right, looking south, a narrow 3 degree view passes through a 10 centimeter slit as a star drifts from east to west" >}}

These are the same problems you have at your own telescope tonight. The difference is that you've stopped fighting the drift. You don't go to the stars. You sit still, and they come to you.

{{< clear >}}

---

## Ten Thousand Stars, One at a Time

{{< nbas-image src="lacaille-portrait.webp" width="220" align="right"
caption="Nicolas-Louis de Lacaille, painted by Anne-Louise Le Jeuneux in 1762. [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Lacaille.jpg), public domain."
alt="Painted portrait of a man in a white curled wig and black clerical robes with a white-edged collar, looking toward the viewer" >}}

That astronomer was Nicolas-Louis de Lacaille. We've met him already: he's the one who put {{< article-link path="/articles/constellations/pictor" title="an easel" >}},
{{< article-link path="/articles/constellations/pyxis" title="a compass" >}} and {{< article-link path="/articles/constellations/antlia" title="an air pump" >}} in the southern sky. In less than a year, with that
half-inch lens, he measured the positions of about 10,000 stars.

The clock gave him half of each position. The sky turns like a clock itself, so _when_ a star crosses your line tells you how far around the sky it is, east to west.

But how do you find out how high it is with a clock? This is the clever part. Inside the eyepiece he put a diamond-shaped opening. A star that passes near the middle of the diamond
has a long way to cross. One that passes near the top or the bottom slips across a corner. So he wrote down two times for each star, when it came in and when it went out. Halfway between
them gave him the east-west position. The _difference_ between them told him the height.

There's a catch. A star just above the middle takes exactly as long as one just below it, so he had to keep track of which half it went through. And the times only tell you where a star is _inside the diamond_. To know
where the diamond itself was pointing, he timed bright stars in each session and used them to pin down the rest.

{{< clear >}}

{{< nbas-image src="fig-lacaille.webp" fullwidth="true"
caption="Left: each strip is a little narrower than the view, so the edges get seen twice and nothing is missed. Right: the longer a star takes to cross the diamond, the closer it passed to the middle. The diamond's shape is simplified."
alt="Two diagrams. Left, three round views stacked so that each strip of sky overlaps the next one slightly. Right, a diamond inside a circle, with a long arrow crossing near the middle and a short arrow crossing near the bottom" >}}

### How Much Sky Is That?

From the Tropic of Capricorn to the pole is about 67° of sky, top to bottom. All the way around, that's almost a third of all the sky there is.

The Tropic is also as far south as the Sun ever gets. The Moon can go farther, but in 1751 and 1752 it didn't, so it never wandered through one of his strips.

You know the top edge of it. Antares is in there, and so is the whole Teapot, and Fomalhaut. Sirius isn't: it's a little too far north. Today the line cuts right through {{< article-link path="/articles/constellations/corvus" title="Corvus" >}}.
In 1751 it missed. The whole crow has slid south since then, as the Earth slowly wobbles.

From North Adams, those are the stars that skim the southern hills. Antares never gets more than 21° up, and the tip of the Scorpion's tail only makes it to 10°. In Cape Town, Antares passes almost straight overhead.

Keep going south and northern hemisphere observers run out of sky. Close to half of what Lacaille mapped never rises here at all: the Southern Cross, Alpha Centauri, Canopus, and both Magellanic Clouds.

{{< nbas-image src="fig-lacaille-sky.webp" fullwidth="true"
caption="Lacaille's sky, with the south pole in the middle. Between the two circles are the stars we can see low in the south. Inside the dashed circle are the ones we never see."
alt="Round map of the southern sky. An outer gold circle marks the Tropic of Capricorn, with Antares, the Teapot and Fomalhaut just inside it, Sirius outside, and Corvus cut by the line. An inner dashed circle marks the stars that never rise in North Adams, including the Southern Cross, Alpha Centauri, Canopus, Achernar and the Magellanic Clouds" >}}

### How Do You Know You Didn't Miss Any?

His telescope showed 3° of sky, but he moved it only 2.7° from one strip to the next. The strips overlapped a little, so no star could slip between them. Twenty-five strips, top to bottom, covered
everything from the Tropic to the pole.

At the big observatories in Europe, the telescope swung along a huge quarter circle of metal fixed to a wall, so it could be set to any height at all. But a quarter circle only reaches from the horizon to straight up.
To see the whole north-south line, you need two. At Greenwich, Edmond Halley planned a pair, back to back on the same wall, one facing south and the other north. The money ran out after the first,
and the second wasn't put up until 1750.

So the instrument didn't have gaps. What could have gaps was the plan: a strip that somebody forgot, or a night that was cloudy.

But sometimes looking at the same strip twice turned up something better than a star.

{{< nbas-callout kind="definition" title="The Star That Moved" >}}
In May 1795, observers in Paris were measuring stars the same way, for a catalog of nearly 50,000. On the 8th they recorded a faint one. On the 10th they went over the same piece of sky, and it wasn't in quite the
same place.

Stars don't do that, so it looked like a mistake. They threw out the first measurement and marked the second one as doubtful.

It wasn't a mistake. It was Neptune. They had caught a new planet moving, 51 years before anyone knew it was there.
{{< /nbas-callout >}}

{{< clear >}}

---

## When Telescopes Learned to Follow

They had wonderful clocks. So why not use one to turn the telescope?

Because a clock _ticks_. Its hands move in tiny jumps, and a telescope has to glide. At high power, every tick would shake the view. And the gears in a clock are made to move a pair of hands, not
a heavy telescope.

Robert Hooke suggested driving a telescope by clockwork in 1674, and a few people tried it over the next century. The one that's remembered as the first practical one came in 1824. Joseph von Fraunhofer built
a large refractor for the observatory at Dorpat, now Tartu, in Estonia. Falling weights supplied the push. To keep it steady he left out the tick, and used a spinning regulator that held
the speed smooth and even.

After that, a telescope could stay on one star for as long as you liked. But not everybody wanted to. In 1852, Friedrich Argelander began mapping more than 300,000 stars from Bonn, in Germany. Good
drives existed by then. Even so, he set a small one to the height he wanted and let the stars go by, because that's a fast way to count a lot of them. Each time one crossed the line he stamped his foot, and an assistant in
the room below wrote down the time.

{{< clear >}}

---

## How Much Sky Did They See?

If you were looking over the shoulders of some famous astronomers, how big was the view, and how long would a star stay in it with nothing following the sky?

{{< article-table title="Famous telescopes, standing still" >}}

| Telescope | Width of the view | A star crosses in |
| :-------- | ----------------: | ----------------: |
| Galileo's, 14× | 0.25° | 1 minute |
| Lacaille's, 8× | 3° | 12 minutes |
| William Herschel's 20-foot, 157× | 0.25° | 1 minute |
| Mount Wilson 100-inch, 580× | 0.08° | 19 seconds |
| Palomar 18-inch Schmidt camera | 8° | 32 minutes |
| Rubin Observatory | 3.5° | 14 minutes |

{{< /article-table >}}

The times are for a star on the celestial equator. The Mount Wilson view is with a modern eyepiece, as visitors see it.

Galileo and Herschel saw the same amount of sky, half the width of the Moon. Your 25 mm eyepiece in an 8-inch Dob shows about 16 times as much. For a long time, bigger telescopes
mostly meant smaller views, until cameras were designed to take in a lot of sky at once.

Herschel let the sky do the work, too. He kept his telescope on the north-south line while an assistant slowly raised and lowered it, and the turning Earth brought him new sky. His sister Caroline wrote
down what he found.

{{< clear >}}

---

## Try It Yourself

{{< nbas-callout kind="exercise" title="Try it Out" >}}
Here's an eyepiece that nobody is steering. Start the drift, and time the star from the moment it appears to the moment it's gone. Then try the mystery star: your time tells you how far it is from
the celestial equator.
{{< fov-drift >}}
{{< /nbas-callout >}}

{{< nbas-callout kind="exercise" title="Now Be Lacaille" >}}
This is his diamond, with 3° of sky from side to side. Each star crosses at a different height. Time it, and see where it went.
{{< fov-drift show="lacaille" >}}
{{< /nbas-callout >}}

{{< nbas-callout kind="experiment" title="Try It Tonight: Two Stars and a Watch" >}}
In April, two good stars are up at the same time. **Porrima** is in Virgo, in the southeast after dark, and it's almost on the celestial equator. **Dubhe** is at the end of the Big Dipper's bowl, high in the north.

Turn off the tracking, if your mount has any. Put Porrima just outside the edge of the view so that it will drift through the middle, and time it all the way across. Then do the same with Dubhe, using the same eyepiece.
With a 25 mm eyepiece in an 8-inch Dob, Porrima takes a little over four minutes. Dubhe takes almost nine.

Now divide Porrima's time by Dubhe's. You'll get something close to 0.48, and the angle with that cosine is about 62°. That's Dubhe's declination. You just measured it with a watch.
{{< /nbas-callout >}}

<!-- Helper needed: a measured pair of times for the two stars. Add to education/fov-experiments-to-record.md. -->

You can do this in the daytime, without a telescope, and it's a good one for a classroom. Cover a small mirror except for a little opening, and use it to throw an image of the Sun on a shaded wall. Draw a circle around the
image, and time how long it takes to slide completely out of the circle. It takes a little over two minutes, however far away the wall is. Look only at the wall, **never at the Sun or into the mirror**. The International Astronomical Union has
[a complete version for ages 12 and up](https://astroedu.iau.org/activities/measure-the-solar-diameter/).

### Living With It

If your telescope doesn't follow the sky, a few habits help:

- **Put your target near the edge it comes in from, not in the middle.** You'll get twice as long before you have to move the telescope again.
- **Use your lowest power when you're sharing the view.** The next person needs time to get to the eyepiece.
- **Use the drift to find west.** In any telescope, upside down or not, things leave the view on the west side.

{{< clear >}}

---

## On a Smart Scope

{{< nbas-callout kind="smart-scope" title="On a smart scope" >}}
A smart scope has motors that follow the sky, so you never see the drift. If you could switch them off, a star near the equator would cross the long side of a Seestar S50's frame in about five minutes.
{{< /nbas-callout >}}

{{< clear >}}

---

## Wrapping Up

Everything drifts because you're standing on a turning planet, and your eyepiece shows you a small piece of sky and magnifies the turning. A wider view gives you longer. So does looking closer to Polaris.

You can treat it as a nuisance, or you can sit still and let the sky come to you. Lacaille got 10,000 stars that way.

But if you want to stay with one of them, your telescope has to turn along with the sky. There are two ways to do that, and that's next: *Alt-Az vs. Equatorial Mounts*.
