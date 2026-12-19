Use from kit import * in your own .py here. Run with /tmp/fieldfilm/.venv/bin/python. All functions below global, new canvas on start. Design at 960x960. Use original compositions, one large legible physical scene per image, bright cyan C (first) vs warm amber A (second), white W, pale blue M, muted line D, dark midnight BG, pink R, lavender V. Dark backdrop with subtle glow. No charts unless necessary. Keep labels close to physical objects. Hard limit 10 words/title (question or punchy observation), 2 lines split with newline allowed, large 48 px heading, no jargon. Header y=35..155, scene y=175..775, takeaway y=800..940. Keep visual teaching, not decorative. Let labels explain what we see. Use short plain-language phrases, no semicolons, no colons. No internal round IDs on visuals. Use ≥34px labels if possible.
start(title) # clears, draws centered title
txt(x,y,s,size=38,color=W,bold=True,anchor='mm',maxw=None) # supports explicit newline. maxw auto-shrinks
line(x,y,u,v,color=D,width=3)
path(points,color=W,width=4) # polyline
circle(x,y,r,fill=None,stroke=None,width=3)
rect(x1,y1,x2,y2,fill=None,stroke=None,width=3,r=16)
poly(points,fill)
arrow(x,y,u,v,color=W,width=5,head=16)
glow(x,y,r,color=C,strength=.4) # additive radial halo, radius r
orb(x,y,r,color=C) # 3D luminous sphere with glow 
end(s,color=W) # centered two-line conclusion at y=865, separator y=794, insert newline manually
save('stem') # save current image as png, no suffix
animate('stem',draw,n=80,ms=90,hold=2400) # draw(t) calls start+scene+end, t=0..1 inclusive, poster final frame, hold final frame. no other calls. Aim below 8MB. 
shade(c1,c2,t) # hex interpolated
clamp(t), ease(t) # clamped smoothstep
All colors hex strings. Use import kit as g, g.d is PIL ImageDraw and g.S=2 for custom work, g.im RGB. Kit imports math, PIL Image and Path. Verify all files you create. If any code uses g globals, never capture im/d across frames. 
