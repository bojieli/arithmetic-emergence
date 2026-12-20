# Article media in reading order
Use cover.png for the English cover or cover-zh.png for the Chinese cover. Use the first line of 04-x-article.txt as the title. The text includes links inline. The closing table is also available as 28-findings.png. The numbered list gives the preceding text and a caption for each illustration. Each GIF has a still image in posters/. The optional video is a separate introduction.

## 00-main-findings.png
Optional opening table under Main findings. Replace the text from HOW DO ADDITION AND MULTIPLICATION through CAN WE INFER before Part I.

## 01-order.gif
1. How do addition and multiplication arise from states and transformations?  
After “Start at the origin with the counter at zero. Does it matter whether you go right or up first?”

Both routes end at (1, 1). The counter reads one on the first route and zero on the second.

## 02-product.gif
1. How do addition and multiplication arise from states and transformations?  
After “Now try multiplying three by two. Go three steps right from the origin. The horizontal position stores the three. Take two steps up and the counter adds three twice. Six wraps around to one.”

Three steps right followed by two steps up compute 3 × 2 modulo five.

## 03-network.png
How could we turn those moves into a physics experiment?  
After “Each dial interacts with the dial bearing the same label in each adjacent box. Within its own box it also interacts with the four dials reached by taking X, Y or their inverses.”

The white value has four internal neighbors in turquoise. The amber link goes to the same label at the next point in space.

## 04-detector.png
2. Can physical measurements reveal the rules of arithmetic?  
After “At the lowest nonzero frequency, we measured all 125 amplitudes relative to the oscillator we’d tapped. We gave that oscillator a value of one and used negative numbers for oscillators moving in the opposite direction. Then we sorted the readings.”

Each step represents detectors with equal readings. The comparison here is with a third system, where X takes 25 steps to return home.

## 04b-recover.gif
What if some detectors break?  
After “With five broken detectors, that leaves at most two missing pairs. The equations give us the sum of all readings and the sum of their squares. Subtract the known contributions and divide both totals by two. Now we have the sum and the sum of squares of the two missing values.”

A worked example with small numbers. Two numbers add up to 10 and their squares add up to 52. Only 4 and 6 fit both clues.

## 04c-propagation.gif
3. Does the emergence of physical laws follow a scaling law?  
After “This time each box holds five dials in a ring.”

The pulse travels down the track. Watch a single box and the peak reading moves around its ring.

## 04d-rotation.gif
3. Does the emergence of physical laws follow a scaling law?  
After “If we rotate the pattern in every box by the same angle, will the wave still obey the same law?”

The outlines mark the original sites. A 72-degree turn lines up all five positions. A 20-degree turn misses them.

## 04e-spacing.gif
3. Does the emergence of physical laws follow a scaling law?  
After “The more dials we put on a ring, the smaller the angle to the next position.”

The orange dot moves from the top to the next site. A uniform continuous ring looks the same at every angle.

## 05-resolution.png
Does a finer grid improve conservation?  
After “We returned to the ring track with 125 oscillators per site and links of varying stiffness. We fixed the track length and initial wave and used the linearized equations for weak waves.”

Each step right doubles the number of cells along the same length of track. Both axes use logarithmic scales.

## 06-controls.png
Does a finer grid improve conservation?  
After “An observer on the track could turn down the transmitter. With unequal link stiffnesses, the fractional drift eventually stopped shrinking as we weakened the wave.”

The programmer can add grid points. A physicist on the track can turn down the transmitter.

## 07-scaling.gif
What scaling law could someone inside this world discover?  
After “Astra derived a prediction from the equations. We wrote down the factors for rings of seven, nine and eleven oscillators before running the simulations.”

The factors show how much smaller the drift got when we halved the amplitude. Each dot is a simulation. Both axes use logarithmic scales.

## 08-sampling.png
Why should the number of oscillators affect the drift?  
After “Interacting waves generate new patterns. A wave that cycles five times around a five-site ring completes a full cycle between neighbors.”

The five gold samples all have the same height. At those positions a five-cycle wave looks exactly like a constant. The hollow dot repeats the first detector.

## 09-race.gif
4. Why is there a speed limit for signals?  
After “We shuffled equal numbers of each kind into a table. A walk through the table using X and Y assigned different sequences of links to different signals. We started one pulse on the fastest link and another on the slowest.”

The top pair shows what happens on uniform tracks. Watch the bottom pair race through two different sequences of links.

## 09b-springs.gif
4. Why is there a speed limit for signals?  
After “Pull on a chain of springs. Each carries the same force, so the softer springs stretch farther. Add up the extensions to get the total.”

Rearrange the springs and pull just as hard. Each spring stretches by the same amount as before, so the effective stiffness stays the same.

## 09c-wavefront.gif
Could a shorter wave outrun them?  
After “On a grid with finite spacing it could. We drew a line starting at the leading edge of the pulse and moving just a little faster than a long wave. As we refined the grid, how much energy got past the line?”

The dashed line starts at the front of the pulse and travels slightly faster than a long wave. The orange tail beyond it is exaggerated to illustrate the trend.

## 10-fronts.gif
Does speed depend on direction?  
After “On a two-dimensional grid with independently arranged rows, long waves traveled equally fast in the directions we tested. Then we repeated the pattern along diagonals.”

Both fronts expand for the same length of time. Only the arrangement of the links changes.

## 11-exchange.png
Can different modes converge on a common speed?  
After “On an unstretched track, we let the 125 links between neighbors exchange energy reversibly at fixed mean stiffness. We compared the frequency shifts of all 125 modes in response to long waves.”

The dots show the largest disagreement among the 125 responses as we speed up the exchange. Both axes use logarithmic scales.

## 12-snapshots.png
5. Do the laws of physics give time a direction?  
After “When we measured wave speeds, we used the simulation’s clock. Here are three equally spaced snapshots of a wave, shuffled and stripped of timestamps. Which came second? Which came first?”

The dots show a single component of the wave. The highlighted dot marks its crest.

## 12b-duration.gif
Can we tell how much time has passed without a clock?  
After “We gave the program the form of the two terms in the force law and let it estimate their relative strength. It tried each frame in the middle, looking for a pair of time intervals that could account for the motion at all the neighboring sites at once. The two intervals could differ.”

A traveling wave illustrates how readings at three sites constrain the gaps between frames. Times are in relative units.

## 12c-forceclock.gif
Can we tell how much time has passed without a clock?  
After “I gave them the same pictures and quadrupled the force in the equation. Both observers now said that half as much time had passed.”

The lower wave reaches the third position in half the time.

## 12d-timearrow.gif
Can entropy tell us which way time runs?  
After “We put almost all the kinetic energy into one group and called that instant zero. From this one state we calculated what would happen next and what would have happened before.”

We calculated the two sides independently. The curves show changes from the starting value over the first 60 time units in each direction.

## 12e-entropy.png
Can entropy tell us which way time runs?  
After “We also tried starting with the kinetic energy spread evenly along the track. Energy gathered in a few places even as the motion spread across more kinds of vibration.”

Read downward through time. The left panel tracks energy by location. The right tracks how motion is shared among internal patterns.

## 13-formation.gif
How long could a wave packet last?  
After “We started with a smooth cloud of waves and set the internal values rotating. We left the final shape for the equations to work out. Then we repeated the launch with the interactions that could hold the cloud together switched off.”

The same initial cloud evolves two ways. The circles mark a radius of 50. The bright specks visualize energy density in a slice through each cloud.

## 14-survival.gif
How long could a wave packet last?  
After “We let the simulation run ten times as long.”

The orange dots mark 10 million and 100 million time units. Energy is measured against the core after it formed.

## 14b-threshold.png
Could the equations rule out complete dispersal?  
After “Suppose the entire core dispersed into weak, freely traveling waves. Together those waves would have to carry away all its charge. The equations put a lower bound on the energy that free waves need to carry a given charge.”

Both rotating cores lie below the minimum energy that free waves need to carry the same charge.

## 16-dilation.gif
How much should a moving clock slow down?  
After “I started with a wave at rest. We used relativity to set the positions and timing of a moving copy.”

In the same laboratory interval the resting wave completes three cycles and the moving wave about two. We supplied the transformation at launch.

## 17-driven.png
Does it matter how the clock accelerates?  
After “We calibrated two rhythms at rest and varied the interaction across space to push the clock. The equations determined its speed.”

The two curves show the small errors relative to the elapsed time predicted from the path. The vertical unit is one thousandth of a time unit.

## 18-retention.png
The clock still ticks. Does it keep good time?  
After “We built a wave clock in three dimensions and asked the question from Section 6 first. Could it hold its energy near the center?”

We measured how much energy stayed near the center of a bound clock and a freely spreading wave.

## 19-drift.png
The clock still ticks. Does it keep good time?  
After “For three new waveforms, Astra measured both contributions with weak pulses and predicted the timing errors for pulses 20 times stronger. We saved the predictions before sending the strong pulses.”

The turquoise curves predict the first rhythm’s timing error after two different disturbances. The gold dots show measurements. The full comparison used readings every half unit.

## 20-symmetry.png
What would keep different clocks in step?  
After “After the pulse, both sets of clocks disagreed by more than our tolerance. We halved the grid spacing and kept the time step fixed.”

Each world gets the same finer grid. The numbers show the largest difference in rate changes between any two rhythms.

## 21-reversal.png
What would keep different clocks in step?  
After “In a shorter test, we reduced the inertia coupling by 10% and measured the extra timing error. Suppose a clock gained one extra tick. Would it lose one tick if we set the coupling 10% above its original value?”

One clock pair from the shorter experiment. The line is the prediction from the opposite change in coupling. The dots are the new measurements at the outer sensor.

## 22-gravity.gif
8. Why does matter attract matter?  
After “We used a different set of equations here. We placed two cores at rest some distance apart, with no separate force of gravity.”

The drawing magnifies the motion. The graph tracks the distance between the two centers.

## 23-inverse.png
What happens when we double the distance?  
After “Far away, the departure from the background value falls approximately as the inverse of the distance. Acceleration depends on how rapidly that field changes with position. Doubling the distance should therefore cut the acceleration to about a quarter. We tested that prediction at seven initial separations.”

The dots show the runs. The dashed line uses an independently calculated strength for inverse-square attraction.

## 23b-growth.gif
How do you count dimensions without coordinates?  
After “Pick a starting point and count the places you can reach in at most ten steps. Then allow twenty steps. If two routes take you to the same place, count it once.”

Each step moves one site along a single axis in either direction. The count includes the starting point.

## 23c-binding.png
Could a wave packet hold together in another dimension?  
After “In two dimensions the charge stayed put, but the surrounding field kept drifting.”

We also solved for packets that hold their shape. A bound state keeps the wave localized. A static exterior means the field outside the packet stays constant in time.

## 24-horizon.gif
10. What kind of universe could produce an observer?  
After “How far away would the boundary have to be before we could rule out its influence? We moved it to 44,000 units from the center and removed the absorbing layer.”

Time runs upward. The distance scales differ. At the continuum wave speed, a signal from the boundary on the right cannot reach the detector before the experiment ends.

## 25-memory.png
10. What kind of universe could produce an observer?  
After “Four dimensions gave us a different surprise. A wave that passed on a coarse grid failed on a finer one. Then we adjusted the starting width so the energy distribution had the same characteristic radius across dimensions. Four dimensions passed again.”

In these refined tests, two and three dimensions supported both preparations. Four supported one. Five supported neither. A pass requires both rotation directions to remain readable.

## 26-window.gif
What do you miss between frames?  
After “With consecutive frames it passed on all 32 tracks with varying stiffness. With frames four steps apart, it still found the middle one every time.”

The shaded window stays fixed. The lines show which sites could influence its center between observations. Passing requires all three tasks.

## 27-observer.png
Could we still do these experiments if waves traveled at different speeds?  
After “We restored frequent observations and added a second task. Could a detector tell whether two pulses had opposite signs? At our starting noise level none of the 32 reached the accuracy target. Then we halved the noise.”

Each point is a track. The farther right it sits, the more its wave speeds differ. Compare which tracks pass as the noise falls.

## 28-findings.png
Optional image for the closing table in Section 12. Replace the text from ARITHMETIC through OBSERVERS before “At school I studied mechanics, heat and optics”
