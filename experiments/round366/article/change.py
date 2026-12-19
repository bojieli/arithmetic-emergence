from pathlib import Path
p=Path('article.md')
s=p.read_text()
a=s.index('The speed bound restricts');b=s.index('## 20.',a)
s=s[:a]+'''**Can binding energy constrain the interaction?** Consider an object held together by its own weak scalar field. A stronger test asks whether its total energy, including the energy released when it binds, changes at the same fractional rate as a resting clock.

We studied a slowly varying wave packet in an approximation that conserves its wave action. Let N be the resting clock frequency relative to vacuum, v the wave speed relative to vacuum and χ the background field normalized so its gradient energy is |∇χ|²/2. Write B for the positive energy required to separate the object and R for its radius. A subscript zero denotes the vacuum value.

    D = (dN/dχ)²
    B/(N B₀) = (D/v)²
    R N/(R₀ v) = v/D

Why are these linked? Doubling the size of a fixed wave profile divides its kinetic energy by four and its attraction energy by two. Balancing those terms sets both the radius and the binding energy. Consequently, if the binding energy scales like the clock frequency, the radius also scales like the distance a wave travels during one clock cycle. Counting these as independent successes would overstate the evidence.

Numerical stationary solutions confirmed the scaling. In our initial family the binding test selected β/α = 4/3. Changing how the resting clock responds at second order allowed β/α = 2 as well. Choosing that change to recover the target angle would put the answer into the model.

These solutions assume a slowly varying packet with approximately conserved wave action. Whether the same objects form and survive under the microscopic rule remains open.

'''+s[b:]
p.write_text(s)
