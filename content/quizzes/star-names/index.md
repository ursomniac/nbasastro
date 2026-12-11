---
title: "What's in a Star's Name?"
date: 2027-02-17
series: ["astronomy-quiz"]
knowledgetopics: ["quizzes"]
level: "intermediate"
description: "Twelve questions on where star names come from: a joke hidden in Delphinus, an astronaut's middle name, a navel that isn't where you'd expect, and a bright star that still has no official name."
byline: "The stories behind the names of the stars!"
banner: "banner.webp"
thumbnail: "thumbnail.webp"
# DRAFT v0 (2026-12-10). Fact pass 1 done (see claude/qsn-fact-pass-1.md). One open item: confirm zeta Oph (Q3) is still without an IAU name
# on the quiz date (IAU Catalog of Star Names: https://www.iau.org/Iau/Science/What-we-do/Star-Names.aspx). Bob sets the level.
# Visuals (Tier A, code-drawn from BSC5; sources in ARCHIVE/2027/02/star-names/): charts for Q1 (Delphinus, both stars ringed), Q2 (Cassiopeia W),
# Q5 (Pegasus square + Alpheratz), Q8 (Alphard in a sparse Hydra field), Q11 (Orion, Rigel). Stars are ringed, never labeled. Other questions text-only.
# Still needed: banner.webp and a square 600x600 thumbnail.webp.
quiz:
  renderer: "text-choice"
  passing_score: 70
  questions:

    # Q1 — Rotanev and Sualocin (4 options) — correct at position 2
    - id: 1
      image: "fig-delphinus.webp"
      text: >-
        The two brightest stars of the little constellation Delphinus are
        named Sualocin and Rotanev. Where did those odd names come from?
      answers:
        - text: >-
            Arabic phrases meaning "the dolphin's eye" and "the dolphin's fin."
          correct: false
          explanation: >-
            Most bright-star names are Arabic, but these two are not. They
            first appeared in print in 1814.
        - text: >-
            A Latinized human name, spelled backwards.
          correct: true
          explanation: >-
            They first appeared in the Palermo star catalogue of 1814. Read
            backwards they spell Nicolaus Venator, the Latin form of Niccolò
            Cacciatore, the assistant (and later successor) of the
            catalogue's author, Giuseppe Piazzi. Venator and cacciatore both
            mean "hunter." The English astronomer T. W. Webb worked out the
            joke decades later, long after the catalogue appeared. Whoever
            made it, it stuck, and the IAU adopted both names in 2016.
        - text: >-
            Names of two of Piazzi's telescopes.
          correct: false
          explanation: >-
            No. The names are a person's name written in reverse.
        - text: >-
            Chinese names transliterated by Jesuit astronomers.
          correct: false
          explanation: >-
            No. The reversal hides in plain sight once you know to look.

    # Q2 — Navi (4 options) — correct at position 4
    - id: 2
      image: "fig-cassiopeia.webp"
      text: >-
        The star at the middle of Cassiopeia's "W" is informally called
        Navi. What is that name?
      answers:
        - text: >-
            Arabic for "navel."
          correct: false
          explanation: >-
            A navel does turn up in a star name (see the Alpheratz question
            below), but not here.
        - text: >-
            A Chinese name for a charioteer's whip.
          correct: false
          explanation: >-
            Close in spirit. The old Chinese name for this star is
            Tsih ("the whip"), but Navi is not a Chinese name.
        - text: >-
            An abbreviation for "navigation star."
          correct: false
          explanation: >-
            It was used for navigation, but the name is a joke, not an
            abbreviation.
        - text: >-
            Astronaut Gus Grissom's middle name, Ivan, spelled backwards.
          correct: true
          explanation: >-
            The Apollo 1 crew gave nicknames to three navigation stars in
            1967, and each is a name spelled in reverse: Navi (Ivan) for
            Grissom, Regor (Roger) for Chaffee, and Dnoces ("second," for
            Ed White II). After the Apollo 1 fire, NASA kept the names on
            its charts.

    # Q3 — bright star with no IAU name (4 options) — correct at position 3
    - id: 3
      image: "fig-question-mark.webp"
      text: >-
        As of this writing, which of these bright stars (all brighter than
        magnitude 3) still has no official IAU-approved proper name?
      answers:
        - text: >-
            γ Cassiopeiae, the middle star of the "W"
          correct: false
          explanation: >-
            It would have been a good answer until late 2025. The IAU
            approved the name Tiansi for it on 13 November 2025 (an old
            Chinese name). Before that, its only name was the informal
            Navi.
        - text: >-
            ζ Herculis, in the Keystone of Hercules
          correct: false
          explanation: >-
            It has an official name, Tianji, adopted in 2026 from an old
            Chinese asterism name. Official names are still being added.
        - text: >-
            ζ Ophiuchi
          correct: true
          explanation: >-
            At magnitude 2.6 it is bright enough to be a naked-eye
            landmark, yet it has no approved name, which is odd for a star
            this bright. It is also a runaway star, moving through space
            fast enough to push a bow shock ahead of it.
        - text: >-
            Mizar, in the Big Dipper's handle
          correct: false
          explanation: >-
            Mizar has an official name, and a famous companion, Alcor.

    # Q4 — Betelgeuse (4 options) — correct at position 1
    - id: 4
      image: "fig-orion-betelgeuse.webp"
      text: >-
        Betelgeuse, the ringed star, is often said to mean "armpit of the
        central one." Name scholars think the first word of the Arabic
        was misread. What did it most likely say?
      answers:
        - text: >-
            "Hand"
          correct: true
          explanation: >-
            The Arabic is read as yad al-jawza' ("hand of al-Jawza'," a
            name for the figure we call Orion, often glossed "the central
            one"). In medieval transcription the first letter, written
            with two dots, was misread as a letter with one dot, giving
            "bet." Later scholars then took that syllable to mean
            "armpit." Kunitzsch's 1959 study is the source for the
            correction.
        - text: >-
            "Shoulder"
          correct: false
          explanation: >-
            The star does mark Orion's shoulder, but that isn't what the
            name says.
        - text: >-
            "Elbow"
          correct: false
          explanation: >-
            A reasonable guess for a body-part name, but not what the
            Arabic says.
        - text: >-
            "Sword"
          correct: false
          explanation: >-
            Orion's sword hangs far from this star, and it isn't in the
            name.

    # Q5 — Alpheratz (4 options) — correct at position 3
    - id: 5
      image: "fig-pegasus-square.webp"
      text: >-
        Alpheratz comes from an Arabic phrase meaning "the horse's navel."
        So why is it the brightest star of Andromeda, not Pegasus?
      answers:
        - text: >-
            It was misidentified by medieval astronomers.
          correct: false
          explanation: >-
            No mistake. The ancients simply drew the figures to share it.
        - text: >-
            It moved. Its proper motion carried it out of Pegasus.
          correct: false
          explanation: >-
            Its motion is far too small for that.
        - text: >-
            It used to be shared between both figures, until the boundaries were fixed.
          correct: true
          explanation: >-
            Ptolemy treated it as shared, and Bayer gave it two Bayer
            designations: α Andromedae and δ Pegasi. When the IAU fixed
            the constellation boundaries (published 1930), the star fell on
            the Andromeda side, and the Pegasus designation faded from use.
            It still marks a corner of the Great Square of Pegasus.
        - text: >-
            Pegasus was renamed after the star was named.
          correct: false
          explanation: >-
            Pegasus is much older than the star's current name.

    # Q6 — Antares (4 options) — correct at position 4
    - id: 6
      image: "fig-scorpius-antares.webp"
      text: >-
        The name Antares means, roughly, "rival of Mars." Why?
      answers:
        - text: >-
            It sits near Mars in the same constellation every year.
          correct: false
          explanation: >-
            Mars passes through the zodiac, but it isn't always near
            Antares.
        - text: >-
            It was once thought to be a second planet.
          correct: false
          explanation: >-
            The name is about appearance, not about being mistaken for a
            planet.
        - text: >-
            It is the same brightness as Mars.
          correct: false
          explanation: >-
            Mars varies a lot in brightness, and the name isn't about
            that.
        - text: >-
            Its red color rivals the red planet.
          correct: true
          explanation: >-
            The Greek name Antares means "rival of Ares" (Mars). It
            appears already in Ptolemy's Almagest.

    # Q7 — Deneb / Denebola (4 options) — correct at position 2
    - id: 7
      image: "fig-deneb-denebola.webp"
      text: >-
        Deneb (in Cygnus) and Denebola (in Leo) both come from the same
        Arabic word. What does it mean?
      answers:
        - text: >-
            "Wing"
          correct: false
          explanation: >-
            Cygnus's wings are drawn from other stars. Think of the other end
            of the animal.
        - text: >-
            "Tail"
          correct: true
          explanation: >-
            Arabic dhanab, "tail." Deneb marks the tail of the Swan (or
            hen), and Denebola is the lion's tail.
        - text: >-
            "Heart"
          correct: false
          explanation: >-
            That one is Regulus (Cor Leonis), not Denebola.
        - text: >-
            "Beak"
          correct: false
          explanation: >-
            Cygnus's beak is the star Albireo, at the opposite end from Deneb.

    # Q8 — Alphard (4 options) — correct at position 1
    - id: 8
      image: "fig-hydra-alphard.webp"
      text: >-
        Which star's name means "the solitary one," because it shines alone
        in a dim stretch of sky?
      answers:
        - text: >-
            Alphard, in Hydra
          correct: true
          explanation: >-
            Hydra's brightest star sits in a dim patch of sky, so the Arabic
            name calls it "the solitary one."
        - text: >-
            Aldebaran, in Taurus
          correct: false
          explanation: >-
            Aldebaran means "the follower," probably because it follows
            the Pleiades across the sky.
        - text: >-
            Antares, in Scorpius
          correct: false
          explanation: >-
            Antares is "rival of Mars," from its color.
        - text: >-
            Arcturus, in Boötes
          correct: false
          explanation: >-
            Arcturus is Greek for "guardian of the bear."

    # Q9 — Sirius (4 options) — correct at position 3
    - id: 9
      image: "fig-canis-major-sirius.webp"
      text: >-
        Sirius is one of the few star names that has hardly changed since
        antiquity. What does the Greek word mean?
      answers:
        - text: >-
            "The dog"
          correct: false
          explanation: >-
            That is the constellation (Canis Major) and the nickname "Dog
            Star," not the word itself.
        - text: >-
            "The brightest"
          correct: false
          explanation: >-
            It is the brightest, but that is not what the word says.
        - text: >-
            "Scorching" or "scorcher"
          correct: true
          explanation: >-
            Seirios means "scorching." The name appears already in Hesiod's
            Works and Days, and the star's rising was tied to the hottest
            part of summer.
        - text: >-
            "Silver"
          correct: false
          explanation: >-
            No, though the star is white.

    # Q10 — buy a star (4 options) — correct at position 4
    - id: 10
      image: "fig-certificate.webp"
      text: >-
        A company sells you a certificate naming a star after your sister.
        What does that name officially mean to astronomers?
      answers:
        - text: >-
            It is registered with the IAU once the company submits it.
          correct: false
          explanation: >-
            The IAU does not take submissions from commercial companies.
        - text: >-
            It is recorded in the catalogs astronomers use.
          correct: false
          explanation: >-
            Professional catalogs have no such entries.
        - text: >-
            It is valid only for stars fainter than magnitude 6.
          correct: false
          explanation: >-
            Magnitude plays no role here.
        - text: >-
            Nothing. It is a novelty, not recognized by astronomers.
          correct: true
          explanation: >-
            Star-naming for a fee is a novelty product. The IAU is the body
            that approves star names, and it does not recognize commercial
            ones. A star name certificate makes a nice gift as long as
            everyone knows what it is.

    # Q11 — Rigel (4 options) — correct at position 2
    - id: 11
      image: "fig-orion-rigel.webp"
      text: >-
        Orion's stars carry body-part names. Rigel, the bright star in his
        lower corner, means...
      answers:
        - text: >-
            "Knee"
          correct: false
          explanation: >-
            Rigel is not Orion's knee, though it sits low on the figure.
        - text: >-
            "Foot"
          correct: true
          explanation: >-
            Arabic rijl, "foot," from rijl al-jabbar, "foot of the giant."
            Its neighbor Betelgeuse is the "hand" (see the Betelgeuse
            question).
        - text: >-
            "Shoulder"
          correct: false
          explanation: >-
            Betelgeuse marks the shoulder, even though the name says
            "hand."
        - text: >-
            "Belt"
          correct: false
          explanation: >-
            The belt stars have their own names (Alnitak, Alnilam, Mintaka).

    # Q12 — Altair and Vega (4 options) — correct at position 1
    - id: 12
      image: "fig-vega-altair.webp"
      text: >-
        Altair and Vega, two corners of the Summer Triangle, are both
        named for what kind of animal?
      answers:
        - text: >-
            Birds of prey: an eagle or vulture
          correct: true
          explanation: >-
            Altair comes from an Arabic phrase meaning "the flying eagle,"
            and Vega from one meaning "the swooping eagle" (or vulture).
        - text: >-
            Swans
          correct: false
          explanation: >-
            The third Triangle star, Deneb, belongs to Cygnus, the Swan.
        - text: >-
            Horses
          correct: false
          explanation: >-
            That's the Pegasus region of the sky, not the Triangle.
        - text: >-
            Fish
          correct: false
          explanation: >-
            Fomalhaut, the "mouth of the fish," is the nearby fall star, not a Summer Triangle star.
---

{{< quiz >}}
