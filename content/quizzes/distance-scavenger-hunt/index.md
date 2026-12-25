---
title: "Distance Scavenger Hunt"
date: 2027-03-17
series: ["astronomy-quiz"]
knowledgetopics: ["quizzes"]
level: "intermediate"
description: "Fourteen figures from our Measuring Astronomical Distances miniseries, one from each article, and one question about each: what is the picture really telling you?"
byline: "Fourteen figures, fourteen clues: can you read the map?"
banner: "banner.webp"
thumbnail: "thumbnail.webp"
# DRAFT v1 (Claude, 2026-12-25): new questions for Q2, Q3, Q4 and Q5; Q10 reworded.
# One question per article, in series order. Each correct answer links to its article.
# date is a placeholder; it must be after 2027-03-08, when the last article goes live.
# Still needed: banner.webp and thumbnail.webp.
quiz:
  renderer: "text-choice"
  passing_score: 70
  questions:

    # Q1 — from "Measuring Distance" (4 options) — correct at position 1
    - id: 1
      image: "fig-planets-between-earth-moon-dark.webp"
      text: >-
        Lined up like this, the planets fit between Earth and the Moon
        only if the Moon is at least 396,000 km away. Its real distance
        runs from about 363,300 km to 405,500 km, and averages
        384,400 km. When would the planets actually fit?
      answers:
        - text: >-
            Only when the Moon is near its farthest point (apogee).
          correct: true
          explanation: >-
            Lined up like this, the planets fit only if the Moon is at
            least 396,000 km away. On average it's 384,400 km away, which
            is too close. Near apogee it gets out to about 405,500 km,
            and then there's room. More in
            [Measuring Distance](/articles/2026/10/measuring-distance/).
        - text: >-
            On any night at all.
          correct: false
          explanation: >-
            At its average distance of 384,400 km, the Moon would already
            be about 12,000 km too close.
        - text: >-
            Only when the Moon is near its closest point (perigee).
          correct: false
          explanation: >-
            That's when there's the least room: about 363,300 km.
        - text: >-
            Never. Jupiter and Saturn take up too much room.
          correct: false
          explanation: >-
            They take up about two-thirds of the space, but at apogee
            everything still squeezes in.

    # Q2 — from "Distance at Solar System Scale" (4 options) — correct at position 3
    - id: 2
      image: "fig-mars-light-time-histogram.webp"
      text: >-
        This chart shows how long light takes to get from Earth to Mars,
        and how much of the time each delay happens. The dashed line is
        the light time to the Sun. About how much of the time is Mars
        farther from us than the Sun is?
      answers:
        - text: >-
            About one-fifth of the time.
          correct: false
          explanation: >-
            That's the share to the left of the dashed line, when Mars is
            closer to us than the Sun is.
        - text: >-
            About half the time.
          correct: false
          explanation: >-
            Compare the bars on each side of the dashed line: there's far
            more on the right.
        - text: >-
            About four-fifths of the time.
          correct: true
          explanation: >-
            Mars makes its close visits only briefly, around opposition.
            Most of the time it's a long way off, and the most common
            delay is 19 to 20 minutes. More in [Distance at Solar System
            Scale](/articles/2026/10/distance-at-solar-system-scale/).
        - text: >-
            All the time.
          correct: false
          explanation: >-
            Mars does come closer than the Sun: those are the bars to the
            left of the dashed line.

    # Q3 — from "The Speed of Light" (4 options) — correct at position 2
    - id: 3
      image: "fig-galileo-lanterns-top.webp"
      text: >-
        Galileo's idea for timing light: A uncovers a lantern, B answers
        with another, and A times the wait. But a quick human reaction
        takes about a fifth of a second. How far apart would the hills
        have to be for light's round trip to take that long?
      answers:
        - text: >-
            About 30 km: two mountaintops on a clear night.
          correct: false
          explanation: >-
            Light makes that round trip in about 0.0002 seconds, still a
            thousand times too quick.
        - text: >-
            About 30,000 km: more than twice the width of the Earth.
          correct: true
          explanation: >-
            Over a mile, Galileo was really timing his assistant. The idea
            wasn't wrong; the planet just wasn't big enough. More in [The
            Speed of Light](/articles/2026/11/the-speed-of-light/).
        - text: >-
            About 4,000 km: one side of the United States to the other.
          correct: false
          explanation: >-
            Light makes that round trip in less than a thirtieth of a
            second. You'd need hills several times farther apart.
        - text: >-
            About 384,000 km: from here to the Moon.
          correct: false
          explanation: >-
            That's more than enough. Light's round trip to the Moon takes
            about 2.6 seconds, which you could time with a stopwatch.

    # Q4 — from "Measuring the Astronomical Unit" (4 options) — correct at position 4
    - id: 4
      image: "fig-aristarchus-sky.webp"
      text: >-
        Aristarchus used the angle between the half Moon and the Sun to
        work out how much farther away the Sun is. He took the angle to be
        87°; it's really 89°51′. That put the Sun about 20 times too
        close. Why did such a small error matter so much?
      answers:
        - text: >-
            His geometry was wrong.
          correct: false
          explanation: >-
            His geometry was flawless. The trouble was the angle he fed
            into it.
        - text: >-
            The Sun is much bigger than he thought.
          correct: false
          explanation: >-
            The Sun's size doesn't come into it. The method uses only the
            shape of the triangle made by the Sun, Moon and Earth.
        - text: >-
            He should have made the measurement from two places at once.
          correct: false
          explanation: >-
            That's how you measure parallax. This method needs only one
            observer and one angle.
        - text: >-
            So close to 90°, a tiny change in the angle means a huge
            change in the distance.
          correct: true
          explanation: >-
            The triangle is extremely long and thin. At 87° the Sun is
            about 19 times as far as the Moon; at 89°51′ it's about 389
            times; at exactly 90° it would be infinitely far away. More in
            [Measuring the Astronomical
            Unit](/articles/2026/11/measuring-the-astronomical-unit/).

    # Q5 — from "Parallax" (4 options) — correct at position 2
    - id: 5
      image: "fig-parallax-ellipses-trio.webp"
      text: >-
        As Earth goes around the Sun, each nearby star seems to trace a
        small ellipse on the sky every year. Where would a star have to be
        for its ellipse to flatten into a straight line, back and forth?
      answers:
        - text: >-
            Directly above or below the plane of Earth's orbit.
          correct: false
          explanation: >-
            There we'd see the motion face-on, and the star would trace a
            circle. Vega, well above the plane, comes closest of these
            three.
        - text: >-
            In the same plane as Earth's orbit (on the ecliptic).
          correct: true
          explanation: >-
            The ellipse is a copy of Earth's orbit. From within that plane
            the orbit is edge-on, so the star just slides back and forth.
            Regulus, less than half a degree from the ecliptic, comes very
            close. More in [Parallax](/articles/2026/12/parallax/).
        - text: >-
            Extremely far away.
          correct: false
          explanation: >-
            Distance changes the size of the ellipse, not its shape.
        - text: >-
            Directly above Earth's equator.
          correct: false
          explanation: >-
            What matters is the plane of Earth's orbit around the Sun, and
            the equator is tilted about 23° to that.

    # Q6 — from "Parsecs vs. Light Years" (4 options) — correct at position 2
    - id: 6
      image: "fig-parsec-geometry.webp"
      text: >-
        A star at 1 parsec has a parallax of 1 arcsecond. Another star has
        a parallax of half an arcsecond. How far away is it?
      answers:
        - text: >-
            Half a parsec
          correct: false
          explanation: >-
            A closer star would have a bigger angle, not a smaller one.
        - text: >-
            2 parsecs
          correct: true
          explanation: >-
            Half the angle means twice the distance: about 6.5
            light-years. That's why astronomers like the parsec: you just
            divide 1 by the parallax. More in [Parsecs vs. Light
            Years](/articles/2026/12/parsecs-vs.-light-years/).
        - text: >-
            4 parsecs
          correct: false
          explanation: >-
            Brightness falls off with the square of the distance, but a
            small angle simply halves when the distance doubles.
        - text: >-
            You can't tell without knowing the star's brightness.
          correct: false
          explanation: >-
            Parallax is pure geometry. That's why it's the foundation of
            the whole ladder.

    # Q7 — from "Building the Distance Ladder" (4 options) — correct at position 4
    - id: 7
      image: "fig-moving-cluster.webp"
      text: >-
        The stars of the Hyades travel through space together on nearly
        parallel paths. So why do their paths on the sky seem to meet at a
        point?
      answers:
        - text: >-
            The cluster is collapsing, and that's where its stars will
            collide.
          correct: false
          explanation: >-
            The stars aren't falling together. They only look as if they
            are from where we stand.
        - text: >-
            The gravity of something at that point is pulling them in.
          correct: false
          explanation: >-
            Nothing there is doing the pulling. The meeting point is a
            direction, not a place.
        - text: >-
            They're all on their way to Betelgeuse.
          correct: false
          explanation: >-
            Betelgeuse is marked only as a landmark. It just lies in
            roughly the same direction.
        - text: >-
            Perspective, like railroad tracks that seem to meet at the
            horizon.
          correct: true
          explanation: >-
            The point where they seem to meet shows which way the cluster
            is heading, and that is the key to working out its distance.
            More in [Building the Distance
            Ladder](/articles/2026/12/building-the-distance-ladder/).

    # Q8 — from "Distance at Galactic Scale" (4 options) — correct at position 1
    - id: 8
      image: "fig-globulars.webp"
      text: >-
        The gold dots are globular clusters, which swarm around the center
        of the Milky Way. If the Sun sat at the center of the Galaxy, how
        would this map look?
      answers:
        - text: >-
            The dots would be scattered about evenly in every direction.
          correct: true
          explanation: >-
            From the middle of the swarm, you'd see clusters all around
            you. The lopsided map we really see is how Harlow Shapley
            worked out that we live far from the center. More in [Distance
            at Galactic
            Scale](/articles/2027/01/distance-at-galactic-scale/).
        - text: >-
            The dots would all line up along the dashed line.
          correct: false
          explanation: >-
            The dashed line is the plane of the Galaxy, but globular
            clusters swarm well above and below it.
        - text: >-
            The map would look just the same.
          correct: false
          explanation: >-
            The crowding is there because we see the swarm from off to one
            side.
        - text: >-
            The dots would crowd toward the anticenter instead.
          correct: false
          explanation: >-
            From the center, there wouldn't be an anticenter: every
            direction points outward.

    # Q9 — from "A Tour of the Milky Way Galaxy" (4 options) — correct at position 1
    - id: 9
      image: "fig-naked-eye-distances.webp"
      text: >-
        The curve shows what share of the stars you can see by eye lie
        within a given distance. About what share are within 10 parsecs
        (33 light-years)?
      answers:
        - text: >-
            About 1%
          correct: true
          explanation: >-
            At 10 parsecs the curve has barely left the floor. Most of our
            nearest neighbors are too faint to see, and most of the stars
            we do see are much farther away. More in [A Tour of the Milky
            Way
            Galaxy](/articles/2027/01/a-tour-of-the-milky-way-galaxy/).
        - text: >-
            About 10%
          correct: false
          explanation: >-
            The curve doesn't reach 10% until a few times farther out than
            that.
        - text: >-
            About 25%
          correct: false
          explanation: >-
            The curve crosses 25% near 60 parsecs.
        - text: >-
            About half
          correct: false
          explanation: >-
            Half is about right for 100 parsecs, ten times farther out.

    # Q10 — from "The Local Group: A Distance That Changed the Universe" (4 options) — correct at position 3
    - id: 10
      image: "fig-velocity-distance.webp"
      text: >-
        Look at the galaxies about 0.4 Mpc from the middle of the Local
        Group. Some are approaching and some are receding, at up to about
        200 km/s. What does that tell you?
      answers:
        - text: >-
            Their distances must be wrong.
          correct: false
          explanation: >-
            The distances were measured on their own, without using the
            velocities.
        - text: >-
            The universe isn't expanding.
          correct: false
          explanation: >-
            It is, but over such a short distance the effect is small, and
            the galaxies' own motions swamp it.
        - text: >-
            Within the group, a galaxy's velocity isn't a guide to its
            distance.
          correct: true
          explanation: >-
            The group is held together by gravity, so its galaxies fall
            together and swing around one another. Velocity becomes a
            useful ruler only much farther out. More in [The Local Group:
            A Distance That Changed the
            Universe](/articles/2027/01/the-local-group-a-distance-that-changed-the-universe/).
        - text: >-
            The approaching galaxies are about to hit us.
          correct: false
          explanation: >-
            These velocities show only the motion along our line of sight,
            compared with the group as a whole. They don't show anything
            heading straight for us.

    # Q11 — from "Extending the Ladder: Beyond the Cepheids" (4 options) — correct at position 4
    - id: 11
      image: "fig-ladder-reach.webp"
      text: >-
        You want the distance to a spiral galaxy about 100 Mpc away, and
        no supernova has ever been seen in it. Which rung of the ladder
        should you use?
      answers:
        - text: >-
            Parallax
          correct: false
          explanation: >-
            Parallax runs out inside our own Galaxy.
        - text: >-
            Cepheids
          correct: false
          explanation: >-
            Even with the Hubble Space Telescope, Cepheids reach only
            about 50 Mpc.
        - text: >-
            The red giant tip
          correct: false
          explanation: >-
            Even with the Webb telescope, its bar stops well short of 100
            Mpc.
        - text: >-
            Tully–Fisher
          correct: true
          explanation: >-
            It reaches about 200 Mpc today, and all it needs is the
            galaxy's spin. A Type Ia supernova would reach too, but you
            can't schedule one. More in [Extending the Ladder: Beyond the
            Cepheids](/articles/2027/02/extending-the-ladder-beyond-the-cepheids/).

    # Q12 — from "Beyond the Local Group: The Universe in Megaparsecs" (3 options) — correct at position 2
    - id: 12
      image: "fig-nearby-map-crop.webp"
      text: >-
        This map of galaxies has us at the blue cross, and its distances
        come from redshift. The Coma Cluster (B) shows up as a long spike
        pointing straight at us. Why?
      answers:
        - text: >-
            Coma really is a long chain of galaxies aimed at us.
          correct: false
          explanation: >-
            It would be quite a coincidence for it to point exactly at us.
            A spike like that is a clue that the map is misleading us.
        - text: >-
            Its galaxies' own motions make their redshift distances come
            out wrong.
          correct: true
          explanation: >-
            Galaxies in a rich cluster move fast. Those moving away from
            us get placed too far, those moving toward us too near, and a
            round cluster is stretched along our line of sight. More in
            [Beyond the Local Group: The Universe in
            Megaparsecs](/articles/2027/02/beyond-the-local-group-the-universe-in-megaparsecs/).
        - text: >-
            Dust in the Milky Way hides the galaxies on either side of it.
          correct: false
          explanation: >-
            The Milky Way does hide part of the map, but that's the pair
            of shaded wedges, left and right.

    # Q13 — from "Velocities and the Hubble Tension" (4 options) — correct at position 4
    - id: 13
      image: "fig-hubble-1929-today.webp"
      text: >-
        The open circles are the galaxies Edwin Hubble plotted in 1929;
        the gold dots are the same galaxies today. Every arrow runs
        sideways, never up or down. What does that tell you?
      answers:
        - text: >-
            The galaxies have moved that far since 1929.
          correct: false
          explanation: >-
            Even at 1,000 km/s, a galaxy covers only about a tenth of a
            parsec in a century. The arrows are millions of parsecs long.
        - text: >-
            Hubble's velocities were wrong.
          correct: false
          explanation: >-
            Velocity is the vertical axis, so fixing it would move the
            points up or down.
        - text: >-
            The galaxies have sped up since 1929.
          correct: false
          explanation: >-
            That would move the points up, and none of them move up.
        - text: >-
            The velocities were fine, but the distances were much too
            small.
          correct: true
          explanation: >-
            The same velocities still work today. The galaxies are about
            seven times farther away than Hubble thought, so his slope of
            500 drops to about 70. More in [Velocities and the Hubble
            Tension](/articles/2027/02/velocities-and-the-hubble-tension/).

    # Q14 — from "How Far Can We See?" (4 options) — correct at position 2
    - id: 14
      image: "fig-distance-vs-redshift.webp"
      text: >-
        The quasar on this chart is 27.5 billion light-years away, yet its
        light has been traveling for only 12.9 billion years. How can that
        be?
      answers:
        - text: >-
            Its light went faster than light normally does.
          correct: false
          explanation: >-
            Light always passes through the space around it at the same
            speed.
        - text: >-
            Space kept stretching while the light was on its way.
          correct: true
          explanation: >-
            The light set out when the quasar was only about 4 billion
            light-years from here. The quasar has been carried much
            farther off since then. More in [How Far Can We
            See?](/articles/2027/03/how-far-can-we-see/).
        - text: >-
            The quasar is older than the universe.
          correct: false
          explanation: >-
            Nothing on the chart is: every travel time stays below the
            dotted line at 13.8 billion years.
        - text: >-
            One of the two numbers must be a mistake.
          correct: false
          explanation: >-
            Both are right. They answer different questions: how long the
            trip took, and how far away the quasar is now.

---
{{< quiz >}}

## Image Credits

All figures are by NBAS, from the Measuring Astronomical Distances miniseries.
Star data: Hipparcos, via the HYG database v4.1 (CC BY-SA 4.0). Globular clusters:
W. E. Harris, catalog of Milky Way globular clusters. Local Group: McConnachie (2012,
updated 2021). Galaxy map: CfA Redshift Catalog (Huchra et al.), via NASA's HEASARC.
