---
title: "Eyepiece Field of View"
date: 2027-03-10
description: "Two eyepieces can give the same magnification while one shows far more sky. See why, and work out how much sky your own telescope and eyepieces show."
byline: "Same power, same Moon, more sky: it's all in the ring"
authors: ["bob-donahue"]
series: ["telescopes-and-observing", "getting-started"]
tags: ["field of view", "eyepieces"]
thumbnail: "thumbnail.webp"
banner: "banner.webp"
miniseries: "fields-of-view"
miniseries-sequence: 3
calculators: ["field"]
---

## Introduction

{{< nbas-image src="banner.webp" fullwidth="true"
caption="The full Moon at 120× in an 8-inch Dobsonian, through two different 10 mm eyepieces. The Moon looks exactly the same size in both, but only the one with the wider view shows all of it. Moon: NASA's Scientific Visualization Studio."
alt="Two round eyepiece views of the full Moon at the same size: in the smaller circle its edges are cut off, in the larger one the whole Moon fits with dark sky around it" >}}

Put a 10 mm eyepiece in an 8-inch Dobsonian, point it at the full Moon, and the Moon doesn't fit. At
{{< article-link path="/articles/miniseries/fields-of-view/02-magnification" title="120×" >}}, its edges spill out of the view on every side.

Now borrow a different 10 mm eyepiece, a "wide-field" one, and put it in the same telescope. The magnification is still
120×, and the craters look just as big as before. But now the whole Moon is there, with dark sky all around it.

Hold the two eyepieces up to a bright wall and you can see the difference before they ever go in a telescope. In one, the bright circle
looks modest, like a porthole across the room. In the other it's much wider, and you have to move your eye to take it all in.
Eyepiece makers give that width as an angle: 50° for the first one, 82° for the second.

Same telescope, same power, same Moon. So where did the extra sky come from?

{{< clear >}}

---

## Where the Extra Sky Comes From

It didn't come from anywhere. It was already in the telescope. The {{< article-link path="/articles/miniseries/fields-of-view/01-telescopes-and-eyepieces" title="image your telescope makes" >}} is wider
than the part of it you see through the eyepiece.

What stops you from seeing it all is a ring. Inside the eyepiece, right where the telescope's image falls, is a round
opening called the **field stop**. It works like a window cut in a sheet of metal: what lands inside the ring, you
see, and what lands outside it, you don't.

{{< nbas-image src="fig-field-stop.webp" fullwidth="true"
caption="Left: the Moon's image inside the 8-inch Dob, with two rings laid over it. Middle: through the 9 mm ring, the Moon's edges are cut off. Right: through the 14 mm ring, all of it shows. The Moon and the rings are to scale; the width of the metal around them isn't. Moon: NASA's Scientific Visualization Studio."
alt="Three circles: the full Moon with a solid ring smaller than it and a dashed ring larger than it; the Moon seen through the small ring with its edges cut off; and the whole Moon seen through the large ring" >}}

An ordinary 10 mm eyepiece has a ring about 9 mm across, a little smaller than the Moon's 11 mm image. The wide-field one has
a ring about 14 mm across, so the whole image fits inside. The magnification says how big things look. The ring says how
much of the image you get to look at.

The ring also explains something you may never have thought to ask about: why the edge of the view is so sharp. Look
through an eyepiece and the sky ends in a crisp black circle. That's because the ring sits right at the telescope's focus, where
{{< article-link path="/articles/miniseries/fields-of-view/01-telescopes-and-eyepieces" title="even a spider's thread" >}} looks as sharp as the stars.

### Why Have a Ring at All?

It seems like an odd thing to do: the telescope makes a wide image, and the eyepiece throws part of it away. Why not
leave the ring out?

Because the ring isn't what's really holding the view back. The lenses are. An eyepiece's lenses work best near the middle of the
view. Farther out, stars begin to smear and pick up fringes of color, and the view gets dimmer as some of the light misses
the lenses altogether. The designer sets the ring at the point where the view stops being good enough. It also blocks
stray light, and it gives you a clean edge instead of a murky fade.

So a wide-field eyepiece isn't an ordinary one with a bigger ring. It has more lenses, designed to keep the view good
farther from the middle, and that's what lets the designer open the ring up.

{{< clear >}}

---

## Two Fields of View

There are two different "fields of view" here, and it helps to keep them apart.

The **apparent field of view** is how wide that circle looks to your eye. It belongs to the eyepiece, and it's the
same in any telescope. When you shop for eyepieces, you'll see it shortened to **AFOV**. The two eyepieces in the
banner have apparent fields of 50° and 82°, both common choices:

{{< article-table title="Apparent fields you'll see for sale" >}}

| Kind of eyepiece | Apparent field |
| :--------------- | -------------: |
| Basic, often included with a telescope | 40° to 50° |
| Standard, often labeled "Plössl" | 50° to 52° |
| Wide-field | 60° to 70° |
| Ultra-wide | 82° |
| The widest | 100° and up |

{{< /article-table >}}

The **true field of view** is how much sky is inside the circle. Like magnification, it belongs to the pair: change
the telescope or the eyepiece and it changes too. The two are connected by the magnification:

{{< nbas-equation caption="True field of view" >}}
\text{true field} = \frac{\text{apparent field}}{\text{magnification}}
{{< /nbas-equation >}}

Try it on the Moon, which is about half a degree wide. The 50° eyepiece at 120× shows 50 ÷ 120 = 0.42° of sky, not
quite enough. The 82° one shows 82 ÷ 120 = 0.68°, and the Moon fits with room to spare.

This is a close estimate rather than an exact answer, because eyepieces stretch the view a little toward the edge. For
"will it fit?", it's all you need. If your eyepiece's maker lists the size of the field stop, you can do
better: divide it by the telescope's focal length (both in millimeters) and multiply by 57.3 to get degrees.

{{< clear >}}

---

## Do It for Your Telescope

You need the focal lengths of your telescope and your eyepiece, plus one new number: the eyepiece's apparent field. It's
sometimes printed on the eyepiece, and if not, it's on the maker's product page. For the basic eyepieces that come with many beginner
telescopes, it's around 50°, sometimes less.

Take a 25 mm eyepiece with a 50° view in the 8-inch Dob. It gives 48×, and 50 ÷ 48 is about 1° of sky: room for two
full Moons side by side.

Now move that eyepiece to a 5-inch Maksutov. It's a smaller telescope, but its focal length is longer, 1500 mm, so the
magnification goes up to 60× and the view shrinks to 50 ÷ 60 = 0.8°. In a 4-inch refractor with a 660 mm focal length, the
same eyepiece gives only 26×, and the view opens up to 1.9°, almost four Moons across. One eyepiece, three very different
pieces of sky.

{{< nbas-callout kind="exercise" title="Try it Out" >}}
How much sky do YOUR eyepieces show? Enter your telescope's focal length, your eyepieces and their apparent field (or
pick one of the examples).
{{< fov-calc show="field" >}}
{{< /nbas-callout >}}

Here are the two most common beginner eyepieces, both with a 50° apparent field, in four typical beginner telescopes:

{{< article-table title="How much sky you see" >}}

| Telescope    | Focal Length | 25 mm | 10 mm |
| :----------- |   ------:    |  ---: |  ---: |
| 4" refractor |    660 mm    |  1.9° | 0.76° |
| 6" reflector |    750 mm    |  1.7° | 0.67° |
| 8" Dobsonian |   1200 mm    |  1.0° | 0.42° |
| 5" Maksutov  |   1500 mm    |  0.8° | 0.33° |

{{< /article-table >}}

The telescope that shows the most sky is the smallest one. Aperture isn't in the equation at all: with the same eyepiece,
a shorter focal length shows more sky, whatever the size of the mirror or lens.

{{< clear >}}

---

## How Much Sky Is That?

Degrees are hard to picture, so start with something you can go outside and look at. The two stars at the end of the Big
Dipper's bowl, Dubhe and Merak, are the "pointers" that lead you to Polaris. By eye they look like close neighbors. They're
5.4° apart, and none of the views in that table comes close to holding both. If you've ever aimed at something bright,
looked in, and seen nothing but black, this is why. You weren't off by much. You were looking through a very small window.

So before you go outside, it's worth checking whether your target will fit. Here are some favorites, with the 25 mm
eyepiece in the smallest and the largest of the four telescopes:

{{< article-table title="Will it fit? (25 mm eyepiece, 50° apparent field)" >}}

| Target | Width | 4" refractor (1.9°) | 8" Dobsonian (1.0°) |
| :----- | ----: | :------------------ | :------------------ |
| Ring Nebula (M57) | 0.02° | a tiny dot | still tiny: use more power |
| Hercules Cluster (M13) | 0.3° | lots of room | lots of room |
| Full Moon | 0.5° | room for nearly four | room for two |
| Orion Nebula (M42) | 1.4° | fits | the bright middle |
| Pleiades (M45) | 1.8° | just fits | about half at a time |
| Andromeda Galaxy (M31) | 3° | the middle two thirds | the middle third |

{{< /article-table >}}

These are catalog sizes. The faint outer parts of the Orion Nebula and the Andromeda Galaxy show up in photographs long before
they do at the eyepiece, so what you actually see of those two will be smaller.

The table also shows that more sky isn't always what you want. The Ring Nebula fits in anything, and what it needs is
magnification. A wide view is for finding things and for big targets; a narrow one is for looking closely at small ones.

{{< clear >}}

---

## When Lower Power Stops Helping

So to see more sky, use a longer eyepiece and lower the power. That works, up to a point.

{{< nbas-image src="fig-same-sky.webp" fullwidth="true"
caption="Three eyepieces in the 8-inch Dob, each with the largest ring a 1.25-inch barrel has room for. The power changes and the circle looks wider or narrower, but the patch of sky inside is the same. Moon: NASA's Scientific Visualization Studio."
alt="Three round views growing in size, a 40 mm eyepiece at 30x, a 32 mm at 38x and a 24 mm wide-field at 50x, each showing the Moon filling the same share of the circle and labeled 1.3 degrees of sky" >}}

Going from a 25 mm eyepiece to a 32 mm shows you more sky. Going from the 32 mm to a 40 mm, in the common 1.25-inch size,
doesn't. You get the same sky, only smaller, inside a narrower circle.

The reason is the ring again. It has to fit inside the eyepiece's barrel, and a 1.25-inch barrel has room for one about
27 mm wide. A 32 mm eyepiece with a 50° view already uses all of it, so the 40 mm has nothing left to add. A 24 mm wide-field eyepiece
uses all of it too, and shows the same sky at a higher power.

This is what the bigger 2-inch barrels are for. They have room for a ring about 46 mm across, and with it a lot more sky, if your
telescope has a 2-inch focuser.

For the 8-inch Dob, the limit with 1.25-inch eyepieces is about 1.3°. So the whole {{< article-link path="/articles/2027/01/acl-pleiades" title="Pleiades" >}} cluster won't fit, no matter which one
you buy, and neither will the whole Andromeda Galaxy. That's not a flaw. It's what a long focal length does, and it's a good reason to
keep a pair of binoculars nearby.

Is a wider eyepiece always better, then? Not always. The wide ones use more lenses, so they're bigger, heavier and more expensive, and the
weight can tip a small telescope out of balance. A Barlow works the other way, too: a 2× Barlow doubles the power, so it halves the sky you see.

{{< clear >}}

---

## Check It on the Sky

{{< nbas-callout kind="experiment" title="Try It Tonight" >}}
You can measure your true field with nothing but a watch. Pick a star close to the celestial equator; the
three stars of Orion's Belt are ideal, and in March they're well placed after dark. If your mount tracks, turn the tracking
off. Set one star just outside the edge of the view, so that it will drift through the middle, and time it from the moment it
appears to the moment it disappears.

The sky turns 1° every four minutes there, so **divide the minutes by 4** and you have your true field in degrees.
With the 25 mm eyepiece in the 8-inch Dob, it takes about four minutes. With the 10 mm, about a minute and 40
seconds.
{{< /nbas-callout >}}

If your answer is a little different from the calculator's, trust the star. The calculator uses the maker's round number, and
the star measures your actual eyepiece in your actual telescope. Do pick a star near the equator, though. The whole sky
turns around a point close to Polaris, so stars nearer to it move more slowly and would make your view seem wider than it is.

{{< clear >}}

---

## On a Smart Scope

On a smart scope, the camera chip does the ring's job. Light that misses it is lost in the same way. The only difference is
that the window is a rectangle, so there are two numbers, one for each side.

The arithmetic is the same as for the ring: divide the chip's size by the telescope's focal length, both in millimeters, and multiply by
57.3. Here's how a few smart scopes compare:

{{< article-table title="How much sky a smart scope sees" >}}

| Smart scope | Focal length | Chip | Field of view |
| :---------- | -----------: | ---: | ------------: |
| Seestar S50 | 250 mm | 5.6 × 3.2 mm | 1.3° × 0.7° |
| Seestar S50 Pro | 260 mm | 11.1 × 6.3 mm | 2.4° × 1.4° |
| Seestar S30 Pro | 160 mm | 11.1 × 6.3 mm | 4.0° × 2.2° |
| Celestron Origin Mark II | 335 mm | 7.7 × 4.4 mm | 1.3° × 0.75° |
| Unistellar eQuinox 2 | 450 mm | 5.9 × 4.5 mm | 0.75° × 0.6° |

{{< /article-table >}}

Look at the first two rows. The focal lengths are nearly the same, but the Pro's chip is twice as wide, so it sees nearly twice as much
sky each way. That's the wide-field eyepiece all over again: same telescope, bigger window. Now compare the second and
third rows. The chips are the same size, but the S30 Pro's focal length is shorter, and it sees more sky still. That's what
happens when you move one eyepiece to a shorter telescope.

The S30 Pro can hold the whole Andromeda Galaxy, which none of the eyepiece views in this article can. The original S50 can't quite fit the Pleiades.
But a wider field isn't automatically a better one. How much detail you get is a separate question, and it depends on the size of the
chip's pixels. The {{< article-link path="/articles/2026/12/smart-scope-xmas-gift" title="smart scope guide" >}} compares more models and
covers that side of it.

{{< nbas-callout kind="smart-scope" title="On a smart scope" >}}
The chip is your field stop, and you can't swap it for a bigger one. Your scope's field of view is fixed, and
the maker lists it in the specifications. If a target is wider than the frame, check whether your scope's app can build a mosaic from several frames.
{{< /nbas-callout >}}

{{< clear >}}

---

## Wrapping Up

A telescope always makes more image than you can see at once. The ring inside the eyepiece decides how much you get,
and the magnification decides how big it looks. Divide the eyepiece's apparent field by the magnification and you know how much
sky you'll see, before you ever go outside.

There's one catch. A wide view only helps if your eye can take it all in, and with some eyepieces, especially if you wear
glasses, it can't. That comes down to how close your eye has to get, which is the next thing to look at: *Eye Relief and Comfort*.
