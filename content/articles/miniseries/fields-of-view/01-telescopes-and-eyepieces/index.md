---
title: "How a Telescope and Eyepiece Work Together"
date: 2027-02-10
description: "A telescope is two instruments in a row: one forms an image of the sky, the other lets you look at it up close. Identify your scope and find its two key numbers."
byline: "Two instruments in a row: one makes the image, the other lets you look at it"
authors: ["bob-donahue"]
series: ["telescopes-and-observing", "getting-started"]
tags: ["aperture", "focal length"]
thumbnail: "thumbnail.webp"
banner: "banner.webp"
miniseries: "fields-of-view"
miniseries-sequence: 1
calculators: ["scope", "compare"]
---

## Introduction

{{< nbas-image src="banner.webp" fullwidth="true"
caption="Light enters the telescope, forms an image inside it, and the eyepiece lets you look at that image. Moon: NASA's Scientific Visualization Studio."
alt="Cutaway of a refractor telescope with light rays, and a round eyepiece view of the Moon" >}}

Point a telescope at the Moon and look through the eyepiece, and you might think you're seeing the
Moon itself, made bigger. You're not, quite. The big lens or mirror at the front of the telescope
gathers the Moon's light and brings it together into a small image of the Moon, formed in the air near
the back of the tube. It's a real image, made of the Moon's own light: if you could slip a scrap of
paper into exactly the right spot, the Moon would appear on it, small, sharp, and upside down.

The eyepiece is what you look at that image with. It's a magnifier, the same idea as a jeweler's
loupe held over a photograph. So a telescope is really two instruments in a row: one makes an image of
the sky, the other lets you look at it up close.

Keeping those two jobs apart makes a lot of things easier to understand: what the two numbers on your
telescope actually do, why there's a focus knob at all, and why a smart scope can do without an
eyepiece entirely and put a camera right where that image forms.

The first person to really take advantage of that image inside the tube, as far as we know, was looking at a
spider.

{{< clear >}}

---

## Identifying Your Telescope

### Three Common Layouts

Walk around any star party and you'll see telescopes of every size and color, but nearly all of
them come in one of three basic layouts. They differ in *how* they make that image inside the
tube: with a lens, with a mirror, or with a mirror whose light is folded back on itself. Once you
know where the light goes, you can tell them apart at a glance.

**The refractor** is the one everybody draws: a long, closed tube with a lens at the front. The
light goes straight down the tube and comes to a focus at the back, so that's where you look in.

{{< nbas-image src="fig-refractor.svg" fullwidth="true"
caption="A refractor: the lens at the front brings the light to a focus near the back, where the eyepiece sits. Not to scale."
alt="Cutaway of a refractor telescope showing the lens, tube, focuser and eyepiece" >}}

**The Newtonian reflector** turns that around. The front of the tube is open, and the work is done
by a curved mirror at the *bottom*. The mirror sends the light back up the tube, and just before it
comes to a focus, a small flat mirror near the top turns it out through the side. So on a
Newtonian you look in near the *top* of the tube, from the side, which surprises a lot of people the
first time. A **Dobsonian** is a Newtonian sitting on a simple rocking base: the same optics, with
a mount you push around by hand.

{{< nbas-image src="fig-newtonian.svg" fullwidth="true"
caption="A Newtonian: the main mirror at the bottom focuses the light; a small flat mirror sends it out the side to the eyepiece. Not to scale."
alt="Cutaway of a Newtonian reflector showing the main mirror, small diagonal mirror and eyepiece" >}}

**The Cassegrain** is the short, stubby one with glass across the front. Schmidt-Cassegrains and
Maksutovs are the common kinds. Here the light makes a round trip: down the tube to the main mirror
at the back, back up to a small mirror on the front glass, and back down again through a hole in the
middle of the main mirror, to where you look in at the back. Folding the light like that is how a
short tube can hold a long focal length: the 5-inch Maksutov in the table below has a longer focal
length than the 8-inch Dob.

{{< nbas-image src="fig-cassegrain.svg" fullwidth="true"
caption="A Cassegrain: the light is folded twice, off the main mirror and then the small mirror, and comes out through a hole in the back. Not to scale."
alt="Cutaway of a Schmidt-Cassegrain telescope showing the corrector plate, small mirror, main mirror and eyepiece" >}}

### Where to Find Your Numbers

Whatever the layout, two numbers describe the telescope. The **aperture** is the width of the main
lens or mirror: it's the "4-inch" in "4-inch refractor" and the "8" in "8-inch Dob." The **focal
length** is how far behind the lens or mirror the image forms (for a Cassegrain, the length the
light path *would* have if you unfolded it). Both are usually given in millimeters, and you'll find
them in the manual and on the maker's product page.

If you don't have a telescope yet, or yours is still in the box, here are four typical beginner
telescopes. These are middle-of-the-pack values from a survey of popular models, and we'll use them
as working examples throughout the miniseries:

| Telescope | Aperture | Focal length |
|---|---|---|
| 4-inch refractor | 100 mm | 660 mm |
| 6-inch reflector | 150 mm | 750 mm |
| 8-inch Dobsonian | 200 mm | 1200 mm |
| 5-inch Maksutov-Cassegrain | 127 mm | 1500 mm |

What do those two numbers actually *do*? That's coming up, right after a short detour into history.

{{< clear >}}

---

## The Telescope Makes an Image

### The Image Is Really There

It wasn't obvious at first that there was anything inside a telescope to use. Galileo's telescopes had a
*concave* eyepiece, one that catches the light before it
comes together. The view was the right way up, but there was no image formed anywhere inside, and the
view was narrow: his best surviving telescope shows about 15 arcminutes, half the width of the Moon.

In 1611 Johannes Kepler described a different arrangement: let the light come all the way to a focus
first, then look at that image with a *convex* eyepiece. The view is much wider, but upside down,
because the light crosses over on its way to the focus.

Around 1640, an English astronomer named William Gascoigne was experimenting with Kepler's
arrangement, working with the Sun, when he noticed something odd. A spider had left a thread inside
the open case of his instrument, and it showed up perfectly sharp in the view.

That was the clue. Anything sitting exactly where the telescope forms its image is seen as sharply as
the sky itself, as if it were *on* the sky. In a letter to the mathematician William Oughtred, Gascoigne
describes putting a thread there on purpose, joining his two lenses, and finding on the next night
that it was remarkably accurate for marking the position of a small star. A thread at the focus was
a pointer you could lay on the sky. It's the ancestor of the crosshair, of the reticle eyepiece, and
of the camera sensor in a smart scope, which sits in exactly the same place.

That place has a name. The image lies in one flat layer called the **focal plane**, and its distance
behind the lens or mirror is the telescope's **focal length**. Everything in this miniseries happens
there or because of it: the eyepiece looks at the focal plane, and a camera puts its sensor in it.

{{< nbas-callout kind="safety" title="Never point a telescope at the Sun" >}}
The same focus that makes a small image of the Moon makes a small, concentrated image of the Sun. Without a proper solar filter
covering the *front* of the telescope, it can blind you instantly and can set things on fire at the
focal plane. This includes the small finder scope on the side.
{{< /nbas-callout >}}

### Why Everything Is Upside Down

Because the light crosses over on its way to the focus, the image is upside down (turned all the
way around). The eyepiece doesn't fix that, and most astronomers don't bother: there's no "up" in space. If your refractor or
Cassegrain has a **star diagonal** (the angled piece the eyepiece plugs into), the view is
right way up but flipped left to right, like a mirror.


{{< clear >}}

---

## Two Numbers, Two Jobs

{{< nbas-image src="fig-two-jobs.svg" fullwidth="true"
caption="Left: the same aperture with twice the focal length gives a Moon image twice as wide, but the same light is spread over four times the area. Right: twice the aperture with the same focal length gives the same-size image with four times the light. Not to scale."
alt="Two pairs of simple refractors comparing focal length and aperture, with the Moon's image drawn at each focus" >}}

### Aperture: How Much Light

Think of a telescope as a bucket set out in the rain. Starlight falls on the ground at the same rate
everywhere; what matters is how wide a bucket you hold out to catch it. Your eye's bucket is its pupil,
which opens to about 7 mm across in the dark when you're young, and less as you get older. A telescope's
bucket is its aperture.

The catch is that the bucket's *area* is what counts, and area goes up with the square of the width.
Twice the aperture catches four times the light. So the 8-inch Dob's 200 mm mirror, about 29 times
wider than your pupil, gathers about 800 times as much light as your eye. That is the whole reason
you can see faint galaxies and nebulas through a telescope that are invisible without one.

{{< nbas-callout kind="exercise" title="Try it Out: Compare Two Telescopes" >}}
How much more light does one telescope collect than another? Enter both apertures, in any units
as long as they're the same.
{{< fov-calc show="compare" >}}
{{< /nbas-callout >}}

### Focal Length: How Big the Image Is

Aperture says nothing about how *big* the image is. That's the focal length's job. The farther behind
the lens or mirror the image forms, the larger it is, in direct proportion: double the focal length
and the image is twice as wide.

The Moon makes a handy yardstick. It's about half a degree across, which works out to an image about
1 mm wide for every 110 mm of focal length:

{{< nbas-equation caption="Approximate size of the Moon's image at the focal plane" >}}
\text{Moon image} \approx \frac{\text{focal length}}{110}
{{< /nbas-equation >}}

So the 8-inch Dob (1200 mm) makes a Moon image about 11 mm across, and the 5-inch Maksutov (1500 mm) about 14 mm. A smart scope like the ZWO Seestar S50, with a
250 mm focal length, makes one only about 2.2 mm across. That sounds hopeless until you see what it
lands on, which is in the smart-scope section below.

Notice what the figure above is really saying: the two numbers are independent. A wider aperture
doesn't make the image bigger, just brighter, and a longer focal length doesn't gather more light,
it just spreads the same light over a bigger image. Every telescope is some mix of the two.

### Focal Ratio

Divide the focal length by the aperture and you get the **focal ratio**, written like
"f/6" for the 8-inch Dob (1200 ÷ 200). Photographers call low numbers "fast." For now it's just a
handy way to describe a telescope's shape.

{{< nbas-callout kind="exercise" title="Try it Out" >}}
So what are the values for YOUR telescope? Enter its aperture and focal length (or pick one of
the examples).
{{< fov-calc >}}
{{< /nbas-callout >}}

{{< clear >}}

---

## Why You Have to Focus

If the image always forms at the focal plane, why is there a focus knob at all?

{{< nbas-image src="fig-focus.svg" fullwidth="true"
caption="In a refractor like this one, the telescope's image stays put. Focusing slides the eyepiece until its own focal point lands on that image; only then is a star a sharp point. Not to scale."
alt="Three views of a refractor's focuser: racked in too far, in focus, and racked out too far, with what the eye sees in each" >}}

Because the eyepiece, the magnifier you look at the image with, has a focal point of its own, and
for a sharp view that point has to sit exactly on the telescope's image. In a refractor or a
Newtonian, the image itself doesn't move. What the focus knob does is slide the eyepiece in or out
until the two line up. A star that looks like a fuzzy disc snaps down to a point.

So the real question is why that spot ever changes, and there are a few everyday reasons. Swap one
eyepiece for another and you'll usually have to touch up the focus, because each one's focal point
sits at a slightly different depth (sets sold as *parfocal* are made so they all match). Add a star
diagonal, the angled piece many refractor and Cassegrain owners use for comfort, and the light path
gets longer, so the eyepiece has to move in to make up for it. And hand the telescope to a friend: if
one of you is nearsighted and the other farsighted, each of you will refocus. That's also why you can
usually take your glasses off at the eyepiece, as long as the problem is near- or farsightedness;
astigmatism is different, and refocusing can't correct it.

Cassegrains often do it the other way around. On every Celestron Schmidt-Cassegrain, and on some
Maksutovs, the focus knob slides the main mirror back and forth, which moves the image itself to
where the eyepiece is.

{{< clear >}}

---

## On a Smart Scope

{{< nbas-image src="fig-smart-scope.svg" fullwidth="true"
caption="A smart scope puts a camera sensor where the telescope's image forms. Different makers use different light paths inside; this is the simplest case. Not to scale."
alt="Two refractor cutaways: one with an eyepiece and eye, one with a camera sensor at the focus sending the picture to a phone" >}}

A smart scope is still a telescope: a lens or mirror that collects light and forms an image at
the focal plane. What's different is what sits there. Instead of an eyepiece and your eye, there's
a camera sensor, and the picture goes to your phone or tablet. Even focusing is done by a small
motor rather than your hand on a knob.

The two numbers still do the same jobs. Take the ZWO Seestar S50: a 50 mm aperture and a 250 mm
focal length (f/5).

- **Aperture:** 50 mm collects about 50 times the light of a 7 mm pupil. That's a big step up from
  your eye, but the 8-inch Dob, with four times the aperture, collects 16 times more again.
- **Focal length:** 250 mm makes a Moon image only about 2.2 mm across, a fifth the size of the
  8-inch Dob's. On its own that number means nothing. What matters is what it lands on.

The Seestar's camera chip is tiny: about 5.6 by 3.2 mm, smaller than a fingernail, with 1920 by 1080
pixels, each about 3 thousandths of a millimeter (2.9 µm) across. So the 2.2 mm Moon covers about
two thirds of the chip's short side and spans about 750 pixels. That's a whole Moon in one frame,
with sky around it, and enough pixels to show the big craters and seas.

Put the 8-inch Dob's 11 mm Moon on the same chip and it wouldn't fit: it's about twice as wide as
the chip's long side. The focal length and the chip size work as a pair, and that pairing (how much
sky a sensor sees) is a topic for later in the series.

So how does a 50 mm telescope show galaxies at all? The camera keeps adding up light over many
exposures, for minutes at a time, which your eye can't.

{{< nbas-callout kind="smart-scope" title="On a Smart Scope" >}}
Everything in this article applies to your smart scope: find its aperture and focal length,
and try them in the calculator. The only part it skips is the eyepiece: its camera sensor sits
right where the image forms.
{{< /nbas-callout >}}

{{< clear >}}

---

## Wrapping Up

A telescope makes an image; an eyepiece lets you look at it. Aperture decides how much light
goes into that image, and focal length decides how big the image is. Next time, in
{{< article-link path="/articles/miniseries/fields-of-view/02-magnification" title="Magnification and the Barlow Lens" >}}, we'll put an eyepiece in and work out the magnification, 
and see what a Barlow lens does to it.

