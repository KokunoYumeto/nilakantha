# -*- coding: utf-8 -*-
"""The English of Aryabhata's verses in the book on Nilakantha -> tr/verses.json [[place, English]].   python -B -X utf8 nilakantha/tr/verses.py
First translation: GPT-6.2 Sol at reasoning effort max (tr/nila_verses.json); then every verse gone through beside the Sanskrit and what Nilakantha says about it, and said as shortly as the verse says it, in his reading: Claude Opus 5.6 at effort max, 28 December 2026"""
import json, pathlib
H = pathlib.Path(__file__).resolve().parent
T = """G01.7 Having bowed to Brahman, to the Earth, the Moon, Mercury, Venus, the Sun, Mars, Jupiter, Saturn, and the hosts of the stars, Āryabhaṭa tells here the knowledge that is honored in Kusumapura.
G02.5 One, ten, a hundred, a thousand, an ayuta, a niyuta, a prayuta, a koṭi, an arbuda, a vṛnda: from place to place it is ten times as much.
G03.3 A square is a figure with four equal sides, and so is its area. It is the product of two equal quantities.
G03.18 The product of three equal quantities is a cube. So is the solid with twelve edges.
G04.9 When the square has been subtracted from the square place, always divide the non-square place by twice the square root. The quotient is the root in the next place.
G05.2 Divide the second non-cube place by three times the square of the cube root. Subtract the square of the quotient, multiplied by three and by what came before, from the first non-cube place, and its cube from the cube place.
G06.2 The area of a triangle is the product of the upright that its two halves share and half its side. Half the product of this and the upright that rises from it is the solid with six edges.
G07.2 Half the circumference of an evenly round circle, multiplied by half the diameter, is the area of the circle. Multiplied by its own root, this is the volume of the solid sphere, with nothing left over.
G08.2 Multiply the two sides by the length and divide by their sum: these are its lines to the crossing. The length multiplied by half the sum of the widths is to be known as the area of the figure.
G09.2 In all figures, work out the two sides. The area is their product.
G09.5 The chord of a sixth of the circumference is equal to half the diameter.
G10.2 Four more than 100, times 8, and 62,000 as well: that is close to the circumference of a circle with the diameter 20,000.
G11.2 Cut up a quarter of the circumference of an evenly round circle with triangles and quadrilaterals. That gives, on half the diameter, the Sines of equal arcs, as many as you want.
G12.4 The second Sine, cut down, falls short of the first, the Sine that is as long as its arc, by a certain number. The others fall short by that same number of the parts that division by the first Sine gives.
G13.2 The circle is made by turning, the triangle by its hypotenuse and the quadrilateral by its diagonals, level ground by water, and down and up by the plumb line alone.
G14.2 Add the square of the gnomon's measure to the square of its shadow. The square root of the sum is the radius of its own circle.
G15.3 Multiply the distance between the gnomon and the base by the gnomon and divide by the difference between the gnomon and the base. What comes out is to be known as the gnomon's shadow, from its own foot.
G16.2 Multiply the distance between the tips of the shadows by the shadow and divide by the difference: that is the upright. The upright, multiplied by the gnomon and divided by the shadow, is the base.
G16.3 The square of the base plus the square of the upright is the square of the hypotenuse.
G17.9 In a circle, the product of the arrows of the two arcs is the square of the half chord.
G17.350 =G15.3
G17.415 =G16.2
G17.570 =G17.9
G18.2 Subtract the bite from each of the two circles, multiply by the bite, and divide each by the sum of the two without the bite. What comes out are the arrows at the crossing, each belonging to the other circle.
G19.1 Take the number of terms you want, subtract 1, halve it, add the terms that come before, multiply by the common difference, and add the first term: that is the middle term. Multiplied by the number you want, it is the sum you want. Or else add the first and the last and multiply by half the number of terms.
G20.2 Multiply the sum by 8 and by the common difference, and add the square of the difference between twice the first term and the common difference. Take the root, subtract twice the first term, divide by the common difference, add 1, and halve it: that is the number of terms.
G21.2 For a pile that begins with 1 and grows by 1, multiply three numbers, the first the number of terms and each 1 more than the one before. A sixth of the product is the pile. Or subtract from the cube of the number of terms plus 1 its root, and take a sixth of that.
G22.2 Multiply together the number of terms plus 1, this with the number of terms added, and the number of terms. A sixth of the product is the pile of squares. And the square of the pile is the pile of cubes.
G23.2 From the square of the sum subtract the sum of the squares. Half of what is left is the product of the two factors.
G24.2 Multiply the product by the square of 2, add the square of the difference between the two, and take the root. Add the difference, subtract the difference, and halve: those are the two factors.
G25.2 Take the interest on the capital together with the interest on this interest, multiply by the time and by the capital, add the square of half the capital, and take the root. Subtract half the capital and divide by the time: that is the interest on the capital.
G26.2 In the rule of three, multiply the fruit by the wish and divide what you get by the measure. That is the fruit of the wish.
G27.2 The denominators of the multipliers and the divisor multiply crosswise. Numbers multiplied, together with their own denominators, by each other's denominators are of one kind.
G28.3 When you work backwards, multipliers become divisors and divisors multipliers, what is added is subtracted, and what is subtracted is added.
G29.2 Add up, one after the other, the sums from which one quantity at a time is missing, and divide by the number of terms less 1. That is the sum of them all.
G30.6 Divide the difference between the coins of two people by the difference between their beads. What comes out is the price of a bead, if what the two own is of equal worth.
G31.3 When they go in opposite directions, divide the distance between them by the sum of their motions. When they go in the same direction, divide it by the difference of their motions. That is the time since the two met, or until they meet.
G32.2 Divide the divisor with the greater remainder by the divisor with the smaller remainder. Divide what is left and the other by each other in turn. Multiply by the number thought of, and add this to the difference of the remainders.
G32.3 Multiply the one below by the one above it and add the last. Divide by the divisor with the smaller remainder. Multiply what is left by the divisor with the greater remainder and add the greater remainder: that is the number that has the two divisors and the two remainders.
K01.11 A year has 12 months. A month has 30 days, a day has 60 nāḍikās, and a nāḍikā has 60 vināḍikās.
K01.12 A vināḍikā of the stars is 60 heavy syllables, or 6 breaths. So time is divided, and so is space, from the revolution on.
K02.4 For any two of them, the difference between their revolutions is the number of times they meet in a yuga.
K02.12 The revolutions of the Sun and of the Moon among the stars, added together, are the vyatīpātas.
K03.4 The difference between the revolutions of a planet and those of its own apogee is the number of its turns on its circle of high and low.
K03.16 The revolutions of Jupiter, multiplied by the signs, are the years of Jupiter, which begin with Āśvayuja.
K04.2 The revolutions of the Sun are solar years. The meetings of the Sun and the Moon are lunar months. The meetings of the Sun and the Earth are civil days, and the turns of the stars are sidereal days.
K05.2 The lunar months that a yuga has beyond its solar months are the intercalary months. The lunar days less the civil days are the omitted lunar days.
K06.2 A year of the Sun is a year of human beings. Thirty of these are a year of the ancestors, and 12 years of the ancestors are what is called a divine year.
K06.3 A thousand divine years, times 12, are the yuga that all the planets share. A thousand and eight of these yugas of the planets are a day of Brahmā.
K07.2 The first half of a yuga is the rise, the half after it is the decline. In the middle of a yuga things are good, at the beginning and at the end they are bad, up to the Moon's apogee.
K08.2 When 60 times 60 years had passed, and three quarters of the yuga, 23 years had passed here since my birth.
K09.2 The yuga, the year, the month, and the day all began together, with the bright half of Caitra. This time, which has no beginning and no end, is inferred from the planets and the stars in space.
K10.2 In 60 solar years the planets go through the circumference of the stars, and in a divine yuga through the circumference of the sky, all of them moving equally fast on their own orbits.
K10.3 The Moon, the lowest of them all, goes round its small circle in a short time. Saturn, above them all, goes round its great circle in a long time.
K10.4 On a small circle the signs are small, on a great circle they are great, and so are the degrees and the minutes. On their own orbits the divisions are the same.
K10.5 Below the stars are Saturn, Jupiter, Mars, the Sun, Venus, Mercury, and the Moon, and below these is the Earth, in the middle of space, like the stake on a threshing floor.
K11.2 These seven, beginning with Saturn and each faster than the one before, are the lords of the hours. In the order of speed, every fourth of them is the lord of a day, beginning at sunrise.
K12.2 All the planets go round on the eccentric circles of their orbits, each at its own pace, forwards from the slow apogee and backwards from the fast apogee.
K12.3 Each of them has its own eccentric circle, as large as the orbit circle. The center of the eccentric circle lies away from the center of the solid Earth.
K12.4 The distance between the eccentric circle and the Earth is the radius of the planet's own circle of high and low. On the circumference of the circle the planets go round with their mean motion.
K12.5 A planet that is faster than its own apogee goes backwards on its own circle in the orbit. A planet that is slower goes round forwards on the circle.
K12.6 From the slow apogee the circles go forwards, from the fast apogee they go backwards. The mean planet is in the middle of its own circle, which is fixed to the orbit circle.
K13.2 From the slow apogee on it is subtracted, added, added, subtracted; from the fast apogee on it is the other way round. For Saturn, Jupiter, and Mars, half of what comes from the slow apogee is subtracted or added first.
K13.3 For the slow planets, half of what comes from the slow and from the fast apogee is subtracted or added. By the slow apogee they are to be known as true mean planets, and by the fast apogee as true planets.
K13.4 Half of what comes from the fast apogee is to be subtracted or added at the planet's own slow apogee. By the slow apogee so established Venus and Mercury become true mean planets, and then true.
K13.5 The distance between the Earth and a star-planet is the product of its own hypotenuses, divided by half the diameter. The swing of the planet that there is on the orbit is the one on the slow circle of low and high.
L01.19 From the beginning of Aries to the end of Virgo half of the ecliptic has turned off to the north, and from the beginning of Libra to the end of Pisces the other half has turned off just as far to the south.
L02.5 The nodes of the star-planets and of the Moon move without end on the ecliptic, and so does the Sun. And half a circle from the Sun the shadow of the Earth moves on it.
L03.3 From its node on the Moon goes to the north of the ecliptic, and to the south. So do Mars, Jupiter, and Saturn, and so do Mercury and Venus, by their fast apogees as well.
L04.2 The Moon, when it has no latitude, can be seen when it stands 12 degrees from the Sun, Venus at 9 degrees, and from Venus on the others at 2 degrees more each, the finer they are.
L05.4 Of the globes of the Earth, the planets, and the stars, one half is dark with its own shadow. The other half, the one that faces the Sun, shines, each according to what it is made of.
L06.2 In the middle of the round cage of the stars, surrounded by the orbits, in the middle of space, is the globe of the Earth, made of earth, water, fire, and air, round on every side.
L07.2 As the head of a kadamba flower is covered with blossoms all around, so the globe of the Earth is covered with all living things, those of the water and those of the land.
L08.2 In a day of Brahmā the Earth grows by 1 yojana on top. In a night just as long the Earth, heaped up with soil, loses that again.
L09.2 Somebody in a boat that goes forwards sees what does not move going backwards. In the same way the stars, going due west at Laṅkā, see what does not move.
L10.2 To make things rise and set, the cage of the stars with the planets, driven on all the time by the wind Pravaha, turns, due west at Laṅkā.
L11.2 Meru is only 1 yojana high. It gives light, the Himavat lies around it, it stands in the middle of the Nandana grove, it is made of jewels, and it is round on every side.
L12.2 The bright world above and Meru are in the middle of the land, the world below and the Mare's Mouth are in the middle of the water. The shining ones and the elder ones each think, always, that the others are below them.
L13.3 When the Sun rises at Laṅkā, it sets at Siddhapura. It is noon then at Yavakoṭi, and midnight in the land of Romaka.
L14.3 Laṅkā lies a quarter of the Earth's circumference away from the middle of the land and from the middle of the water.
L14.7 Ujjayinī lies due north of Laṅkā, at a fifteenth.
L15.2 From level ground, half of the sphere of the stars is seen, less the radius of the Earth. The other half is hidden by the Earth, and it is larger by the radius of the Earth.
L16.2 The shining ones, who live on Meru, see the northern half of the sphere of the stars going round from left to right. The departed, at the southern Mare's Mouth, see the other half going round from right to left.
L17.2 The shining ones see the Sun up for half a solar year, and so do the departed. The ancestors, who live on the Moon, see it for half a lunar month, and people here for half a civil day.
L18.2 One circle runs east and west, down and up, and one runs south and north. The horizon lies level at the sides, where the stars rise and set.
L19.1 The circle that is fixed to the horizon in the east and in the west, and fixed at the two tips of the latitude, is the six o'clock circle, by which day and night shrink and grow.
L20.2 One line runs from east to west, one from below to above, and one from south to north. They cross at the place where the observer stands.
L21.2 The vertical circle runs above and below the observer and faces the planet. So does the dṛkkṣepa circle; its place is the eastern ascendant less three signs.
L22.3 Make a sphere of wood, evenly round, equally heavy on all sides, and light. With mercury, oil, and water, and with your own wits, make it turn in step with time.
L23.2 In the half shell of the sphere of the observer, measure off the half of the sphere of the stars by Sines. The equinoctial Sine is the base that comes from the latitude, and the colatitude is its upright.
L24.2 Subtract the square of the declination you want from the square of half the diameter and take the root. That is the radius of its day circle, north or south of the equator.
L25.11 Multiply the day radius at the solstice by the Sine you want and divide by the radius of its own day circle. What comes out are the eastward Sines of the risings at Laṅkā, from Aries on.
L26.2 Multiply the Sine of the latitude by the declination you want and divide by the colatitude. That is the Earth Sine on its own day circle, the Sine by which day and night shrink and grow.
L27.2 The first and the last quarter of the circle rise in a quarter of a day less half the ascensional difference, the other two in a quarter of a day plus as much, in order and in reverse order.
L28.3 Multiply the Sine you want on its own day circle, taken from the horizon, by the colatitude and divide by half the diameter. That is the gnomon for what has passed of the day, or for what is left of it.
L29.2 Multiply the gnomon you want by the equinoctial Sine and divide by its colatitude. That is the base of the Sun's gnomon, to the south of the line of setting and rising.
L30.2 Multiply the Sine of the greatest declination by the Sine you want, and divide by the Sine of the colatitude. What comes out is the Sine of the Sun's amplitude on the horizon, in the east and in the west.
L31.2 If it is less than the equinoctial Sine and lies north of the equator, multiply by the colatitude and divide by the equinoctial Sine. What comes out is the gnomon on the prime vertical.
L32.2 The Sine of the degrees by which it has risen above the horizon is the greatest gnomon. The Sine of the degrees by which it has come down from the middle is the shadow of that same gnomon.
L33.2 Multiply the middle Sine by the rising Sine and divide by half the diameter. The root of the difference between the square of this and the square of the middle Sine is its own dṛkkṣepa.
L34.2 The root of the difference between the squares of the Sine of the zenith distance and of the dṛkkṣepa is its own dṛggati. Because of the Earth, the shift of sight is as much as the Earth's radius at the horizon, counted from the middle of the sky.
L35.2 Multiply the Sine of the geographical latitude by the latitude and divide by the colatitude. When the Moon stands in the north, this is subtracted at rising and added at setting. When it stands in the south, it is added at rising and subtracted at setting.
L36.2 Multiply the reversed Sine by the latitude and by the declination and divide by the square of half the diameter. When the Moon stands in the north, this is subtracted in the northward half of the year and added in the southward half. When it stands in the south, it is added in the first and subtracted in the second.
L37.3 The Moon is water, the Sun is fire, the Earth is soil, and its shadow is that darkness. The Moon covers the Sun, and the great shadow of the Earth covers the Moon.
L38.3 When the Moon, close to a node, enters the Sun at the true end of a lunar month, or the shadow of the Earth at the end of the half month, the middle of the eclipse comes later or earlier.
L39.3 Multiply the distance between the Earth and the Sun by the Earth and divide by the difference between the Sun and the Earth. What comes out is the length of the shadow, from the diameter of the Earth's globe on.
L39.4 Multiply the distance between the tip of the shadow and the Moon by the diameter of the Earth and divide by the shadow of the Earth. That is to be known as the diameter of the darkness.
L40.2 From the square of half the sum of this and the Moon subtract the square of the Moon's latitude. The root of that is half the duration, to be known by the daily motions of the Moon and the Sun.
L41.2 Take half of the darkness less the radius of the Moon, square it, subtract the square of the latitude, and take the root. That is half the totality.
L42.2 Subtract the radius of the Moon from the radius of the darkness, and this from the latitude. What is left is the part of the Moon that the shadow of the Earth does not seize.
L43.2 Subtract what you want from half the duration, square it, add the square of the latitude, and take the root. Subtract this from half the sum of the diameters. What is left is the bite at that moment.
L44.4 The latitude, multiplied by the Sine counted from noon and divided by half the diameter, is the direction, from the south. And at the touch, with half the duration, there is that of the Sun and the Moon, from the solstice with three signs added.
L45.2 At the beginning and at the end of an eclipse the Moon is smoky. In a partial eclipse it is black. When it is swallowed whole it is tawny, and in the middle of the darkness it is a dark copper red.
L46.2 When the rims of the Sun and the Moon meet, an eighth of the Sun is not to be announced, because the Sun is so bright and the rim of the Moon so clear.
L47.6 The Sun was established by the meeting of the Earth and the Sun, and the Moon by the meeting of the Sun and the Moon, and in the same way all the star-planets by the meetings of the Moon and the star-planets.
L48.2 From the sea of true and false knowledge I have brought up, by the kindness of a divinity and in the boat of my own understanding, the finest jewel of true knowledge, which had sunk in it.
L49.2 Its name is Āryabhaṭīya. It is the old teaching of the Self-born, and it is always true. Whoever makes a counterfeit of it loses the good they have done, and their life."""
V = dict(l.split(' ', 1) for l in T.split('\n')); V = {k: V[v[1:]] if v.startswith('=') else v for k, v in V.items()}
U = json.load(open(H / 'units.json', encoding='utf-8')); want = ['%s.%d' % (u['id'], x['n']) for u in U for x in u['items'] if x['k'] == 'a']; assert list(V) == want, (set(want) ^ set(V))
json.dump([[k, V[k]] for k in want], open(H / 'verses.json', 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=0); print(len(V), 'verses', sum(len(v.split()) for v in V.values()), 'words')
