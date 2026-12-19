---
title: Where does the number live?
subtitle: Light, whole numbers and the experiment of changing what we cannot see
lang: en
---

# The two threes

On page 15 of [The Intrinsic Geometry of Electromagnetism Is the Poincaré Homology Sphere](https://zenodo.org/records/24616012), a counter reaches three. Take one more step and it still reads three. Take another and it reads four.

|What the machine holds|What we see|What happens next|
|:---|:---:|:---|
|11 in two binary places|3|Make room for another place|
|011 in three binary places|3|Advance to 4|
|100 in three binary places|4|Advance to 5|

Imagine arriving while the display says 3. **Can you predict what it will say after one tick?**

You cannot. But if I ask you to wait until the display *changes*, you can predict the next value. Both threes lead to four. The difference between those two questions is a small example of how a number can be a partial view of a richer state.

That was the intuition behind the thread about light and Levent Alpöge’s announcement. Perhaps the integers are what we see when we look at a much richer geometry through a particular instrument. How could we tell whether that geometry teaches us anything about arithmetic?

Here is a test that will guide the rest of this article.

> Change everything the proposed number leaves out. Do the operations we care about still give the same answer?

The counter passes for the next *change* and fails for the next *tick*. It also tells us exactly what extra information would repair the prediction. We need to know whether the current register is full.

This distinction matters for the paper’s larger claim. Its rules on pages 14–16 already specify a number increment and a register expansion. They show how several histories can share one numerical reading. To explain where counting comes from, we would also need to derive why the system takes those steps.

There is a useful mathematical name for the idea. When several underlying states are treated as the same, the resulting collection of classes is a **quotient**. An operation works on that quotient only if changing representatives cannot change its answer. That is the principle connecting our three examples.

\newpage

# Why light following a circle matters

The electromagnetic paper begins with a striking construction. Picture a stream of energy that can travel forward forever and repeatedly return to a place it has already visited. Nothing needs to turn it around at a mirror. Its route closes because of the geometry of the space.

The paper uses the Poincaré **homology** sphere, a closed three-dimensional space. A useful picture starts with a dodecahedron and identifies opposite faces with a twist. Crossing a face takes you into the corresponding part of the space. The familiar Poincaré sphere used to draw polarization states is a different object.

On page 1 the author specifies a spatial geometry and a rule for measuring distances, then writes electric and magnetic fields on it. The energy flux follows closed curves. The construction makes a precise point about what source-free Maxwell equations permit on that geometry.

**Could we work backward from this light pattern and recover the space?** Here is a useful control. Before identifying points, the author builds three directions on an ordinary three-sphere. The field uses these directions. They already work on the three-sphere itself. They also survive the identifications used to produce the homology sphere. The local field equations therefore work in both settings. At equal radius and field strength the total volumes and energies differ. A global measurement could supply information that the local equations leave open.

That separation matters. The paper gives the radius, the spacetime metric and an energy scale using physical constants. Recovering those ingredients uniquely from electromagnetic observations would be a further result. A circulating solution alone does not establish that light creates spacetime, that information carries a universal gravitational mass, or that a hydrogen spectrum has been derived.

## A surprise for our own hypothesis

On an ordinary circle you can paint a clock hand that turns once as you travel around it. Can you paint such a hand continuously throughout the paper’s entire space, with the hand turning once along a closed energy route?

**No.** The homology sphere has closed paths, yet every continuous assignment of a single phase throughout the space winds zero times around every closed path. A hand painted just along one route can turn once. The difficulty is extending it consistently to all surrounding points.

This forces us to say which object winds. A trajectory returning to its start, a field oscillating in time and a globally defined phase winding in space are different observations. The paper’s rotating vector field can exist perfectly well with this restriction. The short proof appears in the technical notes.

\newpage

# What a deeper view of a number would have to explain

Think again about the step from three to four. Every positive integer has an address given by the powers of its prime factors. Keeping just the columns we need, the addresses look like this.

|Number|Power of 2|Power of 3|Power of 5|
|---:|---:|---:|---:|
|3|0|1|0|
|4|2|0|0|
|12|2|1|0|

Multiplying 3 by 4 means adding the entries in each column. Try adding **one** to 3 instead. The entry for 3 disappears and the entry for 2 jumps to two. For a dramatic example, 1023 uses the three primes 3, 11 and 31. One step later 1024 uses only 2, ten times.

This is why the announcement about the *abc* conjecture is relevant. Its subject is precisely the tension between addition and prime factors. For coprime positive integers with $a+b=c$, count each prime dividing the product $abc$ just once, by multiplying those distinct primes together. The conjecture limits how large c can be relative to that product. The precise bound has a constant that depends on the exponent you allow. For example, $1+8=9$ involves only 2 and 3, whose product is 6.

Prime addresses have been familiar for centuries. The exciting possibility would be a framework that explains **why the additive and multiplicative descriptions constrain one another**.

## Where do shtukas fit?

In one standard setting, start with a geometric space and attach a vector space to each point in a consistent way. A shtuka adds a rule comparing that arrangement with a transformed version of itself, allowing specified exceptions. The transformation uses Frobenius, which in characteristic p raises elements to their pth power. This is a sketch of an existing mathematical construction. [Peter Scholze gives the precise definition in section 7 of his survey](https://people.mpim-bonn.mpg.de/scholze/Rio.pdf).

In the post you shared, Alpöge describes a candidate for an **absolute** version. The [December release review hosted at Waterloo](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/forty-one-statements-detective.pdf) reports that the 41 files state results and omit the proposed definition. Its reconstruction is explicitly speculative. We therefore cannot identify the candidate with a physical field or evaluate the announced proofs from those files.

The resemblance worth pursuing is methodological. Both projects invite us to seek an underlying structure that explains several observations at once. A common mathematical object would require a precise correspondence that preserves the relevant operations. Here is a small case where we can actually check one.

\newpage

# How a transformation becomes a number

Draw a dot on a circle. Now imagine a machine that takes any position of the dot and returns another position. Turn the input once around the circle. Count the net turns made by the output. The count is an integer called the **degree**. Clockwise turns count negatively.

Take one machine that makes two turns and another that makes three. There are two ways to connect them.

|Connection|What the output does|Degree|
|:---|:---|---:|
|Give both machines the same input and add their output angles|Two turns plus three turns|5|
|Feed the first machine’s output into the second|Three turns for each of two turns|6|

**Why is this more than a picture of 2 and 3?** Speed up the first machine halfway around. Make the second one briefly run backward. As long as each output moves continuously and the net turn counts stay the same, the answers are still five and six. That is our test from the two threes. The details we threw away genuinely make no difference to these operations.

The number belongs to a *whole transformation*. A snapshot of the output dot cannot tell you how many turns got it there. This is the precise sense in which a number can be a shadow of something richer.

There is also a cost hidden in this example. Somebody supplied two ways of connecting the machines. Could a single fixed rule produce arithmetic without somebody choosing a different connection for every operation?

## What if we hand over light instead of the machine?

An ideal qubit can store a phase in the relative angle between two components. Suppose you receive one such qubit from each of two independent sources. You may process them together and must return one qubit carrying the sum of their unknown angles.

Our earlier study gives a sharp limit. If the device must always answer, some input pair has at most a **75%** chance of passing an ideal test for the correct output state. A suitable device achieves 75% for every pair. If it may announce failure, it can return an exact sum half the time. These are different experimental promises.

The result concerns one qubit per input, a shared reference and no access to the sources. A bright beam or a reusable phase shifter supplies different resources. This is why the question “Can light compute?” needs a description of what the experimenter actually hands over.

\newpage

# An experiment with no buttons

We searched a small digital universe. It has two rows of lamps arranged in a ring. At every tick, each site sees its upper lamp, the upper lamp immediately to its left and its lower lamp. All sites update together. The same rule runs at every tick. It receives no instruction saying “add” or “multiply.”

Three lamps have eight possible patterns. For each pattern a rule chooses two new lamp settings. That gives $4^8=65,536$ possible rules. We tested them all.

We asked whether a single way of reading each row as zero or one could make the **upper row** give the sum after one tick and the product after two. Arithmetic here wraps at two, so one plus one is zero. The readout had to work on every starting configuration, including every way to represent the same number.

## The number in the disagreement

For a ring with two sites, 64 rules worked with a surprising readout. If the lamps agree, read zero. If they disagree, read one. Neither lamp by itself works as the number for these rules.

Here are two runs of the same rule. The upper row initially represents one, and so does the lower row. A filled position is written as 1.

|Initial upper and lower rows|Upper row after one tick|Upper row after two ticks|
|:---|:---|:---|
|01 and 10|11 reads zero|01 reads one|
|10 and 10|00 reads zero|10 reads one|

The visible pattern changes when we replace 01 by 10. Both arithmetic answers survive. That is exactly what the two threes failed to do under the one-tick test.

The most revealing experiment was to add **one more site**. All 64 collective solutions disappeared. Only two rules worked, each reading a single lamp directly or with its meaning reversed. We checked rings of three through six sites and proved the same result for every larger ring in this rule family.

On two sites, a lamp and its left neighbor cover the entire upper row. On three sites they miss one. The product of two row parities depends on interactions between every pair of input positions. The local rule cannot see all those pairs. The technical notes show why a more clever choice of readout cannot rescue this family.

We supplied the neighborhood, the clock and the question to ask of the data. We found arithmetic hidden in some fixed rules. We did not observe a physical system spontaneously selecting those rules or explain the emergence of all integers.

\newpage

# What would change our minds?

Return to the author's light circulating through a closed space. Imagine two laboratories that agree on every local feature of the moving field. One thinks the underlying space is the Poincaré homology sphere. The other thinks the same local pattern lives on its larger covering sphere.

There is a concrete difference to look for. In the paper’s construction the energy follows circular paths on the covering sphere. Going halfway around reaches the opposite point. On the homology sphere those two points are identified. On the covering sphere they are distinct.

**A stronger experiment would track the return of something distinguishable.** In fact the paper’s field oscillates once in the time it takes the energy to travel half a great circle. Both spaces give that same oscillation period. A clock watching the wave alone would miss the difference. A localized disturbance, if the dynamics let it follow the route, could distinguish a returning signal from a repeated pattern. We would first have to calculate how the disturbance propagates. The steady field solution alone makes no promise that a marker will stay localized. Other quotients also identify opposite points, so a half-return would narrow the possibilities without uniquely selecting this space.

The same discipline applies to the arithmetic question.

|Claim|What would make it convincing?|
|:---|:---|
|A number describes many physical states|Change the hidden state and verify the same numerical prediction.|
|The system performs arithmetic|Vary both operands independently. Reuse a result without recovering the preparation history.|
|A proposed geometry explains a physical observation|Predict a measurement that distinguishes it from another geometry supporting the same local field.|
|Two theories describe the same deeper object|Give a map between them and show which operations and predictions it preserves.|

## So are integers shadows?

In one precise sense, yes. We can forget almost everything about a moving dot and keep its winding. Enough survives to recover both addition and multiplication of integers. The two-lamp experiment shows how an analogous description can succeed in a tiny system and fail when the system grows.

The larger conjecture, that the integers we use and the space inhabited by light arise from a single underlying object, remains open as a proposal. The most useful question to carry forward is **which changes to the underlying world would leave the arithmetic intact, and which would break it?**

That question gives the metaphor a consequence we can test.

---

*Reading note.* The source is the [29-page preprint, version 1](https://zenodo.org/records/24616012), especially pages 1 and 14–16. The Alpöge discussion concerns the announcement supplied with the question and the [December statement archive analysis](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/). The calculations are mathematical and computational. No laboratory measurements were performed.
